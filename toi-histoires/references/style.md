# Style visuel

## Personnages
- **Tête** ronde, environ 37 % de la hauteur. Le héros n'a ni nez ni oreilles ; les autres ont un petit nez et des oreilles. Ombre douce d'un côté, fin reflet de l'autre.
- **Contour** presque noir, épais et régulier.
- **Peau** : blanche par défaut (`skin=None`). En option : `skin='ebene'`, `'brun'`, `'caramel'`, `'miel'`, `'clair'`, ou un code `'#...'`.
- **Yeux** : ils font le jeu. Grand blanc de l'œil, pupille noire ; paupière plate pour blasé ou malin ; petites pupilles pour le choc.
- **Un seul signe** dont on se souvient par personnage : une mèche, un pansement, des lunettes rouges. Un, pas cinq. Deux personnages d'un même plan n'ont jamais la même couleur, ni celle du mur derrière eux.
- Chacun se reconnaît de loin : **une couleur forte**, une coiffure, un ou deux accessoires.
- **L'état se voit sur le corps** : sueur, cernes, visage rouge, taille qui change.
- **Mains** : gants de dessin animé, ronds, d'une seule pièce ; coudes et genoux souples.
- **Corps humain** (`engine/corps.py`) : épaules tombantes fondues dans le buste, taille, bras qui s'affinent au coude et au poignet, cuisse, genou et mollet, plis du tissu, vraies baskets. Même qualité de face, de trois quarts, de profil et de dos. Ne remets jamais de bras raides le long du corps : garde les poses de `moves.py` ou plie un peu le coude.
- **Jeu** : la pose tient, le visage change ; gestes courts et clairs ; petite respiration.

**Distribution prête** (`scripts/engine/distribution.py`) :
```python
def people(s): return distribution(STYLE,'toi','maman','papa')     # STYLE : 'blanc', 'africain', 'varie'
```
Noms : toi, maman, papa, ami, amie, prof, mamie, papi, voisin. Un mot change toute la famille, sans toucher aux plans. Ajoute un personnage : `{**distribution(STYLE,'toi'), 'chef':Toon('chef',top='costume',...)}`. Dans le style blanc, aucun personnage n'a de `skin` ; dans les autres, donne-lui-en un.

Le héros `toi` mesure `.8` (enfant) ; `s.T['toi'].size=1` pour un adulte. Ne change ni sa coiffure ni son sweat dans une même série. Ne lui donne jamais une tête blanche sans mèche avec un sweat bleu : c'est le héros de la chaîne TOI.

## Lieux
3D lisse sans contour, ombres douces, **décor aux couleurs un peu sourdes et personnages aux couleurs vives** : c'est ce contraste qui les fait ressortir. Prêts :

| `scene(...)` | Lieu |
|---|---|
| `maison` | cuisine et salle à manger, carrelage à motifs, frigo couvert de papiers |
| `salon` | canapé, bibliothèque, télé, porte d'entrée |
| `chambre` | lit, bureau, jouets, guirlande |
| `classe` | tableau vert avec texte, 6 tables doubles |
| `boutique` | épicerie, rayons pleins, fruits |
| `rue` | boulangerie, café avec terrasse, librairie, voitures, passage piéton |
| `terrain` | foot, piste, tribune, buvette, tableau des scores |

Le texte en haut de chaque fichier de `scripts/sets/` donne les coordonnées des meubles et la place de la caméra. Lis-le avant d'écrire un plan.

**Nouveau lieu ou lieu adapté à l'histoire :** copie le fichier le plus proche dans le dossier de l'histoire sous un autre nom (`ma_cuisine.py`), remplace `from .parts` et `from .objets` par `from sets.parts` et `from sets.objets`, puis utilise ce nom dans `scene(...)`. La première utilisation prend 1 à 2 minutes.
- Murs et sols : `room(..., tlo='lambris', tup='feuilles', ftex='ciment')`. Motifs et images : liste en haut de `engine/art.py`.
- Objets : `sets/objets.py` (plantes, radiateur, bocaux, canapé, télé, vélo, voiture, terrasse, enseigne, chat...). Meubles et maisons : `sets/parts.py`.
- **Écrire un texte dans le décor** : `K.panneau(x,y,z,largeur,hauteur,'craie|ligne 1/ligne 2')`, `'texte|SOLDES|#encre|#fond'`, `'postit|clés !'`, `'calendrier|MARS'`, `'liste|a/b/c'`, `'ardoise|MENU/...'`. Sers-t'en pour raconter : le texte du tableau, de l'affiche ou du mot doit parler de l'histoire. Relis l'orthographe.

**Un lieu vivant**
- 25 objets ou plus, à des hauteurs différentes, un peu de travers. Chaque objet dit qui habite là.
- Jamais une grande surface unie : papier peint, lambris, carrelage, affiches.
- 3 ou 4 couleurs principales par lieu ; aucune ne doit être celle du vêtement du héros.
- Rien de haut devant la caméra, ni là où les personnages marchent.
- Aucune vraie marque, aucun vrai logo, aucun décor recopié d'une autre chaîne.

## Lumière
`jour`, `matin`, `soir`, `nuit`, `nuageux` dehors ; `maison_jour`, `maison_soir`, `maison_nuit` dedans ; `danger` (rouge, quelques secondes) ; `reve`. Réglage fin : `look('jour',sun=(-.8,-.5,.5),mul=(1,.95,.9))`. Une scène garde une seule lumière.
