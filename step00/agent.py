"""
Step 0 — Le cerveau.

On ouvre la communication avec un LLM : on lui envoie du texte, il répond du texte.
"""

import os
import anthropic
from anthropic.types import Message, MessageParam
from dotenv import load_dotenv

load_dotenv()
if not os.environ.get("ANTHROPIC_API_KEY"):
    raise SystemExit("Aucune clé API trouvée. Crée un .env : ANTHROPIC_API_KEY=sk-ant-...")

# Notre lien vers le LLM.
client = anthropic.Anthropic()

MODEL = "claude-haiku-4-5"
MAX_TOKENS = 256  # plafond de la réponse


def demander(messages: list[MessageParam]) -> Message:
    # On parle au cerveau : du texte entre (messages), du texte sort.
    # Il est sans état — rien n'est gardé entre deux appels.
    return client.messages.create(model=MODEL, max_tokens=MAX_TOKENS, messages=messages)


def extraire_texte(reponse: Message) -> str:
    # En réponse à notre question, le LLM nous renvoie une liste de blocs.
    # On ne garde pour l'instant que les blocs de texte, qu'on recolle ensemble.
    return "".join(bloc.text for bloc in reponse.content if bloc.type == "text")


def main() -> None:
    question = input("Ta question à l'agent : ")
    messages: list[MessageParam] = [{"role": "user", "content": question}]
    print(extraire_texte(demander(messages)))


if __name__ == "__main__":
    main()