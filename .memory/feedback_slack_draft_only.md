---
name: feedback-slack-draft-only
description: "Slack : toujours préparer un brouillon et demander confirmation avant d'envoyer — ne jamais utiliser slack_send_message directement"
metadata:
  type: feedback
---

Ne jamais envoyer un message Slack directement avec `slack_send_message`. Toujours utiliser `slack_send_message_draft` et montrer le contenu à Pascal pour validation explicite avant envoi.

**Why:** Pascal veut relire et approuver chaque message Slack avant qu'il parte — l'envoi automatique est une action irréversible non souhaitée.

**How to apply:** Pour toute demande "prépare un update Slack", "envoie dans Slack", etc. → rédiger le message dans la réponse textuelle, demander confirmation, puis envoyer seulement après un "oui" explicite.
