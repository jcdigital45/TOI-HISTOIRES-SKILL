# Caméra, montage, effets
**Caméra presque fixe : elle avance doucement d'environ 13 % par plan. Les grands mouvements sont gardés pour 1 plan sur 10.** Lis d'abord `rythme.md` ; la caméra se fait avec `s.cadre(...)`, les recettes ci-dessous servent aux cas spéciaux.

## Plans
`cam = (oeil, regard, angle[, inclinaison])`. Un adulte mesure 1,7 m, centre de la tête à 1,39 m (multiplie par `size`). Angles : 58 à 66 large, 48 à 54 moyen, 38 à 46 serré.

| Plan | Recette |
|---|---|
| Ouverture | œil à 5-7 m, hauteur 1.3 à 1.8, travelling lent |
| Deux personnes | œil à 3-3.6 m, regard entre elles à z 1.05 |
| Serré | œil à 1.5-1.9 m du visage, regard à z 1.3, `focus` = distance, `ap=.0025` à `.0035` |
| Très serré | œil à 0.9-1.2 m, regard au centre de la tête |
| Contre-plongée | œil z .3 à .5 ; puissance, peur |
| Plongée | œil z 4 à 12 ; petit, seul, perdu |
| Détail | objet seul, angle 36 à 44, 0.4 à 0.8 s |
| Point de vue | caméra aux yeux du héros |
| Monde géant | héros `size=.13`, œil à z .10, à 0.8-1.1 m, regard z .15 |

- Incline (`.03` à `.10`) pour le trouble ; reste droit pour le calme.
- Change de taille, de côté ou de hauteur à chaque coupe. Reste du même côté de deux personnes qui se parlent.
- Laisse 5 à 8 % d'espace au-dessus de la tête, chapeau compris.
- Les pièces sont ouvertes vers -y : la caméra reste entre y=-3.6 et les personnages, sous z 2.9.

## Très gros plans d'objets (prêts, image complète)
Dessinés en or dans le vrai lieu rendu flou. La manche, la peau et la chemise sont celles du personnage. À rendre directement : `return s.montre(...)`.

| Appel | Ce qu'on voit |
|---|---|
| `s.montre('salon','toi',t,T,W,H,texte='10',sous='SECONDES')` | montre en or au poignet, grand nombre. `alerte=True` : cadran rouge. Sans `texte` : des aiguilles, `heure=(8,30)` |
| `...,doigt=.6,apres='0'` | un index touche la montre à 0,6 s ; le texte devient `apres` |
| `s.ecran('chambre','toi',t,T,W,H,'MAMAN',[(.3,'lui','Tu es où ?'),(1.1,'moi','J arrive !')])` | téléphone, messages qui arrivent |
| `s.ecran('salon','toi',t,T,W,H,'TEMPS',bouton='STOP',doigt=.7,apres='OK')` | application inventée, gros bouton touché |
| `s.carte('salon','toi',t,T,W,H,'DIRECTEUR',['Monsieur Moustache'])` | carte noire et or (invitation, diplôme) ; `noire=False` : ivoire |

Durée 1 à 2 s. Texte très court. Jamais une vraie marque ni une vraie application. Son : `clock_tick`, `pop-1`, `page_turn-1`.

## Le signe du pouvoir, le souvenir, la caméra qui file
- **Pouvoir** : `FX.pouvoir(im,k,col,x,y)` colore le monde quand le pouvoir agit. Choisis **une** couleur et **un** son au début, et garde-les : on comprend sans explication. k monte de 0 à 1 en 0,2 s.
- **Temps arrêté** : donne le même `t` fixe aux poses de tout le monde (`debout(1.)`) sauf au héros, avec `FX.pouvoir`.
- **Souvenir** : `FX.souvenir(im)` : couleurs pâles et dorées, pour revoir un moment du début.
- **Caméra qui file** : `cam,fl=s.file(A,B,t,.6)` avec A et B deux `s.cadre(...)` du même lieu, puis `if fl:im=FX.whip(im,fl)`. Un plan sur dix au plus.

## Le grand choc en 4 plans
Pour **le** moment fort de l'histoire, une seule fois par vidéo. Modèle prêt : `exemples/choc/film.py`.

| Plan | Durée | Ce qu'on fait |
|---|---|---|
| 1. La menace | 1 à 1,5 s | caméra basse, la chose arrive et grossit de plus en plus vite, `FX.speedlines` |
| 2. Le souffle | 0,6 à 1 s | très gros plan calme : un œil, une main. **Plus aucun son** (`A.hush(t_choc,.6)`, `M.stop(t_choc,.6)`) |
| 3. Le choc | 0,42 s | caméra d'un **autre côté** ; `FX.choc(im,*s.px(point),t)` : négatif, puis encre noir et blanc ; `A.blow(t_choc)` |
| 4. Après | 1,2 à 2 s | plan large, `shake(t,.06)`, morceaux et poussière. Le héros n'a pas bougé : c'est la blague. Reste. |

L'image clignote un court instant : jamais deux chocs à la suite, et pas dans une vidéo pour les tout-petits.

## Mouvement de caméra
`k=t/T` va de 0 à 1. `lerp(a,b,E3(k))` doux, `out(k)` arrive vite et se pose, `inn(k)` démarre lentement.
- Avancée : `lerp(loin,pres,E3(k))`. Zoom choc : `out(t/.35,4)` + `FX.zoomblur`.
- Panoramique filé : déplace œil et regard en 0.22 s + `FX.whip(im,t/.22)`.
- Choc : `+shake(t-t_choc,.08)` sur l'œil (`.006` quand le héros est minuscule).

## Mouvement des personnages
- Avant un grand geste, un petit dans l'autre sens (0.1 à 0.2 s) ; puis vite ; puis `bounce` ou `back` pour se poser.
- La tête d'abord, le corps ensuite. Phase différente pour chacun : `debout(t,s)`, `blink(t+2.4)`.
- Grandir ou apparaître : `1+.3*bounce(t-t0,3,7)*(t>t0)` avec `FX.pop` et le son `pop-1` au même instant.
- Calculer la pose et la position ensemble avec `q, pos = trajet(s.T['toi'], s.now*1.12, origine, cap)`. Pour la course, ajouter `rapide=True`. Conserver la même phase à travers les coupes et laisser chaque pied d’appui au même endroit sur le dallage.

## Transitions
Coupes franches presque toujours. Panoramique filé entre deux lieux. `FX.flash` ou noir de 0.1 s seulement sur un vrai choc. Fondu seulement pour le temps qui passe ou un souvenir.

## Effets (x, y viennent de `s.px(point)`)
| Appel | Usage |
|---|---|
| `FX.pop(im,x,y,t-t0,r)` | quelque chose apparaît ou change |
| `FX.speedlines(im,x,y,a,seed)` | course, choc |
| `FX.streaks(im,x,y,dx,dy,n,seed,(l0,l1),largeur)` | traînée derrière un objet rapide |
| `FX.zoomblur(im,x,y,k)`, `FX.whip(im,k)` | zoom choc, filé |
| `FX.sparkle(im,x,y,r,a)` | éclat, idée |
| `FX.flash(im,k)` | image blanche, k de 1 à 0 en 0.1 s |
| `poussiere(dust(pos,t))`, `morceaux(fling(n,pos,t,seed))` | poussière, éclats : dans `props=` |

## Pièges
- Main ou téléphone devant les yeux : écarte la main de 0.35 m de l'axe du visage.
- Personne assise au sol (`au_sol`) : mesure les mains depuis `'chest'`.
- Personne assise sur un meuble : `au_sol` posé à la hauteur du meuble évite qu'elle s'enfonce.
- Personne coupée : recule l'œil ou élargis l'angle de 6 à 10.
