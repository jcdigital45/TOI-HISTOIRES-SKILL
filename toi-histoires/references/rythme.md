# Rythme et jeu d'acteur
Repères mesurés image par image sur 10 longues vidéos à succès du genre « tu es le héros » (13 à 22 minutes chacune). **La voix va vite, l'image reste calme.** C'est ce contraste qui fait pro. Une image agitée fait robot.

| Repère | Valeur visée |
|---|---|
| Durée d'un plan | médiane 1,2 à 1,9 s ; la plupart entre 0,7 et 3 s ; un plan de 4 à 8 s de temps en temps pour une émotion |
| Première minute | 30 à 40 plans |
| Voix | 200 à 230 mots par minute, 0,5 s au plus entre deux phrases |
| Caméra | presque fixe : elle avance de 13 % pendant le plan (`cadre(..., k=t/T)`) |
| Mouvement mesuré par `controle` | 1.0 à 2.7 |

## Jouer : un geste, une pause
- Chaque plan contient **une seule action** : tourner la tête, lever une main, cligner, regarder ailleurs. Le geste dure 0,2 à 0,35 s, puis la pose est **tenue**.
- Écris-la avec `gestes(t,[(0,pose),(moment,pose)])` : préparation, passage rapide et arrêt sont automatiques. `parle(t)` fait déjà un geste toutes les 1,3 s.
- Place le geste **sur le mot important** de la voix (temps dans `voix.json`).
- La tête et les yeux bougent d'abord, le corps après. Deux personnages ne bougent jamais au même instant (0,1 s d'écart au moins).
- Visage de base : `blase`, `normal`, `fier` ; yeux mi-clos, petite bouche. Garde `peur`, `crie`, `rire` pour 1 plan sur 5 : ils frappent plus fort.
- Jamais de mains qui s'agitent en boucle, de corps qui se balance ou de tremblement de caméra sans raison.

## Cadrer : des visages grands
`s.cadre(pos, taille, plan, cote, haut, decal, k)` calcule la caméra. Plans : `yeux`, `visage`, `poitrine`, `taille`, `pied`, `large`.
- La moitié des plans en `taille` ou `poitrine`, un quart en `visage` ou `yeux`, le reste en `pied` ou `large`. Un personnage en pied, seul au milieu d'un décor vide, fait amateur.
- Jamais deux fois de suite le même plan. Personne sur un tiers de l'image : `decal=-.14` ou `.14`.
- Assis sur un meuble : enlève `.52*taille` à la hauteur de `pos`.
- Mets de la profondeur : un objet ou une épaule au premier plan, 1 à 4 personnes derrière qui font chacune une petite chose.

## Raconter sans la voix
- **Compteur au-dessus des têtes** : `s.compteur(im,pos,taille,'80 cm',t_depuis_changement)`. Montre la règle de l'histoire (argent, note, jours, taille…). Il change **en même temps** que l'histoire, avec un son. Rouge `#d6322f` en danger, vert `#1f8a4c` en victoire.
- **Carte de lieu** : `FX.carton(im,'LUNDI 8 H','la cuisine',t)` au début d'une nouvelle scène.
- **Très gros plans d'objets**, environ un toutes les 8 à 10 s : `s.montre`, `s.ecran`, `s.carte` (`camera.md`). Ils **prouvent** ce que la voix dit : un nombre, un message, un titre. Une seule information par plan ; le nombre apparaît 0,3 s avant ou pile sur le mot.
- **Le même objet revient à la fin avec un autre sens** : la montre qui comptait contre le héros compte pour lui.
- **Comique froid** : il se passe une chose folle, les visages restent `blase` ou `fier`. `surpris` seulement sur le mot de la surprise, un court instant.
- **Détails** toutes les 5 à 8 images : une main qui ouvre un sac, un écran de téléphone, une horloge, un mot sur un papier.
- **Point de vue** : on voit les mains du héros devant soi, une ou deux fois par histoire.

Ces repères décrivent une manière de filmer. Les personnages, les histoires, les décors et les textes doivent rester les tiens : ne recopie jamais une scène d'une autre chaîne.
