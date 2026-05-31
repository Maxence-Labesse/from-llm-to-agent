# Agent from scratch

Construction d'un agent **étape par étape** : un seul concept par étape, chaque
dossier autonome et exécutable. On part du LLM nu et on greffe un organe à la fois.

Détail des objectifs et critères de validation : voir [`projet-agent-roadmap.md`](./projet-agent-roadmap.md).

## Setup

```bash
pip install -r requirements.txt        # anthropic, python-dotenv, ...
echo 'ANTHROPIC_API_KEY=sk-ant-...' > .env   # ta clé — déjà dans .gitignore, jamais commité
```

Lancer une étape :

```bash
cd step00 && python agent.py
```

## Correspondance dossier ↔ étape

| Dossier   | Étape | Techno / objet                       | Statut |
|-----------|-------|--------------------------------------|--------|
| `step00/` | 0     | L'objet LLM — un seul appel API      | ✅     |
| `step01/` | 1     | Le Host — boucle de chat             | ✅     |
| `step02/` | 2     | L'Agent — tool-use (boucle ReAct)    | ⬜     |
| `step03/` | 3     | MCP — outil externalisé (host+serveur)| ⬜    |
| `step04/` | 4     | Mémoire — persistance fichier        | ⬜     |
| `step05/` | 5     | RAG — base de connaissances          | ⬜     |
| `step06/` | 6     | Heartbeat — proactivité (cron)       | ⬜     |
| `step07/` | 7     | Sécurité — injection, exfiltration, défenses | ⬜ |
| `step08/` | 8     | Persona / Skills                     | ⬜     |
| `step09/` | 9     | Multi-agent / orchestration (horizon)| ⬜     |

Dossiers zéro-paddés (`step00`, `step01`, …) pour que l'ordre alphabétique suive
l'ordre des étapes. Chaque étape part d'une copie de la précédente + un organe en plus.

## Convention

- Une seule branche `main`. Jalons marqués par des tags : `git tag step00`.
- Chaque dossier tourne seul. `git diff step01/ step02/` montre ce que l'étape a ajouté.
- `.env` n'est **jamais** commité (voir `.gitignore`) ; un `.env.example` documente les variables attendues.