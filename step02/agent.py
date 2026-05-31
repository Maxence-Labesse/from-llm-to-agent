"""
Step 2 — L'agent.

On donne des outils au modèle : il peut désormais agir, pas seulement parler.
Tant qu'il réclame un outil, on l'exécute et on lui renvoie le résultat.
"""

import os
import anthropic
from anthropic.types import Message, MessageParam
from dotenv import load_dotenv

from tools import TOOLS, OUTILS

load_dotenv()
if not os.environ.get("ANTHROPIC_API_KEY"):
    raise SystemExit("Aucune clé API trouvée. Crée un .env : ANTHROPIC_API_KEY=sk-ant-...")

# Notre lien vers le LLM.
client = anthropic.Anthropic()

MODEL = "claude-haiku-4-5"
MAX_TOKENS = 256  # plafond de la réponse


def demander(messages: list[MessageParam]) -> Message:
    # On parle au cerveau en lui présentant les outils dont il dispose.
    return client.messages.create(model=MODEL, max_tokens=MAX_TOKENS, messages=messages, tools=TOOLS)


def extraire_texte(reponse: Message) -> str:
    # Le LLM renvoie une liste de blocs ; on recolle le texte, uniquement pour l'affichage.
    return "".join(bloc.text for bloc in reponse.content if bloc.type == "text")


def main() -> None:
    print('Tape "/quit" pour quitter.')
    conversation: list[MessageParam] = []
    while True:
        question = input("Vous : ")
        if question.strip() == "/quit":
            break

        conversation.append({"role": "user", "content": question})
        reponse = demander(conversation)

        # Le modèle peut enchaîner plusieurs outils : on boucle jusqu'à sa réponse finale.
        while reponse.stop_reason == "tool_use":
            # On garde sa demande d'outil telle quelle (contenu structuré, tool_use compris).
            conversation.append({"role": "assistant", "content": reponse.content})

            # On exécute chaque outil demandé et on collecte les résultats.
            resultats = []
            for bloc in reponse.content:
                if bloc.type == "tool_use":
                    print(f"[outil] {bloc.name}({bloc.input})")
                    # On retrouve la fonction réclamée par son nom, et on l'appelle avec les arguments du modèle.                    
                    sortie = OUTILS[bloc.name](**bloc.input)
                    resultats.append({
                        "type": "tool_result",
                        "tool_use_id": bloc.id,
                        "content": str(sortie),
                    })

            # Quand l'agent ne demande plus à utiliser de tools (reponse.stop_reason != "tool_use")
            # On renvoie les résultats ; le modèle reprend la main.
            conversation.append({"role": "user", "content": resultats})
            reponse = demander(conversation)

        # Plus de tool_use : c'est la réponse finale.
        conversation.append({"role": "assistant", "content": reponse.content})
        print(f"Agent : {extraire_texte(reponse)}")


if __name__ == "__main__":
    main()