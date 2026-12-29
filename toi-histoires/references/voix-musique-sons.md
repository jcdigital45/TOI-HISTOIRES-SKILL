# Voix, musique, bruitages

## Voix de l'utilisateur
`MP3='voix.mp3'` dans `film.py`, avec les phrases exactes dans `LINES`. `voix` crée `voix_rapide.wav` : silences coupés à 0,12 s, accélération seulement si la voix reste sous 200 mots par minute, volume réglé. Puis un modèle (environ 300 Mo, une fois) retrouve chaque mot ; `--mots` les affiche. Message « ne correspond pas » : cherche la phrase différente et demande à l'utilisateur.

Encore plus rapide : lance d'abord `nettoyer voix.mp3 voix2.mp3 --script texte.txt --rythme 215`, puis `MP3='voix2.mp3'` et `voice.RAPIDE=False`.

Avec une voix aussi serrée, place les respirations dans l'image, pas dans la voix. La voix finie ne bouge plus : tout se cale dessus.

## Plusieurs voix, un seul MP3 (le plus simple)
`histoire.py dialogue mon-histoire` donne le script en boîtes, une par prise de parole, dans l'ordre. ElevenLabs les lit d'une traite avec **Text to Dialogue** (modèles Eleven v3 et v4) et rend un seul MP3.

À donner à l'utilisateur : d'abord un petit tableau (personnage, genre et âge de la voix à choisir, façon de parler), puis chaque boîte dans **son propre bloc à copier**, avec au-dessus son numéro et le nom. Dans le bloc : seulement les mots à dire. Mode d'emploi en 3 lignes :
1. Ouvre Text to Dialogue dans ElevenLabs.
2. Ajoute une boîte par numéro, choisis la voix, colle le texte. Un personnage garde toujours la même voix.
3. Génère, télécharge le MP3 et envoie-le.

Une partie ne dépasse pas 1 900 caractères (la limite est de 2 000 par génération) : `dialogue` coupe tout seul. S'il y a plusieurs parties, il envoie les MP3 dans l'ordre : `MP3=['partie1.mp3','partie2.mp3']`, le skill les colle. Sinon `MP3='voix.mp3'` comme d'habitude. Ne donne pas de nom de voix que tu n'as pas vérifié. Les menus peuvent changer : s'il ne trouve pas, demande une capture.

## Un fichier par personnage
Chaque phrase indique qui parle avec `qui` (sans rien : `narrateur`). `MP3` devient un dictionnaire :
```python
MP3={'narrateur':'narrateur.mp3','maman':'maman.mp3'}
LINES=[('n1','Ta mère t\'appelle.'),('m1','À table !',dict(qui='maman',emotion='shouts',gap=.2))]
```
`histoire.py textes mon-histoire` donne le texte de chaque personnage, dans l'ordre, sans aucun mot en trop. `voix` nettoie chaque fichier, le découpe phrase par phrase et remet tout dans l'ordre de `LINES`. Chaque MP3 contient les phrases dans le même ordre que son texte. Écoute impossible pour toi : fais vérifier le mélange.

**Balises d'émotion (option).** `textes --emotions` ajoute `[whispers]`, `[excited]`, `[nervous]`, `[shouts]`, `[sighs]`... d'après `emotion`. Avec ElevenLabs, elles marchent seulement avec les modèles **Eleven v3 et v4** ; avec un autre modèle, elles peuvent être **lues à voix haute**. Donne donc toujours d'abord le texte sans balise, puis la version avec balises seulement s'il la veut, avec cet avertissement au-dessus du bloc. Une balise toutes les 3 ou 4 phrases suffit ; pas de `[long pause]`, les silences sont coupés de toute façon.

## Voix de brouillon
`LINES=[(id, texte, options)]` : `gap` silence avant (0.12), `at` départ fixe, `voice`, `speed` (1.2), `pitch`.

Voix : `femme` (la plus naturelle), `femme2`, `homme`, `homme2`. Enfant : `femme2`, `pitch=1.2` à `1.3`. Personne âgée : `pitch=.88, speed=1.05`. Le narrateur garde toujours la même voix ; chaque personnage a la sienne. Les nombres s'écrivent en chiffres. Mot mal lu : écris-le comme il se prononce, seulement dans la voix de brouillon. Laisse 0.3 à 0.7 s avant la dernière blague.

## Musique
`MUSIC=dict(gamme=..., sa=50, tempo=..., seed=NOM, motif=[(degre,temps),...])`. `sa` = note de base. Motif de 5 à 8 notes (0 = base), au début, changé au tournant, repris à la fin.

Gammes : joyeuse, majeure, legere, reveuse, mineure, douce, dramatique, inquietante, sombre.

`M.bed(genre, de, a, k0, k1, tune=True)` remplit un passage, force de k0 à k1. Genres : tension, combat, amusant, explication, amour, melancolie, peur, mystere, victoire, nuit. Aussi : `M.motif(instrument,t,octave,battement,force,jusqua,repetitions)`, `M.n(instrument,t,duree,midi,force)`, `M.hit(t,k)` grand accent précédé d'un silence, `M.stop(t,d)`, `M.level((t,gain),...)`.

Instruments : cordes, violoncelle, flute, clarinette, basson, piano, guitare, marimba, boite (à musique), cuivres, choeur, timbales, taiko, pizz, trem, harmonium, bass. Percussions des genres : façon djembé.

Change de musique avec la scène, pas à chaque plan. Moins de notes sous les phrases importantes.

## Bruitages
`A(nom, t, gain, pan, vitesse)` ; `A.whoosh(t,duree,f0,f1,pic,gain)`, `A.steps([temps],'terre'|'dur'|'bois'|'herbe'|'tapis')`, `A.amb(nom,de,a,gain)` ambiance, `A.cloth(t)`, `A.blow(t,g)` gros choc, `A.shards`, `A.debris`, `A.chalk(a,b)`, `A.heart(a,b,bpm0,bpm1)`, `A.ring`, `A.sub`, `A.slide(t,f0,f1,duree,gain)`, `A.to(nom,t)` finit pile à t, `A.hush(t,d)`.

Chercher un nom : `python3 -c "import sys;sys.path.insert(0,'SKILL/scripts');from engine.sound import names;print(names('door'))"`. Familles : applause, bell, bird, breath, campfire, car_horn, cat, chicken, chime, clock_tick, cloth, cow, creak, crickets, crowd, dishes, dog, doorClose, doorOpen, doorbell, drink, drip, eat, footstep_*, forest, gasp, glass, heartbeat, impact*, laugh, leaves, magic, page_turn, pencil, phone_ring, pop, porcelain, rain, roar, scream, slap, snore, splash, thunder, traffic, water_flow, whip, whoosh, wind, zipper, boom-*.

À placer : une ambiance discrète par lieu, un son pour chaque contact visible à son instant exact, un petit accent sur la blague. Moins de bruitages quand une phrase est dite. Gains : ambiances .03 à .10, détails .1 à .3, accents .3 à .6, le plus gros choc jusqu'à .9.

## Équilibre
`son` affiche la musique et les bruitages en dB par rapport à la voix. Bon : musique -11 à -16, bruitages -12 à -17, bruitage_max sous -6 ; vidéo finale vers -15 LUFS. Réglage : `MIX=dict(musique=-12, bruitages=-13)` ; plus bas = plus discret.
