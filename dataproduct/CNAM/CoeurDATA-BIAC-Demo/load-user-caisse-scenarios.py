"""
Load test scenarios into iceberg.coeurdata.user_caisse_mapping for a given user
(default: pascal.gasp), to exercise the CoeurDATA BIAC row-level security and the
multi-schema Erasme routing (erasme1..4) without needing several real user accounts.

Table: iceberg.coeurdata.user_caisse_mapping (username VARCHAR, caisse VARCHAR)
Row filter used by poc_profil_limite (all 4 Dijon views):
  <teal_column> IN (SELECT caisse FROM iceberg.coeurdata.user_caisse_mapping WHERE username = current_user)

A user can have several rows -> sees the union of those caisses' data.

Scenarios (mirror the 3 usage patterns Kader Kassed described, email 2026-09-04
"RE: POC Starburst - atelier Roles" — locale / groupe de caisses meme ou differentes
bases / France entiere):
  locale          - 1 caisse, etude locale                         (741, erasme1)
  meme_base       - toutes les caisses d'un meme groupe erasme      (741+151, erasme1 entier)
  multi_base      - caisses de plusieurs groupes erasme differents  (011=erasme2, 431=erasme3)
  france_entiere  - les 9 caisses (les 4 groupes erasme au complet)

--scenario custom --caisses 741,011,072  lets you pass an arbitrary set instead.
"""
import argparse
from sqlalchemy import create_engine, text


def load_env(path):
    env = {}
    for l in open(path):
        l = l.strip()
        if "=" in l and not l.startswith("#"):
            k, v = l.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    return env


SCENARIOS = {
    "locale": ["741"],
    "meme_base": ["741", "151"],
    "multi_base": ["011", "431"],
    "france_entiere": ["741", "151", "011", "631", "431", "031", "072", "422", "261"],
}

# Caisse -> erasme schema group (see cnam-coeurdata-biac-demo-data.py CAISSE_TO_ERASME)
CAISSE_TO_ERASME = {
    "741": "erasme1", "151": "erasme1",
    "011": "erasme2", "631": "erasme2",
    "431": "erasme3", "031": "erasme3",
    "072": "erasme4", "422": "erasme4", "261": "erasme4",
}


def main():
    p = argparse.ArgumentParser(description="Load a user_caisse_mapping test scenario for the CoeurDATA BIAC demo.")
    p.add_argument("--env", default="dataproduct/servers/.env.pga", help="Path to the cluster .env file")
    p.add_argument("--user", default="pascal.gasp", help="Username to map (must match the login used to test poc_profil_limite)")
    p.add_argument("--scenario", choices=list(SCENARIOS) + ["custom"])
    p.add_argument("--caisses", help="Comma-separated caisse codes, required when --scenario custom")
    p.add_argument("--list", action="store_true", help="List available scenarios and exit, no DB changes")
    args = p.parse_args()

    if args.list:
        for name, caisses in SCENARIOS.items():
            groups = sorted(set(CAISSE_TO_ERASME.get(c, "?") for c in caisses))
            print(f"{name:16s} {caisses}  -> groupes {groups}")
        return

    if not args.scenario:
        p.error("--scenario is required (or use --list)")

    if args.scenario == "custom":
        if not args.caisses:
            p.error("--caisses is required with --scenario custom")
        caisses = [c.strip() for c in args.caisses.split(",") if c.strip()]
    else:
        caisses = SCENARIOS[args.scenario]

    env = load_env(args.env)
    engine = create_engine(
        f"trino://{env['SB_USER']}:{env['SB_PASSWORD']}@{env['SB_HOST']}:{env.get('SB_PORT', '443')}/iceberg",
        connect_args={"http_scheme": "https"},
    )
    with engine.connect() as conn:
        conn.execute(
            text("DELETE FROM iceberg.coeurdata.user_caisse_mapping WHERE username = :u"),
            {"u": args.user},
        )
        values = ", ".join(f"('{args.user}', '{c}')" for c in caisses)
        conn.execute(text(f"INSERT INTO iceberg.coeurdata.user_caisse_mapping VALUES {values}"))

    groups = sorted(set(CAISSE_TO_ERASME.get(c, "sniiram/inconnu") for c in caisses))
    print(f"Scenario '{args.scenario}' charge pour {args.user} :")
    print(f"  Caisses                : {caisses}")
    print(f"  Groupes erasme touches : {groups}")


if __name__ == "__main__":
    main()
