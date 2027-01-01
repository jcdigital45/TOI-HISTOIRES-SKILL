# Rythme, regards et silences

Choisir le temps d’un plan d’après ce que le public doit percevoir. Les durées suivantes servent à un premier montage. Les adapter à la diction, à l’âge du public et à la difficulté de lecture. Aucune mesure de durée ne prédit la rétention.

| Intention | Jeu et son | Montage à essayer |
|---|---|---|
| Accroche | Un objet familier, une conséquence impossible, un témoin | Faire comprendre l’anomalie dans les premières secondes |
| Comédie | Regard avant le corps, petite attente, réponse inattendue | 1 à 2 s par plan, laisser finir le gag |
| Action | Fixer la géographie, accélérer à l’approche du contact | 0,5 à 1,2 s pour les inserts puis revenir au large |
| Suspense | Son reconnaissable, attente, regard vers la source | Retarder la réponse. Garder une ambiance audible |
| Décision | Faire diverger les deux mains ou les yeux et la bouche | 2 à 4 s, parfois 4 à 8 s si la pensée évolue |
| Retombée | Relâcher les épaules, retrouver un motif sonore | Attendre que le geste se termine avant de couper |

## Tester une scène

1. Définir ce que l’on croit juste avant et juste après. Couper sur la nouvelle information. Poser les regards, puis le mouvement de tête et enfin le poids du corps. Décaler les réactions en groupe. La simultanéité peut révéler un ordre ou une habitude.
2. Privilégier un geste principal par plan. Tester une transition de 0,2 à 0,35 s, suivie d’une tenue lisible. Faire varier le départ, la vitesse et la posture de repos. Laisser les mains stables lors d’une hésitation du visage. Voir `references/jeu.md`.
3. Choisir des plans taille ou poitrine pour l’échange, un large pour situer le danger et un détail pour la preuve. Filmer une seconde fois le même cadre si le changement de comportement y gagne. Garder le même axe entre deux regards. Une avancée discrète suffit souvent.
4. Laisser la narration porter une intention ou une erreur. Laisser les images apporter le reste. Couper une version dès la fin de la phrase, une autre après le premier regard de la personne qui reçoit la nouvelle. Garder la plus claire.
5. Pour la voix, utiliser 200 à 230 mots/minute comme repère de passage vif. Retirer les blancs accidentels. Conserver la pause qui permet de comprendre, même si plusieurs moments du récit en ont besoin. Ralentir un passage sensible et garder la musique en retrait.

## Raconter sans écrire sur l’image

Montrer une montre, un message sur un téléphone, un billet, un objet qui change de taille ou deux cadrages éloignés dans le temps. Faire revenir le même signal sonore. Dans une scène d’école, un sac qui passe d’une chaise au sol peut suffire à montrer qu’on garde une place. Éviter tout insert sans fonction. Réserver `s.compteur` et `FX.carton` aux versions avec incrustations explicitement demandées.

## Lire les mesures

Déclarer dans le module `film.py` les plans longs voulus, par exemple `TENUES={'s6':'Elle hésite avant de confier la cuillère.'}`. Utiliser `bilan` avant le rendu pour repérer les longues poses oubliées, la fin de voix coupée et les changements d’identité entre parties. Dans `controle`, examiner les zones immobiles et les mouvements trop forts en tenant compte de leur intention. Garder une pause délibérée même si elle fait baisser la moyenne.

Pour une réplique qui doit finir avant une coupe précise, ajouter dans les options de la ligne `plan='ordre'`. Le contrôle `bilan` compare sa fin réelle à celle du plan désigné une fois la voix calée. Omettre ce champ pour un raccord sonore volontaire.
