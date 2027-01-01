# Voix, musique et bruitages

## Diriger une scène

Faire entendre ce que le héros croit ou redoute. Si les yeux du personnage démentent la phrase, laisser au spectateur le temps de remarquer ce détail. Tester la même scène avec et sans pause avant la réaction. Garder le silence qui change le sens de la réplique ou du regard. Pendant cette pause, conserver une ambiance discrète et, si utile, le bruit de l’objet observé. Faire reprendre la musique après la décision.

## Piste enregistrée

Décrire les mots exacts dans `LINES`. Pour une prise complète, définir dans `film.py` les secondes du fichier **original**, avant nettoyage, sans le décalage de début du film.

```python
from engine import voice
MP3 = 'voix.mp3'
voice.RYTHME = 185
voice.PROTEGER = [(2.4, 3.2), (8.1, 10.0)]
```

Ces réglages sont facultatifs. En dehors des plages, `voix` resserre les silences d’au moins 0,18 s à 0,12 s, conserve jusqu’à 0,15 s aux bords, puis accélère si le débit est inférieur à la cible. Par défaut, compter 200 mots/min et une accélération maximale de 1,25. En dessous de 8 mots, le moteur évite de déduire un débit. Il ne ralentit jamais automatiquement une prise rapide.

Les zones protégées conservent leur durée et leur vitesse. Un silence détecté qui les chevauche reste entier. Le réglage global de volume et de timbre reste actif. Pour préserver le minutage complet d’une prise déjà montée, choisir `voice.RAPIDE = False`. Pour nettoyer une piste hors du film, par exemple avec deux passages à préserver, utiliser

```bash
python3 SKILL/scripts/histoire.py nettoyer voix.mp3 sortie.wav --script texte.txt --rythme 185 --proteger 2.4:3.2 --proteger 8.1:10
```

Vérifier les temps avec `python3 SKILL/scripts/histoire.py voix mon-histoire --mots`. L’alignement s’effectue après le montage vocal. Le modèle de calage demande environ 300 Mo au premier usage. Si le modèle est indisponible, le découpage selon les silences devient approximatif. Vérifier les mots clés à la reprise d’une pause. Si un message indique une mauvaise correspondance, comparer le texte et l’enregistrement.

Un changement de prise, d’ordre, de nombre de mots, de cible ou de zone protégée invalide le cache correspondant à la prochaine exécution de `voix`. Après tout changement de temps, reprendre les plans concernés, les bruitages et la musique, puis relancer `son` et refaire les images touchées jusqu’au retour en synchronisation.

## Plusieurs voix, un seul MP3

`histoire.py dialogue mon-histoire` regroupe les prises de parole dans l’ordre. Pour un générateur de dialogue, proposer un petit tableau des rôles, âges vocaux et façons de parler. Donner ensuite chaque réplique dans son propre bloc à copier, avec numéro et nom en dehors du bloc. Conserver la même voix par personnage.

Le générateur peut recevoir des blocs séparés. La commande vise des parties de 1 900 caractères. Scinder d’abord toute réplique trop longue. Si plusieurs fichiers sont fournis, les ranger dans l’ordre avec `MP3=['partie1.mp3','partie2.mp3']`. Mesurer les plages de protection sur le fichier assemblé `voix_parties.wav` qui ajoute 0,20 s à chaque partie. Sur une piste unique ou assemblée, `jeu`, `gap` et `speed` ne déplacent aucune parole déjà enregistrée.

## Un fichier par personnage

```python
from engine import voice
MP3 = {'narrateur': 'narrateur.mp3', 'soeur': 'soeur.mp3'}
voice.PROTEGER = {'soeur': [(0.1, 0.7)]}
LINES = [
    ('n1', 'Tu approches la main.', dict(jeu='action')),
    ('s1', 'Pas touche !', dict(qui='soeur', jeu='suspense', emotion='shouts')),
]
```

`histoire.py textes mon-histoire` prépare le texte de chacun. Chaque fichier doit contenir les prises de son personnage dans cet ordre. Sans `qui`, le moteur utilise `narrateur`. Le nettoyage protège les zones de **chaque fichier source**. Le remontage extrait ensuite les répliques individuelles. Indiquer les pauses internes par `PROTEGER` et les attentes **entre** les répliques par `gap` ou `jeu`. Ajuster le débit des répliques enregistrées à la prise.

Pour un outil vocal qui reconnaît les balises de jeu, `textes --emotions` ou `dialogue --emotions` insère des indications telles que `[whispers]` ou `[shouts]` d’après `emotion`. Donner d’abord le texte sans balise. Certains outils lisent les indications à voix haute.

## Voix de brouillon

Utiliser `LINES=[(id, texte, options)]`, avec un identifiant différent par réplique. Garder une voix par personnage parmi `femme`, `femme2`, `homme`, `homme2`. Tester `voice='femme2', pitch=1.2` pour une enfant et `pitch=.88, speed=1.05` pour une personne âgée. Les nombres en chiffres sont convertis pour la lecture.

| Jeu choisi | Pause avant la réplique | Vitesse de synthèse |
|---|---|---|
| Aucun | 0,12 s en brouillon | 1,20 |
| `jeu='action'` | 0,08 s | 1,25 |
| `jeu='suspense'` | 0,38 s | 1,12 |
| `jeu='emotion'` | 0,55 s | 1,03 |

Le réglage explicite `gap` remplace la pause et `at` fixe le départ de la prise. `speed` remplace la vitesse de synthèse. Distinguer `jeu` du texte d’intention `emotion` envoyé à un service vocal.

## Musique

`MUSIC=dict(gamme=..., sa=50, tempo=..., seed=NOM, motif=[(degre,temps),...])`. `sa` indique la note de base. Créer un motif de 5 à 8 notes (0 pour la base). Le faire évoluer au tournant et le reprendre à la fin.

Gammes disponibles — joyeuse, majeure, legere, reveuse, mineure, douce, dramatique, inquietante, sombre.

`M.bed(genre, de, a, k0, k1, tune=True)` remplit un passage, de la force k0 à k1. Choisir parmi tension, combat, amusant, explication, amour, melancolie, peur, mystere, victoire, nuit. Utiliser aussi `M.motif(instrument,t,octave,battement,force,jusqua,repetitions)`, `M.n(instrument,t,duree,midi,force)`, `M.hit(t,k)` pour un grand accent précédé d’un silence, `M.stop(t,d)` et `M.level((t,gain),...)`.

Instruments disponibles — cordes, violoncelle, flute, clarinette, basson, piano, guitare, marimba, boite (à musique), cuivres, choeur, timbales, taiko, pizz, trem, harmonium, bass.

Changer de musique aux changements de scène. Alléger les notes sous les phrases importantes.

## Bruitages

Utiliser `A(nom, t, gain, pan, vitesse)`, `A.whoosh(t,duree,f0,f1,pic,gain)`, `A.steps([temps],'terre'|'dur'|'bois'|'herbe'|'tapis')`, `A.amb(nom,de,a,gain)`, `A.cloth(t)`, `A.blow(t,g)`, `A.shards`, `A.debris`, `A.chalk(a,b)`, `A.heart(a,b,bpm0,bpm1)`, `A.ring`, `A.sub`, `A.slide(t,f0,f1,duree,gain)`, `A.to(nom,t)` pour finir pile à t et `A.hush(t,d)`.

Chercher un nom avec `python3 -c "import sys;sys.path.insert(0,'SKILL/scripts');from engine.sound import names;print(names('door'))"`. Familles disponibles — applause, bell, bird, breath, campfire, car_horn, cat, chicken, chime, clock_tick, cloth, cow, creak, crickets, crowd, dishes, dog, doorClose, doorOpen, doorbell, drink, drip, eat, footstep_*, forest, gasp, glass, heartbeat, impact*, laugh, leaves, magic, page_turn, pencil, phone_ring, pop, porcelain, rain, roar, scream, slap, snore, splash, thunder, traffic, water_flow, whip, whoosh, wind, zipper, boom-*.

Placer une ambiance discrète par lieu, un son à l’instant du contact et un petit accent sur la blague. Doser les ambiances de .03 à .10, les détails de .1 à .3, les accents de .3 à .6 et le plus gros choc jusqu’à .9. Garder la parole intelligible.

## Équilibre

`son` affiche la musique et les bruitages en dB par rapport à la voix. Viser une musique de −11 à −16 dB, des bruitages de −12 à −17 dB et un pic d’effet sous −6 dB. Vérifier la vidéo finale vers −15 LUFS. Utiliser `MIX=dict(musique=-12, bruitages=-13)` et réduire les valeurs pour un mixage plus discret.
