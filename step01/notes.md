# Step 1 — Le host

## Explication

Au step 0, notre agent oubliait tout d'un appel à l'autre : le modèle est sans
état. Le step 1 corrige ça — mais d'une façon plus bête qu'on ne l'imagine.

On enrobe le LLM dans une boucle. Au lieu de ne lui envoyer que ton dernier
message, on garde toute la conversation et on la lui renvoie en entier à chaque
tour.

Le point important : le modèle, lui, n'a pas changé. Il reste exactement aussi
amnésique qu'au step 0. Ce qui « se souvient », c'est le programme autour de lui,
qui rejoue toute la transcription à chaque appel — c'est ça, le truc tout bête
derrière la mémoire de n'importe quel chatbot. La mémoire ne vit pas dans le
cerveau, mais dans le programme qui l'entoure.

Et ce programme a un nom — c'est **le terme à retenir de cette étape : le host**.
Le host, c'est tout ce qui enveloppe le modèle et orchestre l'échange : il tient
la conversation, décide quoi envoyer au cerveau, lit la réponse, et recommence.
Le modèle *pense* ; le host, lui, fait tourner toute la mécanique autour. Tous les
outils que tu utilises — ChatGPT, Claude, Cursor — sont des hosts : un cerveau (le
LLM) enveloppé dans un host. Le nôtre, pour l'instant, tient en une boucle `while`.

> Le code de cette étape : `step01/agent.py`.

## Questions

1. Tu renvoies toute la conversation au modèle à chaque tour. Quel est le coût
   caché de cette approche quand la discussion s'allonge — et pas seulement en
   argent ?

2. Si, entre deux tours d'une même conversation, tu remplaçais le LLM par un
   modèle complètement différent, est-ce qu'il « saurait » quand même ce qui s'est
   dit avant ? Pourquoi ?

3. Dans la boucle, on enregistre aussi la réponse de l'assistant, pas seulement
   les questions. Que se passerait-il si on ne gardait que les tours de
   l'utilisateur ?

## Ouverture

Cet agent sait discuter et garder le fil d'une conversation. Mais il ne sait
toujours rien *faire* : demande-lui la date du jour, il l'ignore ; demande-lui un
calcul précis, il bluffe. C'est un cerveau dans un bocal — il pense, mais il n'a
ni yeux ni mains sur le monde réel.

Comment lui donner des mains ? C'est le step 2 — et c'est là que le chatbot
devient un agent.