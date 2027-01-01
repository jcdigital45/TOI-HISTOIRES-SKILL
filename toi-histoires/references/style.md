# Style visuel

**Règle numéro 1 : le luxe partout.** Chaque lieu, chaque tenue, chaque paire de chaussures doit faire riche, neuf et propre. Jamais de saleté, de fissure, de tache, de vêtement usé, de quartier pauvre ni de pièce vide. Une histoire d'école se passe dans une école privée, un repas dans une villa, un match dans un club privé.

## Personnages
- **Tête** ronde, environ 37 % de la hauteur. Le frère à la mèche et la sœur aux deux couettes gardent une tête sans nez ni oreilles. Pour les seconds rôles, tenir compte de la coiffure et des accessoires. Ombre douce d'un côté, fin reflet de l'autre.
- **Contour** presque noir, épais et régulier.
- **Peau** : blanche par défaut (`skin=None`). En option : `skin='ebene'`, `'brun'`, `'caramel'`, `'miel'`, `'clair'`, ou un code `'#...'`.
- **Yeux** : ils font le jeu. Grand blanc de l'œil, pupille noire ; paupière plate pour blasé ou malin ; petites pupilles pour le choc.
- **Un seul signe** dont on se souvient par personnage : une mèche, un pansement, des lunettes rouges. Un, pas cinq. Distinguer les silhouettes principales entre elles et du mur derrière elles. Pour les rangs de gardes, répéter les uniformes et isoler le garde important par sa posture.
- Chacun se reconnaît de loin : **une couleur forte**, une coiffure, un ou deux accessoires.
- **L'état se voit sur le corps** : sueur, cernes, visage rouge, taille qui change.
- **Mains à quatre doigts.** Dessiner le pouce opposable et trois doigts arrondis, avec une paume reliée au poignet. Sur une prise, faire passer les doigts autour de l’objet. Garder le poignet dans la manche et placer la montre juste au-dessus de la main.
- **Tête et appuis.** Laisser le regard entraîner la tête et la nuque entraîner les épaules. Garder le col au contact du cou. La jambe libre fléchit, le bras opposé accompagne le pas et l’ourlet libère les lacets. Garder le talon, la semelle, la languette et la pointe de chaque chaussure solidaires de la cheville.
- **Corps humain** (`engine/corps.py`) : épaules tombantes fondues dans le buste, taille, bras qui s'affinent au coude et au poignet, cuisse, genou et mollet, plis du tissu, vraies chaussures. Même qualité de face, de trois quarts, de profil et de dos. Ne remets jamais de bras raides le long du corps : garde les poses de `moves.py` ou plie un peu le coude.
- **Jeu** : la pose tient, le visage change ; gestes courts et clairs ; petite respiration.

**Distribution prête** (`scripts/engine/distribution.py`) :
```python
def people(s): return distribution(STYLE,'toi','maman','papa')     # STYLE : 'blanc', 'africain', 'varie'
```
Rôles disponibles avec `distribution` — `toi`, `maman`, `papa`, `ami`, `amie`, `prof`, `mamie`, `papi`, `voisin`, `soeur`, `soeur_1826`, `garde`. Un mot change toute la famille, sans toucher aux plans. Ajoute un personnage : `{**distribution(STYLE,'toi'), 'chef':Toon('chef',top='costume',top_col='#2a3f7a',trim='#dba832',bottom='costume',bottom_col='#2a3f7a',soulier='cuir',shoe='#1b1a24',acc=('montre',))}`. Dans le style blanc, aucun personnage n'a de `skin` ; dans les autres, donne-lui-en un.

Le héros `toi` mesure `.8` (enfant) ; `s.T['toi'].size=1` pour un adulte. Ne change ni sa coiffure ni son blazer orange dans une même série. Ne lui donne jamais une tête blanche sans mèche avec un sweat bleu : c'est le héros de la chaîne TOI.

### La fratrie dans le temps

Réutiliser les deux couettes brunes et leurs attaches roses. Répéter un même cadrage avec un repère fixe, par exemple une poignée de porte à hauteur du regard puis à hauteur de poitrine. Changer de rôle dans les plans concernés pour que le rendu d’un plan isolé reste identique après une correction.

| Rôle | Taille | Silhouette et tenue |
|---|---|---|
| `soeur` | 0,56 | Jour 1. Pyjama rose satiné à passepoil blanc, chaussons lapin. |
| `soeur_1826` | 0,73 | Jour 1826. Blazer violet à boutons dorés, jupe plissée, sac rose. |
| `garde` | 1,16 | Épaules larges, costume noir, cravate rouge, lunettes opaques. |

Choisir la tenue indépendamment du jour pour garder, par exemple, le même uniforme à cinq ans d’intervalle. Donner un objet distinct à chaque garde si plusieurs apparaissent ensemble.

```python
from engine.distribution import petite_soeur

def people(s):
    acteurs = distribution(STYLE, 'toi', 'soeur_1826', 'garde')
    acteurs['soeur'] = petite_soeur('soeur', style=STYLE, jour=1, tenue='ecole')
    acteurs['soir'] = petite_soeur('soir', style=STYLE, jour=1826, tenue='pyjama')
    return acteurs
```

Utiliser `sac=False` pour retirer le cartable ou `sac=True` pour le garder quelle que soit la tenue. Régler tissu et bretelles ensemble avec `sac_col='#ff399a'`. Pour un autre personnage, choisir `hair='couettes'`, `attaches_col`, `top='pyjama'`, `soulier='lapin'` ou `solaires=True` dans `Toon`. Laisser une marge autour des couettes et des oreilles des chaussons au cadrage.

**Faire vivre le personnage.** Jouer le calme avec `face('patronne')`, la détermination avec `face('brave')`, le retour au calme avec `face('soulage')`. Tenir un temps la bretelle gauche de la main pendant que le bras droit fait barrage. Calculer la prise après la pose et à chaque instant du geste, comme dans `references/jeu.md`.

```python
perso = s.T['soeur_1826']
pos, cap = (0, 0), math.pi
q = debout(t)
bretelle = perso.bones(q, pos, cap)['sacL']  # ou sacR, uniquement avec le sac
q = contact(perso, q, pos, cap, 'L', bretelle, (t-.10)/.35)
```

Vérifier le contact de face et de trois quarts. L’ancre fixe le poignet. Ajuster `dir`, `flip` et la profondeur `z` de la main pour que les doigts recouvrent le tissu sans traverser le menton.

### Autres rôles

**Animaux** (`engine/animaux.py`) : un chien et un chat qui jouent comme des personnes, collier et noeud papillon.
```python
def people(s): return {**distribution(STYLE,'toi'),'rex':Animal('rex','chien'),'mou':Animal('mou','chat',size=.74,collier='#1d5a8a')}
```
Réglages : `col` (pelage), `ventre`, `collier`, `noeud=False` (médaille), `lunettes`, `size` (3 = géant). Poses : `assis_(t)`, `quatre(t)`, `trotte(t*1.2)`, `patte(t,1)`, `couche(t)`, `ordre(t)`, avec `head=(yaw,pitch,roll)`. Mêmes visages que les humains. Caméra : `s.cadre(pos,s.T['rex'].cadre,'visage',...)`. Un animal **blasé** qui commande est plus drôle qu'un animal qui s'agite. Exemple : `exemples/patron`.

**Garde-robe de luxe** (tout est déjà choisi dans la distribution ; pour un nouveau personnage, prends dans cette liste)
- Homme : `top='costume'` (revers satin, cravate et pochette dorées ; `cou='papillon'` pour un nœud, `cou='ouvert'` sans cravate) avec `bottom='costume'` de la même couleur, `soulier='cuir'`, `acc=('montre',)`.
- Jeune : `top='blazer'` (col roulé `inner`, boutons dorés, `revers` d'une autre couleur) avec pantalon `costume` ; baskets blanc et or, sans rien demander.
- Femme : robe de soirée `top='robe'` + `bottom='soiree'`, même couleur, `trim` doré, `soulier='talon'`, `acc=('perles','boucles')` ; ou blazer + `bottom='jupe'`.
- Africain : `boubou` (broderie d'or au col, `trim='#f0c14a'`) avec `pyjama` de la même famille de couleur et `calot` ; `pagne` à motif doré avec `turban`, collier et boucles.
- Sport : `maillot` + `short` seulement sur le terrain, neufs et assortis.
- Couleurs riches : rouge rubis, bleu nuit, vert émeraude, violet, bordeaux, ivoire, or. Pas de gris sale, de kaki ni de marron terne. Un gardien, un livreur ou un voleur est habillé avec la même élégance.

## Lieux
3D lisse sans contour, ombres douces, **décor aux couleurs un peu sourdes et personnages aux couleurs vives** : c'est ce contraste qui les fait ressortir. Prêts :

| `scene(...)` | Lieu |
|---|---|
| `maison` | cuisine et salle à manger de villa : marbre, vert et or, lustres, cave à vin |
| `salon` | grand salon : canapé de velours, piano à queue, cheminée, bibliothèques, lustre |
| `chambre` | suite de l'héritier : grand lit bleu et or, bureau de marbre, dressing ouvert |
| `classe` | école privée : tableau au cadre doré, tables d'acajou, chaises de velours |
| `boutique` | maison de mode : sacs, escarpins, parfums, robes et costumes |
| `rue` | avenue de prestige : couture, joaillier, chocolatier, grand hôtel au tapis rouge, voitures de sport |
| `terrain` | club de foot privé : pelouse parfaite, tribune de marbre, palmiers |
| `villa` | villa blanche vue du dehors : piscine, terrasse de marbre, transats, voiture de sport |
| `penthouse` | bureau du patron au dernier étage, la nuit, ville illuminée (`maison_nuit`) |
| `restaurant` | grand restaurant : nappes blanches, damier de marbre, lustres |

Le texte en haut de chaque fichier de `scripts/sets/` donne les coordonnées des meubles et la place de la caméra. Lis-le avant d'écrire un plan.

**Nouveau lieu ou lieu adapté à l'histoire :** copie le fichier le plus proche dans le dossier de l'histoire sous un autre nom (`ma_cuisine.py`), remplace `from .parts`, `from .objets`, `from .luxe` et `from . import mots` par `from sets.parts`, `from sets.objets`, `from sets.luxe` et `from sets import mots`, puis utilise ce nom dans `scene(...)`. La première utilisation prend 1 à 3 minutes, ensuite c'est immédiat.
- **Pièce riche en une ligne** : `salle(...)` dans `sets/luxe.py`, puis `lustre`, `colonne`, `rideaux`, `tableau`, `canape_l`, `fauteuil_l`, `table_l`, `cheminee`, `piano`, `tapis_l`, `buste`, `vase`, `sportive`, `palmier`, `fontaine`... Les sols `marbre`, `marbre_noir`, `damier`, `travertin` brillent et reflètent les personnages. `or`, `or_rose`, `argent` sont de vrais métaux.
- Autres matières : `velours`, `capitonne`, `boiserie`, `boiserie_or`, `damas`, `chevron`, `pierre`, `pelouse`, `eau`. Motifs et images : liste en haut de `engine/art.py`.
- Petits objets simples : `sets/objets.py` et `sets/parts.py`. Choisis d'abord dans `luxe.py`. Tous les textes des décors sont dans `sets/mots.py`.
- **Écrire un texte dans le décor** : `K.panneau(x,y,z,largeur,hauteur,'craie|ligne 1/ligne 2')`, `'texte|SOLDES|#encre|#fond'`, `'postit|clés !'`, `'calendrier|MARS'`, `'liste|a/b/c'`, `'ardoise|MENU/...'`. Sers-t'en pour raconter : le texte du tableau, de l'affiche ou du mot doit parler de l'histoire. Relis l'orthographe.

**Un lieu vivant**
- 25 objets ou plus, à des hauteurs différentes, bien rangés. Chaque objet dit qui habite là.
- Jamais une grande surface unie : damas, boiseries, marbre, tableaux au cadre doré.
- 3 ou 4 couleurs principales par lieu ; aucune ne doit être celle du vêtement du héros.
- Rien de haut devant la caméra, ni là où les personnages marchent.
- Aucune vraie marque, aucun vrai logo, aucun décor recopié d'une autre chaîne.

## Lumière
`jour`, `matin`, `soir`, `nuit`, `nuageux` dehors ; `maison_jour`, `maison_soir`, `maison_nuit` dedans ; `danger` (rouge, quelques secondes) ; `reve`. Réglage fin : `look('jour',sun=(-.8,-.5,.5),mul=(1,.95,.9))`. Une scène garde une seule lumière.
