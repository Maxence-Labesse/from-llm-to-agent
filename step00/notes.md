# Step 0 — Le cerveau

## Explication

Un agent, à sa racine, ce n'est rien d'autre qu'un LLM. Avant la mémoire, les
outils ou l'autonomie, on part du début : un modèle de langage prend du texte et
renvoie du texte.

Le step 0, c'est faire la seule chose vraiment fondamentale — ouvrir la
communication avec ce cerveau. On lui envoie un message, il répond. Pas de boucle,
pas de mémoire, pas d'outil : juste un aller-retour. La première brique, la plus
simple, sur laquelle tout le reste viendra se poser.

> Le code de cette étape : `step00/agent.py`.

## Questions

1. `max_tokens` fixe la longueur maximale de la réponse. Si la réponse « voulait »
   faire 400 tokens alors que la limite est à 256, que se passe-t-il — le modèle
   résume pour tenir, ou autre chose ?

2. Le modèle est gelé : ses poids ne changent jamais après l'entraînement.
   Pourtant, si tu lui poses deux fois exactement la même question, il peut
   répondre différemment. Comment est-ce possible si rien n'a changé en lui ?

3. Un LLM affirme parfois des choses fausses avec un aplomb total (on appelle ça
   des hallucinations). Pourquoi ? Qu'est-ce que ça révèle sur ce qu'il fait
   *vraiment* quand il répond ?

## Ouverture

Cet « agent » est totalement amnésique : il oublie tout à la seconde où il répond.
Lance le script deux fois — d'abord « je m'appelle Léo », puis « comment je
m'appelle ? » — il n'en aura aucune idée.

Alors comment ChatGPT et Claude ont-ils l'air de se souvenir de la conversation ?
L'astuce est plus simple qu'on croit — c'est le step 1.