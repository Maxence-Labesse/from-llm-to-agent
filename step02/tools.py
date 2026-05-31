"""
Step 2 — Les outils.

Chaque outil tient en trois choses : une fonction, sa déclaration pour le modèle,
et une entrée dans le registre nom -> fonction.
"""

from datetime import datetime

from anthropic.types import ToolParam


def heure_actuelle() -> str:
    """Retourne l'heure actuelle au format HH:MM:SS."""
    return datetime.now().strftime("%H:%M:%S")


def calculer(expr: str):
    """Évalue une expression arithmétique (ex: '2 + 3 * 4')."""
    # ⚠ eval() exécute du code arbitraire : faille connue, à durcir au step 7 (sécurité).
    return eval(expr)


# Ce que le modèle "voit" pour décider quel outil appeler.
TOOLS: list[ToolParam] = [
    {
        "name": "heure_actuelle",
        "description": "Donne l'heure actuelle.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },
    {
        "name": "calculer",
        "description": "Évalue une expression mathématique et renvoie le résultat.",
        "input_schema": {
            "type": "object",
            "properties": {
                "expr": {
                    "type": "string",
                    "description": "L'expression à évaluer, par ex. '1234 * 5678'.",
                },
            },
            "required": ["expr"],
        },
    },
]

# Le host s'en sert pour retrouver la fonction quand le modèle réclame un outil.
OUTILS = {
    "heure_actuelle": heure_actuelle,
    "calculer": calculer,
}