# Faire jouer une intention

Après `from engine.studio import *`, désigner ce que le personnage voit, l’instant où il le comprend et ce qu’il décide de montrer. Garder la même horloge entre deux angles d’une même action. Utiliser `s.now - debut_action` quand le plan coupe en plein geste.

## Regarder, comprendre, réagir

`reaction(t, regard, humeur, ...)` renvoie une pose et un visage. Donner un regard à l’écran entre −1 et 1, vers la droite pour x positif et vers le bas pour y positif. Choisir une orientation du corps déjà proche de la cible. Pour les profils, contrôler le sens du regard dans le cadre.

- Déclencher les yeux à `debut`. Régler en secondes le délai `retard` avant la réponse, puis `duree` pour la transformation du visage et du buste.
- Ajouter `hesitation=.12` pour laisser monter un seul sourcil avant la réponse. Doser la tête, le buste et les sourcils avec `intensite` de 0 à 1.
- Donner à `avant` et `humeur` un nom ou un dictionnaire `face(...)`. Déclencher la détente à `retour`, après `debut + retard + hesitation + duree`. Sans retour, la réaction reste tenue. Superposer ensuite la bouche de dialogue et les clignements.

## Attraper une manche

La sœur vise le poignet de son frère. Il comprend quand la manche tire. Ici, l’acteur de droite vient légèrement vers la caméra pour laisser voir la prise.

```python
a, b, cap = (-.24, 0), (.24, -.03), math.pi
frere, soeur = s.T['toi'], s.T['soeur']
qa, fa = reaction(t, (.9, .75), 'surpris', debut=.77, retard=.14,
                  hesitation=.10, retour=1.55)
qb, fb = reaction(t, (-.82, .18), 'pense', debut=.10)
cible = ancre(frere, qa, a, cap, 'L', manche=.20)
qb = contact(soeur, qb, b, cap, 'R', cible, (t-.40)/.32)
acteurs = [('toi', qa, fa, a, cap), ('soeur', qb, fb, b, cap)]
```

- Recalculer la cible à chaque image. `ancre` suit le poignet réel, avec `manche` de 0 au poignet à 1 au coude. Le vecteur `decal=(x,y,z)` suit les axes et l’échelle du personnage. Pour un objet 3D, employer par exemple `props=[s.b.at(ancre(frere,qa,a,cap,'L',decal=(0,.08,0)))]`.
- Appliquer `contact` en dernier. Fournir une progression linéaire de 0 à 1. La main accélère puis freine, suit un arc vertical de `.04` m, se ferme en fin de trajet (`main='hold'`) et suit la cible tant que k reste à 1. Pour relâcher, redescendre progressivement à 0. Partir de la pose de base à chaque image.
- Si l’écart dépasse 2 mm, rapprocher les acteurs, ajuster la posture ou baisser `arc`. Réserver `strict=False` aux gestes qui doivent manquer leur cible. L’ancre est celle du squelette. Contrôler la silhouette des doigts, les contours et le recouvrement de la manche avec `bande` sur le plan autorisé.

## Donner du poids à la marche

Définir un trajet rectiligne et une phase continue. Pour accélérer ou freiner, faire varier progressivement la phase en gardant la même origine, la même orientation et la même longueur de pas. Un cycle correspond à deux pas. Pour un virage, préparer un pivot autour du pied posé.

```python
cap = 1.5*math.pi
phase = (s.now-debut)*1.12
q, pos = trajet(s.T['toi'], phase, (-.65, 0, 0), cap, k=1.1)
acteurs = [('toi', q, face('content'), pos, cap)]
```

Garder `k` entre 0 exclu et 1,35. Un cycle avance de 0,74 × taille × k m en marche, ou de 1,28 × taille × k m avec `rapide=True`. La fonction renvoie la position du corps. Éviter de lui ajouter un second déplacement. Le bassin et les épaules tournent en sens opposés. Poser les bruitages à chaque demi-cycle.

## Passer un objet de main en main

Donner un point de prise à chaque main. Dans `exemples/pas-touche/film.py`, la sœur referme les doigts sur un bord du biscuit, puis le frère ouvre sa main. Les deux poignets restent écartés de 9 cm au contact. Cette distance convient à ce biscuit. Recalculer l’écart pour chaque objet.

- Dans `hL` ou `hR`, utiliser `epaule=(écartement, avancée, hausse)` pour accompagner le coude. La direction `dir` s’exprime dans le repère du personnage. Garder le pouce du bon côté de la paume.
- Donner `over` à un seul porteur. Conserver la taille du motif avec `objet_echelle=taille_initiale/taille_du_porteur`. Réserver `big` à une exagération volontaire de la main. Définir `objet_monde` au point d’attache 3D commun, `objet_angle` en radians dans l’image et `objet_flip` à 1 ou −1. Recalculer l’ancre quand la main repart.
- Comparer les images précédant et suivant la prise. Suivre deux repères du motif, la main qui lâche et l’ombre sous chaque semelle. Revoir le geste à vitesse normale puis au ralenti. En cas de recouvrement, ajuster le coude, le cadrage ou l’appui avant de modifier la taille du personnage.
