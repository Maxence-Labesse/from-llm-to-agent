# Step 2 — L'agent

## Explication

Au step 1, on avait un cerveau dans un bocal : il pense et discute, mais il ne
peut rien faire dans le monde réel. Le step 2 lui donne des **mains** — des
outils — et c'est ce qui le transforme en **agent**.

Concrètement, on déclare au modèle une liste d'outils (chacun avec un nom, une
description, et la forme de ses arguments). À partir de là, le modèle peut, au
lieu de répondre du texte, émettre une *demande d'outil* : « appelle `calculer`
avec `expr = "1234 * 5678"` ».

Le point central — et c'est ce qui définit l'agent : **le modèle n'exécute rien
lui-même.** Il ne sait toujours produire que du texte ; ici, ce texte est une
*intention*. C'est le **host** qui détecte la demande, exécute la vraie fonction,
et renvoie le résultat au modèle. Le modèle reprend alors la main : il conclut, ou
réclame un autre outil. On boucle jusqu'à sa réponse finale.

Cette boucle — le modèle raisonne, demande une action, observe le résultat,
recommence — c'est le cœur de tout agent. La capacité d'« agir » ne vient pas du
modèle : elle vient du host qui agit *pour son compte*. Un agent, ce n'est pas un
modèle plus malin ; c'est un modèle à qui on a branché des mains.

> Le code de cette étape : `step02/agent.py` et `step02/tools.py`.

## Questions

1. Quand le modèle « appelle » un outil, qui exécute réellement la fonction — le
   modèle, ou autre chose ? Qu'est-ce que ça dit sur ce que le modèle sait faire,
   au fond ?

2. La résolution des outils est une boucle, pas un simple test unique. Pourquoi ?
   Donne un cas concret où il faut plusieurs allers-retours avant la réponse
   finale.

3. Le modèle décide seul d'appeler un outil ou non. Sur quoi se base-t-il ? Et
   qu'arrive-t-il si la description d'un outil est vague ou trompeuse ?

4. La liste des outils est-elle renvoyée au modèle à *chaque* appel, ou une seule
   fois ? Qu'est-ce que ça implique quand la conversation s'allonge ?

## Ouverture

Nos outils vivent *dans* l'agent — deux fonctions dans son propre fichier.
Pratique, mais enfermé : ils ne servent qu'à cet agent, et un outil que quelqu'un
d'autre a construit (sur une autre machine, dans un autre langage, comme un
service) ne peut pas s'y brancher.

Et si un outil vivait *ailleurs*, derrière un protocole standard, pour que
n'importe quel agent puisse s'y connecter ? C'est MCP — le step 3 — où on sort un
outil du script pour le mettre derrière une porte standardisée.