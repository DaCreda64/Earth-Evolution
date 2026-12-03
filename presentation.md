# EARTH EVOLUTION

## Présentation globale

Earth Evolution est un jeu de gestion en 2D où le joueur doit développer sa civilisation en gérant à la fois ses ressources matérielles ou humaines mais aussi son impact sur la planête.
Nous avons eu cette idée lors d'un projet de NSI, où nous voulions créer un jeu de gestion avec une gestion de la population et des ressources. Or, lorsque nous avons appris la thématiques des trophées NSI 2026, donc "Nature et Informatique", nous avons décidé de l'intégrer au projet sous la forme d'une gestion de la pollution, représentée par le taux de CO2 dans l'air en ppm.

Le but de ce jeu se dessina alors: il devait être plaisant à jouer, mais dans le même temps sensibiliser le joueur: quelles sont les technologies qui polluent aujourd'hui, comment équilibrer la production vs l'émission de gaz à effet de serre, etc.

Cela a été le fil conducteur de la fabrication de ce jeu: savoir où était l'équilibre entre un jeu dur où le joueur allait devoir faire attention à ce qu'il faisait, quitte à le rendre moins divertissant, et un jeu facile où le joueur pouvait faire ce qu'il veut sans conséquence, quitte à perdre le côté instructif
Au final, on en est arrivé à un bon équilibre, où le joueur peut optimiser sa partie pour la jouer du mieux possible, mais où il peut aussi polluer plus mais arriver à gagner s'il sait où est la limite.

## Présentation de l'équipe

Dans ce projet, nosu avons été deux à développer:
 - Noëlian CREDA, qui s'est occupé du texturing, rédaction des fichiers du dossier projet, et de la vidéo
 - Tom Gonnessat, qui s'est occupé du bêta testing tout au long de l'avancée du code et qui à travaillé sur l'équilibrage du jeu

En plus de ces tâches individuelles, chacun s'est occupé d'une partie du code. Noëlian à fait la partie "technique", qui consiste à faire marcher les systèmes du jeux, les algoritmes de test, etc, tandis que Tom s'est occupé de la partie du rendu, comment afficher les menus, la map, etc, et à fait un peu de débug.

Pour développer ce jeu, nous avons passé environ trois mois, notamment à cause de différentes restructurations du code. Nous avons commencé en Novembre jusqu'à Décembre 2025, période qui nous a permis de créer les bases du jeu, puis de mi Janvier à Mars 2026 où nosu avons implémenté tout le reste.

## Étapes du projet

L'idée nous est donc venue lorsque nous avons appris le thème des trophées.
Nous avons d'abord commencé par brainstorm le projet, quel module utiliser, comment faire un système de sauvegarde, comment afficher une map, etc.
Puis nous avons commencé à coder, et là le projet s'est créé en deux étapes majeures:
D'abord, il a fallu faire ce que l'on a appelé le "moteur du jeu", c'est à dire les différents algorithmes qui vont permettre au jeu de marcher et qui seront utilisés pour créer les fonctionnalités. Cela inclus le système de sauvegarde et de chargement de map, les menus, le système de rendu, etc.
Ca a été le travail de deux mois, puisqu'il s'agit de la plus grande partie de ce code.
Ensuite, il a fallu créer les fonctionnalités du jeu: faire un système de gestion de ressources, de placement des bâtiments, de gestion des évolutions.
Ceci nosu à occupé pendant un mois environ, où nous avons implémenté ces système et également fait beaucoup de bêta testing pour équilibrer le jeu et surtout vérifier que tout marche correctement

## Validation de l’opérationnalité et du fonctionnement 

Le projet est actuellement fini et jouable. Nous avons plusieurs fois vérifié l'absence de bugs, notamment en bêta-testant.
A ce propos, nous n'avons pas eu trop de soucis de dernière minute, puisqu'à chaque fois que nous implémantions une nouvelle fonctionnalité, un nouvel algorithme, nous testions si il marchait dans tout les cas possibles de son utilisation. Nous avons cepe,ndant eu quelques problèmes notamment avec le système de pause du jeu (utilisé lors de l'ouverture du menu et de l'apparition des évolutions) qui faisait planter certaines boucless de test et d'affichage, mais cela à été vite réglé en désactivant certaines variables lors de la pause.

## Ouverture 

Globalement, ce projet nous à beaucoup apporté. En effet, nous avons appris le fonctionnement d'un nouveau module vraiment puissant, mais pas seulement: créer ce jeu nous a permis de développer nos compétences en python, en nous entraînant sur des bases de POO, de fonctions de test, de gestion de données.
Hors Python, il nous a permis de développer des compétences en game design basique, avec la notion d'équilibrage de la difficulté et de jouabilité du jeu (commandes, etc)

Pour ce qui est du jeu, on en est assez fier. Ca a été beaucoup de travail, de temps passé dessus, et au final le résultat n'est franchement pas mauvais.
Cependant, je pense qu'on aurai pu l'améliorer. Déjà, en mettant plus d'évolutions. En effet, si on accélère pas le jeu avec les labo de recherche, le jeu peut être ennuyant sur le long terme. Donc faire des évolutions tout les cinquantes ans au lieu de cent aurai pu permettre de moins s'ennuyer.
De plus, l'équilibrage n'est pas encore parfait, il en est même loin. Les bâtiments produisent trop de CO2, ce qui amène souvent le taux de CO2 dans l'air à la fin de la partie au dessus de 1000ppm.
Dernier point, l'éditeur de map. C'est un outil que nosu avons développé en parallèle du jeu pour nous permettre d'éditer la map, puis que nous avons transformé en un outil pour faire des maps custom. Je pense que l'intégrer au projet de base aurai pu être une bonne idée, puisque dans l'état actuel il est très largement invisibilisé.

En conclusion, on peut dire que ce projet fut un vrai plaisir à développer, qu'il nous a beacoup apporté, et qu'on en est vraiment fier, mais qu'il est cependant toujours améliorable.