"""
Configure les grants BIAC nécessaires au déchiffrement contrôlé de
`assmac_act` sur le nouveau schéma iceberg.erasme_5M (CoeurDATA).

Contexte : account/CNAM/poc/coeurdata/2026-09-18 - Plan Implementation
Chiffrement AES-256 assmac_act (erasme_5M).md — assmac_act est stocké
chiffré (AES-256-GCM, IV aléatoire) dans iceberg.erasme_5M.vact. Le
déchiffrement n'est possible que via la fonction UDF `decrypt_assmac()`
(plugin starburst-cnam-passeport, PasseportFunctions.java — build/déploiement
hors scope de ce script, voir étapes 5-8 du plan), elle-même gouvernée par
BIAC : seul le rôle `poc_profil_dechiffrement` peut l'exécuter et voit la
valeur en clair via un column mask.

Ce script NE crée PAS de rôle réutilisant poc_profil_libre/poc_profil_limite
(H4 du plan, tranchée par Pascal) : le déchiffrement est un besoin isolé,
avec son propre grant EXECUTE, pour ne pas élargir la portée des rôles
existants.

Trois opérations :
1. Rôle `poc_profil_dechiffrement` + grant EXECUTE, scopé précisément sur
   system.builtin.decrypt_assmac (jamais allEntities:true — voir commentaire
   plus bas).
2. Expression de column mask `decrypt_assmac(assmac_act)`, attachée à ce
   rôle sur iceberg.erasme_5M.vact.assmac_act.
3. Assignation optionnelle d'un utilisateur réel au rôle, seulement si
   --username est fourni (aucun utilisateur CNAM réel par défaut).

Usage : python3 setup-decrypt-role-grants.py --env ~/Documents/Obsidian/Work/dataproduct/servers/.env.pga
(le fichier .env.pga vit dans le repo Obsidian, pas dans ce repo plugin — chemin à adapter)
"""
import argparse
import base64
import os
import json
import urllib.request


def load_env(path):
    env = {}
    for l in open(path):
        l = l.strip()
        if "=" in l and not l.startswith("#"):
            k, v = l.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    return env


def call(host, port, auth, method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(f"https://{host}:{port}{path}", data=data, method=method)
    req.add_header("Authorization", f"Basic {auth}")
    req.add_header("X-Trino-Role", "system=ROLE{sysadmin}")
    if body is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--env", default=os.path.expanduser(
        "~/Documents/Obsidian/Work/dataproduct/servers/.env.pga"))
    p.add_argument("--role-name", default="poc_profil_dechiffrement")
    # Function entity — scoped to the exact UDF, see comment below on why
    # allEntities:true is not used.
    p.add_argument("--function-catalog", default="system")
    p.add_argument("--function-schema", default="builtin")
    p.add_argument("--function-name", default="decrypt_assmac")
    # Table/column entity the mask attaches to.
    p.add_argument("--catalog", default="iceberg")
    p.add_argument("--schema", default="erasme_5M")
    p.add_argument("--table", default="vact")
    p.add_argument("--column", default="assmac_act")
    p.add_argument("--mask-name", default="vact_assmac_decrypt")
    p.add_argument("--username", default=None,
                    help="Utilisateur réel à assigner au rôle. Aucune valeur "
                         "par défaut — ne jamais inventer un identifiant CNAM. "
                         "Si omis, l'assignation est sautée (à faire manuellement).")
    args = p.parse_args()

    env = load_env(args.env)
    host, port = env["SB_HOST"], env.get("SB_PORT", "443")
    auth = base64.b64encode(f"{env['SB_USER']}:{env['SB_PASSWORD']}".encode()).decode()

    def biac(method, path, body=None):
        return call(host, port, auth, method, path, body)

    # 1. Rôle dédié au déchiffrement
    print("create role:", biac("POST", "/api/v1/biac/roles", {"name": args.role_name}))
    roles = json.loads(biac("GET", "/api/v1/biac/roles")[1])["result"]
    role = next(r for r in roles if r["name"] == args.role_name)
    role_id = role["id"]
    print("role_id:", role_id)

    # 2. Grant EXECUTE sur la fonction, scope précis (category FUNCTIONS).
    #
    # IMPORTANT — deux pièges déjà documentés dans ce projet (voir le plan
    # note, section "Grants BIAC — attention à la non-inhéritance EXECUTE") :
    #   a) Les grants EXECUTE sur une fonction NE s'héritent PAS via le
    #      nesting de rôles BIAC (contrairement à SELECT sur une table) —
    #      donc ce grant doit être posé directement sur poc_profil_dechiffrement,
    #      jamais seulement sur un rôle composite parent en supposant qu'il
    #      redescendrait.
    #   b) allEntities:true est délibérément évité : en plus de ne pas régler
    #      (a), un grant EXECUTE avec allEntities:true fuite la visibilité de
    #      tout le catalogue (bug déjà rencontré sur ce projet) — on scope
    #      donc explicitement catalog/schema/function.
    function_entity = {
        "category": "FUNCTIONS",
        "catalog": args.function_catalog,
        "schema": args.function_schema,
        "function": args.function_name,
    }
    print("grant EXECUTE on decrypt_assmac:",
          biac("POST", f"/api/v1/biac/roles/{role_id}/grants",
               {"effect": "ALLOW", "action": "EXECUTE", "entity": function_entity}))

    # 3. Expression de column mask, puis attachement au rôle.
    #    Le masque appelle decrypt_assmac() sur la colonne chiffrée — le
    #    rôle doit donc aussi avoir SELECT sur la table pour que le masque
    #    s'applique (non couvert ici : SELECT sur iceberg.erasme_5M.vact est
    #    supposé déjà accordé par ailleurs, ou à ajouter séparément selon le
    #    modèle de rôles retenu pour ce POC).
    mask_expression = f"decrypt_assmac({args.column})"
    status, body = biac("POST", "/api/v1/biac/expressions/columnMask",
                         {"name": args.mask_name,
                          "expression": mask_expression,
                          "description": f"Decrypts {args.column} for {args.role_name} only"})
    print("create column mask expression:", status, body)
    mask_expression_id = json.loads(body)["id"]
    print("mask_expression_id:", mask_expression_id)

    mask_entity = {
        "category": "TABLES",
        "catalog": args.catalog,
        "schema": args.schema,
        "table": args.table,
        "columns": [args.column],
    }
    print("attach column mask to role:",
          biac("POST", f"/api/v1/biac/roles/{role_id}/columnMasks",
               {"entity": mask_entity, "expressionId": mask_expression_id, "forceNone": False}))

    # 4. Assignation utilisateur -> rôle, uniquement si fournie explicitement.
    if args.username:
        print(f"assign user {args.username} to role:",
              biac("POST", f"/api/v1/biac/subjects/users/{args.username}/assignments",
                   {"roleId": role_id, "roleAdmin": False}))
    else:
        print("no --username provided — skipping user assignment "
              "(assign manually once a real, authorized CNAM user is confirmed)")


if __name__ == "__main__":
    main()
