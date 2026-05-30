"""
Step 0 — L'objet LLM : un seul appel à l'API Claude.
But : valider que la clé fonctionne. Pas de boucle, pas d'outils.

Pré-requis : pip install anthropic python-dotenv
             + un fichier .env contenant : ANTHROPIC_API_KEY=sk-ant-...
Lancer :     python agent.py
"""

import os
import anthropic
from dotenv import load_dotenv

load_dotenv()

if not os.environ.get("ANTHROPIC_API_KEY"):
    raise SystemExit("Aucune clé API Claude trouvée")


client = anthropic.Anthropic()

MODEL = "claude-haiku-4-5"
MAX_TOKENS = 256


def demander(messages):
    return client.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        messages=messages)


question = input("Ta question à l'agent: ")
formatted_question = [{"role": "user", "content": question}]
reponse = demander(formatted_question)
print("".join(b.text for b in reponse.content if b.type == "text"))