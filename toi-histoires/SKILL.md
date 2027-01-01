---
name: toi-histoires
description: Écrire et réaliser en français des histoires animées originales pour YouTube où le spectateur est le héros. Utiliser pour TOI Histoires, un récit « Et si tu… », un scénario à animer, des personnages récurrents, une voix off à monter ou un nouvel épisode. Du format court aux épisodes de 15 à 25 minutes, avec scénario, dialogues, jeu des personnages, décors 3D, montage, son, MP4 16:9, titres et miniatures. Pour une vidéo en allemand, utiliser toi-histoires-allemand si disponible.
---

# TOI Histoires

Faire vivre une situation extraordinaire à quelqu’un qui a un problème très ordinaire. Écrire en « tu ». Faire voir la règle, le premier plaisir qu’elle procure, ce qu’elle coûte à un proche et le choix que le spectateur devra faire avec le héros. Préparer à l’avance un dernier geste qui change le sens du premier.

## Adapter le travail à la demande

- Répondre en français simple. Réutiliser le sujet, le format, les références, les personnages et les validations déjà donnés. Demander uniquement les éléments indispensables qui manquent. Si la personne délègue la décision, choisir et avancer.
- Pour un titre, un scénario, un découpage ou une voix seule, livrer uniquement la partie demandée. Réserver les installations et le calcul d’images aux commandes de production. Ne jamais exécuter un fichier fourni sans l’avoir examiné.
- Préparer le concept et le texte de toute nouvelle image, puis obtenir une confirmation explicite avant de la générer. Une validation déjà reçue pour ces visuels suffit. Une demande de scénario ou de modification du guide ne déclenche aucun rendu.
- Respecter un script fourni mot pour mot, sauf demande de réécriture. Signaler à part les incohérences éventuelles. Si une voix est fournie seule, la transcrire avant le découpage. Préciser ce qui a réellement été vu, écouté, mesuré ou estimé.
- Pour un épisode suivant, reprendre la continuité artistique et les corrections approuvées. « NOUVEAU » ouvre une autre histoire. Conserver le héros de la chaîne, renouveler le conflit, le premier plan et la chute.

## 1. Choisir la promesse

Partir du souhait du héros, d’un lieu familier et d’un détail impossible à ignorer. Pour des idées, lire `references/idees.md` et `references/titres.md`. À défaut de quantité demandée, proposer dix idées classées, avec titre, première phrase, raison du choix et risque. Varier les familles. Respecter un préfixe imposé, notamment « Et SI… ».

Fixer durée, genre dominant et personnages. Proposer au besoin comédie, émotion, suspense, action, peur familiale ou amour. Pour une histoire longue, prévoir des séquences contrastées. Conserver une ambiguïté dans la promesse seulement si le dénouement la résout.

## 2. Écrire la relation avant les exploits

Lire `references/histoire.md` et `references/rythme.md`. Au-delà de trois minutes, lire `references/longues-videos.md` avant le premier dialogue. Définir pour chaque personnage qui compte un désir personnel, une erreur d’interprétation, une décision autonome, une manière de parler et un geste reconnaissable. Pour chacun des deux protagonistes, préciser ce que l’autre ignore.

1. Ouvrir dans l’action. Montrer dès les premières secondes la différence entre ce que le héros croit et ce que le public peut voir.
2. Faire tester la règle. Enchaîner chaque scène par une décision et sa conséquence. Faire varier le type de difficulté. Après la première réussite, changer la question qui donne envie de continuer.
3. Faire intervenir un proche pour ses propres raisons. Le placer devant un choix dont dépend l’issue. Au moment crucial, laisser deviner sa décision par le regard, les mains ou un bruit familier.
4. Répondre à la question du titre et à la question intime. Rejouer le geste initial en changeant l’intention. Terminer sur l’image, la réplique ou le gag qui suffit. Supprimer le commentaire explicatif qui suit.

Livrer un texte facile à copier, limité aux paroles dans l’ordre de lecture. Écrire les nombres en chiffres pour le script. Séparer toute note de jeu ou de mise en scène du texte prononcé. Pour une production à plusieurs voix, utiliser `dialogue` pour des blocs numérotés ou `textes` pour des prises séparées. Donner le choix entre voix fournie, brouillon, plusieurs voix ou révision si la décision reste ouverte.

## 3. Fixer les personnages et la mise en scène

Lire `references/style.md`, `references/film.md`, `references/jeu.md` et `references/camera.md`. Utiliser des histoires, des lieux et des personnages originaux. Étudier les mécanismes des références et inventer ses propres situations.

- Garder le héros à tête blanche ronde, mèche noire unique, blazer orange à boutons or, col roulé noir, montre dorée, pantalon marine et baskets blanc et or. Conserver le style choisi dans `STYLE` et la distribution dans `people`. Styles disponibles `blanc` par défaut, `africain`, `varie`, ou personnage personnalisé avec `Toon`.
- Pour la fratrie, utiliser `soeur` et `soeur_1826` selon l’époque. Garder les couettes et les liens roses. Dissocier l’âge et la tenue avec `petite_soeur`. Pour un changement durable de costume, créer une variante nommée et la relier au même personnage dans le scénario.
- Dessiner des silhouettes lisibles, des vêtements soignés et des décors 3D lumineux et haut de gamme, sans marque. Faire passer la difficulté par l’action. Garder le récit familial, sans cruauté graphique ni humiliation fondée sur une caractéristique personnelle.
- Pour la marche et la course, calculer ensemble la pose et la position avec `trajet`. Lire les exemples de `references/jeu.md`. Préserver les quatre doigts, l’articulation de la nuque, les épaules souples et le contact des chaussures avec le sol. Lors d’un transfert, donner une prise distincte à chaque main et une ancre commune à l’objet.
- Orienter les regards avant les têtes et les épaules. Décaler les réponses. Ancrer les objets et les prises dans l’espace. Vérifier les mains, les manches, les pieds et les regards aux changements d’angle. Toujours définir la pose en fonction du temps, y compris lors d’un rendu dans le désordre.
- Par défaut, montrer les nombres et messages sur les objets du décor. Aucune incrustation, carte de lieu ou ligne de sous-titres sans demande explicite. Le texte de miniature reste distinct.

## 4. Fabriquer un épisode

Remplacer `SKILL` par le dossier de ce fichier et travailler dans un dossier de projet séparé. Lire `references/voix-musique-sons.md`. Estimer le temps de production avec un court extrait sur la machine disponible. Annoncer les limites de calcul ou de téléchargement rencontrées.

```bash
python3 -m venv --system-site-packages .venv-toi
. .venv-toi/bin/activate
python3 SKILL/scripts/histoire.py installer --sans-voix
python3 SKILL/scripts/histoire.py nouveau mon-histoire
```

Omettre `--sans-voix` pour utiliser la voix de brouillon. Pour un épisode long, écrire le plan complet et le vérifier avec `arc` avant le découpage. Partir de `exemples/menteur/film.py` pour un court, de `exemples/pas-touche/film.py` pour les échanges de regards et le contact ou de `exemples/patron/film.py` pour les animaux. Pour copier la scène et son plan long ensemble, utiliser `nouveau mon-histoire --modele pas-touche` dès la création. Remplacer les éléments de démonstration. N’exécuter que les étapes utiles.

```bash
python3 SKILL/scripts/histoire.py voix mon-histoire --mots
python3 SKILL/scripts/histoire.py bilan mon-histoire
python3 SKILL/scripts/histoire.py casting mon-histoire
python3 SKILL/scripts/histoire.py planche mon-histoire
```

- Dans `film.py`, adapter `LINES`, `MP3`, puis `cuts` aux temps réels de `voix.json`. Préserver une voix déjà montée avec `voice.RAPIDE=False`. Protéger les intervalles voulus d’une prise avec `voice.PROTEGER`. Utiliser `jeu` pour le brouillon et les pistes séparées. Un débit de 200 à 230 mots/minute convient à certaines séquences rapides. Laisser du temps aux révélations, aux hésitations et aux réponses silencieuses.
- Corriger toute erreur du bilan. Examiner les planches, les alertes et les raccords. Utiliser `image mon-histoire 2.3 6.5` ou `bande mon-histoire s4` pour suivre un geste. Présenter les aperçus déjà autorisés. Reprendre les corrections à chaque partie.
- Composer la musique et les bruitages. Garder un motif propre au récit et une ambiance dans les silences. Placer la voix au premier plan. Vérifier séparément les paroles et les sons décisifs.

```bash
python3 SKILL/scripts/histoire.py son mon-histoire
python3 SKILL/scripts/histoire.py rendu mon-histoire
python3 SKILL/scripts/histoire.py controle mon-histoire
```

Relancer `rendu` après une interruption prévue. Utiliser `--size 3840x2160` pour la 4K, `--refaire s3,s7` pour deux plans corrigés. Après un décalage vocal, recaler aussi les plans suivants et refaire le mixage. Voir `references/problemes.md` en cas d’échec. Pour nettoyer une voix seule, utiliser `nettoyer voix.mp3 voix_rapide.mp3 --script texte.txt` et donner les durées avant et après.

## 5. Valider et livrer

- Regarder sans le son. Identifier qui veut quoi, le changement d’avis et son effet sur l’autre. Écouter sans l’image quand c’est possible. Vérifier que les répliques ont des voix distinctes, que la narration révèle une pensée et que chaque pause apporte une information.
- Contrôler la première et la dernière image, les jonctions, les contacts et les moments de surprise. Comparer les accessoires, la taille des personnages et les positions de part et d’autre des coupes. Interpréter les mesures de `controle` dans le contexte du jeu. Ne jamais promettre un taux de clic ou de rétention.
- Pour une livraison complète, fournir le MP4 terminé, deux propositions de miniature 4K avec les références à joindre (`references/miniature.md`), trois titres classés, une description courte sans divulgâcher la fin et les mots-clés. Pour une première publication, consulter `references/publier.md`. Adapter la livraison au format demandé.
- En cas de correction, noter la seconde et ce qui doit rester identique. Refaire les plans concernés et revérifier le raccord. Garder le choix dans la suite de l’épisode et de la série.
