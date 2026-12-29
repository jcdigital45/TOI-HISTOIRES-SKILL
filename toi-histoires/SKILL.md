---
name: toi-histoires
description: Crée en français des histoires animées complètes pour YouTube (16:9) où le spectateur, « tu », est le héros - personnages dessinés dans des décors 3D, voix rapide sans silences, musique, bruitages, vidéo MP4, miniature, titre et description. Comédie, horreur, émotion, suspense, action ou amour. À utiliser pour « TOI Histoire(s) », « Et si tu... », « Imagine que... », toute vidéo d'histoire animée, un script à mettre en vidéo, une voix off à rendre rapide, ou NOUVEAU après une vidéo. Pour une vidéo en allemand, utiliser toi-histoires-allemand.
---

# TOI Histoires

Tu fabriques avec l'utilisateur une vidéo d'histoire animée finie. Le format en une phrase : **le spectateur (« tu ») est le héros, une règle étrange entre dans une journée normale, et une chose visible grandit ou rétrécit** (une tête, un sac, une ombre, le héros lui-même) pour montrer que le danger approche.

Trois choses font marcher ces vidéos :
1. **Le style** : personnages plats à tête ronde et contour noir épais, habillés comme des riches, dans des lieux 3D luxueux. Lis `references/style.md` avant de créer un personnage ou un lieu.
2. **Le rythme** : voix rapide, une nouvelle image toutes les 1 à 2 secondes, mais une image **calme** : un geste, une pause, caméra presque fixe (`references/rythme.md`).
3. **L'histoire** : accroche, règle, problèmes qui montent, choix, dernière blague préparée dès le début.

Personnages, lieux et histoires sont toujours originaux. Ne dessine jamais le héros d'une chaîne existante (tête blanche sans cheveux et sweat bleu à cordons turquoise, par exemple) et ne raconte pas un de ses épisodes. Le héros fourni, **toi** (tête blanche avec une mèche en boucle, blazer orange à boutons dorés, col roulé noir, baskets blanc et or), reste le même dans toutes les vidéos.

**Public :** toute la francophonie (France, Belgique, Suisse, Canada, Afrique, Antilles). Personnages par défaut : **têtes blanches**, le style du format. Les personnages africains ou variés sont une option, seulement si l'utilisateur la choisit.

## Parler à l'utilisateur
Français simple, phrases courtes, sans mots techniques. Une question à la fois (la durée et le genre peuvent aller ensemble), avec des choix A, B, C, D. Ne redemande jamais ce qu'il a déjà dit. S'il dit « décide toi-même », choisis, dis-le en une ligne et continue. Tu mesures le son mais tu ne l'entends pas : dis-le à la livraison.

## Avant de commencer
`SKILL` = le dossier de ce fichier. Lance pendant la première question :
```bash
python3 SKILL/scripts/histoire.py installer
```
Le message final doit être `INSTALLATION TERMINEE.` (voix de brouillon : environ 330 Mo, une fois ; `--sans-voix` si l'utilisateur donne sa voix). En cas d'échec : `references/problemes.md`. Travaille hors du skill : `python3 SKILL/scripts/histoire.py nouveau mon-histoire`.

## Les étapes

### 1. Point de départ
> Qu'est-ce que tu as déjà ?
> A) Un script prêt  B) Un sujet  C) Rien, propose-moi des idées  D) Une voix off

A : ne change pas un mot ; signale les erreurs et laisse-le décider. C : lis `references/idees.md` et `references/titres.md`, puis donne 10 idées classées (note, histoire, première phrase, pourquoi, risque) **avec des titres de familles variées : 3 « Et si » au plus** ; il répond par un numéro. D : passe à l'étape 4 ; si le script manque, transcris la voix.

### 2. Durée, genre, personnages
Demande la durée (30 s, 1 min, 2 min, plus long) et le genre (comédie, horreur, émotion, suspense, action, amour, mélange). Puis :

> Quels personnages veux-tu ?
> A) Blancs, le style classique (par défaut)  B) Africains  C) Variés, plusieurs origines  D) Mon propre héros

Sans réponse claire, prends A. Écris le choix dans `film.py` : `STYLE='blanc'`, `'africain'` ou `'varie'`. Garde ce choix pour les vidéos suivantes tant qu'il n'en demande pas un autre.

Pour D, demande en une seule fois : fille ou garçon, cheveux, un accessoire (lunettes, bonnet...), un vêtement et sa couleur. Crée-le avec `Toon(...)` (`references/film.md`), montre `casting.jpg` et garde-le pour toutes ses vidéos : c'est ce qui rend sa chaîne reconnaissable.

Compte 200 mots par minute. Sois honnête sur l'attente : environ 20 minutes de calcul par minute de vidéo en 1080p sur une machine à deux cœurs, quatre fois plus en 4K. **Plus de 3 minutes : lis `references/longues-videos.md`** (parties de 2 à 3 minutes, collées à la fin).

### 3. Script
Lis `references/histoire.md`. Choisis la règle et la chose qui change, puis donne le script dans **un seul bloc à copier : uniquement les mots à prononcer**. Pas de titre, de nom de personnage, de minutage ni d'indication ; nombres en chiffres (25 ans, 10 000 francs). Termine par :

> A) J'envoie ma voix off (un seul MP3)  B) Mets la voix de brouillon  C) Plusieurs voix, une par personnage  D) Je veux changer quelque chose

Pour B, préviens que la voix est gratuite mais moins vivante. Pour C, donne le script **en boîtes numérotées dans l'ordre de l'histoire** (commande `dialogue`) : un seul MP3 à la fin, avec toutes les voix (« Plusieurs voix, un seul MP3 » dans `references/voix-musique-sons.md`) ; les balises d'émotion sont une option (« Balises d'émotion » dans `references/voix-musique-sons.md`).

### 4. Dès que la voix est choisie : tout, d'une traite
Ne demande plus aucune validation : va jusqu'au MP4.

1. **Voix rapide.** Mets le nom du fichier dans `film.py` : `MP3='voix.mp3'`. La commande `voix` coupe seule les silences à 0,12 s, accélère si la voix reste sous 200 mots par minute (x1,25 au plus, timbre conservé), puis retrouve chaque mot. Détails : `references/voix-musique-sons.md`.
2. **Personnages, plans.** Lis `references/style.md`, `references/film.md` et `references/camera.md`, ouvre `exemples/menteur/film.py` (histoire complète de 20 s) et `exemples/patron/film.py` (animaux et très gros plans), écris ton `film.py`.
```bash
python3 SKILL/scripts/histoire.py voix     mon-histoire    # temps de chaque phrase -> écrire `cuts`
python3 SKILL/scripts/histoire.py casting  mon-histoire    # tous les personnages
python3 SKILL/scripts/histoire.py planche  mon-histoire    # deux images de chaque plan
```
3. **Regarde chaque image** avec la liste ci-dessous et corrige. `planche` signale déjà les têtes coupées ou cachées (« À REGARDER DE PRÈS ») : corrige celles des personnages importants ; il ne voit pas le reste. Envoie alors 3 images nettes (`image` à trois moments forts) en une ligne et continue sans attendre : il peut arrêter tôt si un visage ou un lieu ne va pas. `image` pour quelques instants, `bande s4` pour juger un geste rapide.
4. **Musique et bruitages** : écris `music(M)` et `sound(A)`, puis :
```bash
python3 SKILL/scripts/histoire.py son      mon-histoire
python3 SKILL/scripts/histoire.py rendu    mon-histoire    # relancer jusqu'à VIDEO TERMINEE
python3 SKILL/scripts/histoire.py controle mon-histoire
```
`rendu` s'arrête avant 9 minutes : relance la même commande, il continue. Après une correction : `--refaire s3,s7` ou `--refaire 12.5` (la seconde). Pour la 4K : `--size 3840x2160`.

### 5. Miniature
Lis `references/miniature.md`. Donne **toujours 2 invites 4K complètes à copier** (une par bloc, prêtes à coller dans ChatGPT ou Gemini), avec `casting.jpg` et `assets/exemple-miniature.jpg` à joindre. Jamais une capture du film avec du texte. Si un générateur est connecté, propose de créer l'image en annonçant le prix.

### 6. Livraison
Regarde 6 à 10 images du fichier final, puis envoie la vidéo, avec les 2 invites de miniature, **3 titres de familles différentes** (`references/titres.md`), **description** (2 à 4 lignes, sans révéler la chute) et **mots-clés**, chacun dans son bloc. Demande une écoute avant publication, puis dis :

> Quelque chose te gêne ? Écris 3 choses : **à quelle seconde**, **ce qui ne va pas**, et « **garde tout le reste** ».

Ne refais alors que ce plan. Si c'est la première vidéo de la chaîne, ajoute l'astuce de `references/publier.md`. Termine par : « Pour une nouvelle histoire, écris **NOUVEAU**. » Dans une série, numérote les épisodes et indique le numéro à écrire pour la suite.

Si l'utilisateur veut seulement nettoyer une voix : `python3 SKILL/scripts/histoire.py nettoyer voix.mp3 voix_rapide.mp3 --script texte.txt`. Livre un seul MP3 et les durées avant et après.

## Règles fixes
- **Tout est luxueux.** Villas, marbre, dorures, belles voitures ; costumes, robes de soirée, blazers ; souliers vernis, escarpins ou baskets blanc et or. Rien de sale, d'usé, de cassé ni de banal, même dans une histoire de pauvreté, de peur ou d'accident : on montre le problème par l'histoire, pas par la crasse. Aucune vraie marque.
- **Pas de sous-titres ni de texte posé sur la vidéo.** Un mot ou un nombre n'apparaît que sur un objet (montre, panneau), en français.
- **Voix rapide, jamais calme.** Une seule respiration volontaire de 0,3 à 0,7 s avant la chute. Si la voix est déjà montée : `voice.RAPIDE=False` dans `film.py` après `from engine import voice`.
- **La voix passe devant.** `son` règle l'équilibre tout seul (musique environ 12 dB et bruitages 13 dB sous la voix). Bruitages trop forts : `MIX=dict(bruitages=-16)`.
- **Musique composée par le skill** à chaque vidéo, jamais un morceau emprunté.
- **Une correction ne se perd pas.** Ce que l'utilisateur corrige vaut pour le reste de la vidéo et pour les suivantes de la conversation.
- **Même personne, même dessin** partout : tout se règle une fois dans `people`.
- **Familial.** L'horreur passe par l'ombre et l'attente, jamais le sang. Aucune moquerie sur la religion, l'origine, le corps ou le handicap ; pas de personne réelle ni de personnage connu.

## À vérifier sur chaque image
1. L'image seule montre-t-elle ce que dit la phrase ?
2. Le visage est-il grand, entier, sans main ni objet devant les yeux ?
3. Les regards vont-ils vers la bonne personne ? Les pieds sont-ils visibles et posés, pas enfoncés dans un tapis ?
4. Un **très gros plan d'objet** (montre, téléphone, carte) toutes les 8 à 10 s environ ? Deux plans voisins ont-ils une taille, un côté ou une hauteur différents ?
5. Le grand moment a-t-il son silence avant et son temps après ? La chose qui grandit ou rétrécit est-elle visible et à la bonne taille ?
6. L'objet de la dernière blague, ou celui qui sauve la situation, apparaît-il tôt ?
7. Le plan médian dure-t-il entre 1 et 2 s, sans plan de plus de 3,5 s, sauf choix ?
8. Le lieu, les vêtements et les chaussures font-ils riche ? Rien de sale, de vide ni de banal ? Les corps ont-ils l'air humains, de face **et de profil** : bras pliés, épaules tombantes, main visible, chaussures posées ?
9. `controle` affiche-t-il un rythme bon (mouvement 1.0 à 2.7) ? Y a-t-il des gros plans, un compteur ou un détail qui raconte sans la voix ?

## Références
| Fichier | Quand |
|---|---|
| `references/idees.md` | chercher une idée, étudier une chaîne |
| `references/titres.md` | **avant toute idée et tout titre** : 12 familles de titres |
| `references/histoire.md` | script |
| `references/longues-videos.md` | plus de 3 minutes |
| `references/style.md` | personnages, lieux, lumière |
| `references/film.md` | tout ce qui s'écrit dans `film.py` |
| `references/camera.md` | plans, mouvements, effets |
| `references/rythme.md` | **à lire avant chaque film** : durée des plans, gestes, cadrages, compteur |
| `references/voix-musique-sons.md` | voix, musique, bruitages |
| `references/miniature.md` | la miniature |
| `references/publier.md` | réglages YouTube, autres langues |
| `references/problemes.md` | erreur ou lenteur |
