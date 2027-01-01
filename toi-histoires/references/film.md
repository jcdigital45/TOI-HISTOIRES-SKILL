# film.py
Un fichier Python par histoire. Pars de `exemples/menteur/film.py`.

```python
from engine.studio import *
STYLE='blanc'
NOM='mon-histoire'                       # nom du fichier vidéo
LINES=[('n1','Et si...'),('m1','À table !',dict(qui='maman',voice='femme',gap=.1))]
# MP3='voix.mp3'                         # la voix de l'utilisateur à la place
class Histoire(Film):
    cuts=[('s1',1.9)]        # nom du plan, seconde où il FINIT
    END=1.9                             # fin de la vidéo
    def people(s): return distribution(STYLE,'toi','maman')      # STYLE='blanc' par défaut
    def s1(s,t,T,W,H):                   # t = secondes depuis le début du plan, T = sa durée
        return s.scene('rue',((0,-4,1.4),(0,0,1.1),52),'jour',
                       [('toi',debout(t),face('content',blink=blink(t)),(0,0),math.pi)],W=W,H=H)
MUSIC=dict(gamme='joyeuse',tempo=112,seed=NOM)
def music(M): ...
def sound(A): ...
```

Axes : x vers la droite, y s'éloigne de la caméra habituelle, z vers le haut, en mètres. **Orientation** : `math.pi` = face à la caméra, `0` = de dos, `math.pi*1.5` = vers la droite de l'image, `math.pi/2` = vers la gauche, `math.pi±.4` = trois quarts.

## scene
`s.scene(lieu, cam, lumiere, acteurs, props=[...], W=W, H=H, focus=None, ap=0, hide=None)`. Acteurs : `(nom, pose, visage, (x,y) ou (x,y,z), orientation)`. Dans une pose : `air=1` en l'air, `desk=1` mains posées sur une table devant, `mul=(.7,.7,.8)` pour assombrir une personne. Ensuite `s.px(point)` donne la place d'un point à l'écran, pour les effets.

**Changer la taille d'une personne** (rapetisser, géant) : `s.T['toi'].size=.13` au début de chaque plan. Sur un tapis, monte ses pieds (`z=.045`) ; ailleurs, un tout petit personnage se met à `z=.012`.

## Toon (une personne)
`Toon(nom, size=1, head=1, wide=1, skin=None, hair, hair_col, top, top_col, trim, inner, bottom, bottom_col, shoe, shoe_col, soulier, cou, revers, pattern, pat_col, lash, moustache, moustache_col, barbe, lunettes, chapeau, chapeau_col, acc, age, badge, sac_col, attaches_col, solaires)`

| Option | Valeurs |
|---|---|
| size | .66 petit enfant, .80 enfant, .92 ado, 1 adulte, 1.08 grand |
| hair | meche (le héros), frise, afro, fade, court, bol, herisse, bob, long, chignon, queue, couettes, tresses, chauve, side |
| top | **blazer, costume, robe** (luxe), manteau, chemise, veste, pyjama, hoodie, tshirt, pull, maillot, ecole, boubou, tunique, pagne (ensemble long) |
| bottom | costume (pantalon de tailleur), soiree (robe longue), jupe, pyjama, bouffant, ample, jean, short |
| soulier | basket (blanc et or, par défaut), cuir (soulier verni), talon (escarpin), lapin (chausson) ; `shoe` = sa couleur |
| cou | cravate, papillon, ouvert, roule (col roulé) : avec costume ou blazer ; `revers` = couleur des revers |
| pattern | carreaux, rayures, rayures_verticales, bande, pois, fleurs |
| chapeau | calot, turban (aussi foulard de tête), casquette, bonnet, casque, chapeau |
| moustache / barbe | petite, grande / petite, longue |
| lunettes | une couleur ou None, solaires=True pour les verres noirs |
| sac_col / attaches_col | couleurs indépendantes des bretelles du sac et des liens de couettes |
| acc | tuple : montre (or), collier (or), perles, boucles (d'oreilles), bracelets, sac, foulard, medal, badge, tablier, chaussettes, fleurs, ruban |
| age | jeune, vieux |

`inner` = chemise sous une veste. `trim` = bordures et cordons. `lash=True` = cils.

Garder le même identifiant entre les parties. Utiliser `distribution(STYLE,'toi','soeur','soeur_1826','garde')` ou `from engine.distribution import petite_soeur` pour changer de tenue à âge constant. Les clés `sacL` et `sacR` de `personne.bones(pose,pos,cap)` suivent les bretelles. Voir `references/jeu.md` pour `reaction`, `ancre` et `contact`.

## Animal
`Animal(nom,'chien' ou 'chat',size,col,ventre,collier,noeud,lunettes,lash)` : voir `style.md`.

## Visages
`face(humeur, **changements)`. Humeurs : normal, content, rire, fier, blase, colere, crie, surpris, peur, triste, pleure, douleur, pense, amour, timide, fatigue, endormi, malin, emerveille, calme, parle, patronne, brave, soulage.

Changements : `eyes` (dot, half, angry, wide, happy, closed, squeeze, cry, heart, star, spiral, x), `look=(x,y)` de -1 à 1 (+y = **bas**), `brow=(hauteur,inclinaison)` (+ colère, - tristesse), `brow2` pour l'autre sourcil, `mouth` (line, flat, smile, smirk, frown, side, wavy, o, talk, open, shout, grit, grin, tongue), `k` ouverture de la bouche, `blink`, `blush=1`, `sweat=.2+t*.3`, `bags=1` cernes, `rouge=1`, `veine=1`, `pupil`, `stretch`.

Personne qui parle : `m=s.mouth(s.now,'m1')`, puis `mouth='talk' if m>.08 else 'line', k=m` pour la phrase `m1`.

## Poses

Pour un déplacement, appeler `trajet` comme indiqué dans `jeu.md`. Les appels `marche` et `course` isolés ne renvoient que la pose locale. Pour les plans à deux mains, consulter également les points de prise dans `jeu.md`.

debout(t), marche(phase), course(phase), assis(t,z=.32,table=None) (table=.62 : mains sur la table), au_sol(t), allonge(t), dort(t), pointe(direction,'R'/'L',t), salue(t), mains_hanches(t), bras_croises(t), pense(t), parle(t), saute_joie(t), danse(t), tremble(t), sursaute(t), pousse(t), tire(t), souleve(k,t), tient(point,t), telephone(t), ecrit(t), frappe(k), vole(t), desespoir(t), mains_jointes(t), applaudit(t).

Combiner : `{**debout(t),'head':(lacet,tangage,roulis),'lean':.2,'tete':1.6}`, `blend(poseA,poseB,k)`.

- `head` : + = sa droite, + = vers le haut. `lean` en avant, `side`, `twist`, `hip=(x,y,z)`, `squash`, **`tete` = taille de la tête**, `string` balance cordons et cheveux, `roll`/`tilt` avec `pivot` tournent tout le corps.
- `hL`, `hR` : `dict(p=(x,y,z), hand=..., dir=(x,y,z), z='top')`. `p` se mesure depuis les pieds (poitrine .95 à 1.05, visage 1.35) ; `**{'from':'head'}` ou `'chest'` mesure depuis là (obligatoire si la personne est assise au sol) ; `world=(x,y,z)` pose la main sur un point du lieu. hand : rest, open, flat, stop, fist, hold, thumb, point, peace.
- Téléphone à l'oreille : `dict(p=(.335,.06,-.07),**{'from':'head'},hand='hold',dir=(-.2,.1,1),z='top',over=objet('telephone'))`.
- `fL`, `fR` : `dict(p=(x,y,z), pitch, toe)`.
- Objets tenus : `'over':objet('...')` : telephone, tasse, cookie, cuillere, stylo, livre, batte, baton, sac_courses, gamelle, argent, trophy, cle, fleurs, micro, bouteille, chocolat, papier, loupe.

## Objets 3D
À créer une fois dans `people()` : `s.b=ballon()`, puis `props=[s.b.at((x,y,z),Rz(a)@Rx(b),echelle)]`. Prêts : ballon, caisse, sac_grain, roue, camion, tricycle (à moteur), rocher. À toi : `T=Thing(); T.box(x,y,z,w,d,h,'#hex'); T.cyl(x,y,z,r,h,col); T.ball(x,y,z,r,col); T.lathe(x,y,z,[(r,z),...],col); T.tube(points,r,col)`.

`FX.choc(im,x,y,t)` : image d'impact, voir `references/camera.md`. `s.defauts()` : liste des têtes coupées ou cachées sur la dernière image.

## Commandes
`installer, nouveau DOSSIER [--modele pas-touche], arc FICHIER.json, bilan DOSSIER [SUITE...], nettoyer, voix [--mots], casting, image 3.2 7.5, bande s4, planche, son, rendu [--size --budget --workers --refaire s3,12.5], controle, textes [--emotions], suite ANCIEN NOUVEAU, assembler SORTIE.mp4 PARTIE1 PARTIE2, miniature`.

Miniature : voir `references/miniature.md`.
