# TOI Histoires

Skill Claude en français, par **JC DIGITAL**. Il fabrique des histoires animées complètes pour YouTube, où le spectateur (« tu ») est le héros.

![Miniature](images/miniature.jpg)

▶️ [Voir la vidéo de démo (20 secondes)](images/demo.mp4)

## Ce que le skill fait

- Idées, script et histoire dans tous les genres : comédie, horreur, émotion, suspense, action, amour
- Voix rapide : les silences sont coupés automatiquement
- Personnages dessinés dans des décors 3D, musique et bruitages
- Vidéo MP4 finie en 16:9
- 2 invites 4K à copier pour créer la miniature dans ChatGPT ou Gemini
- Titre, description et mots-clés

## Les personnages

Au lancement, tu choisis : **blancs** (par défaut), **africains** ou **variés**. Tous portent des tenues haut de gamme : costumes, robes de soirée, blazers, boubous brodés d'or, souliers vernis.

![Personnages](images/personnages.jpg)

## Les décors

10 lieux de luxe : cuisine et salon de villa, suite, école privée, maison de mode, avenue de prestige, club de foot, villa avec piscine, penthouse et grand restaurant.

![Décors](images/decors.jpg)

## Nouveau : des personnages plus vivants

▶️ [Voir la démo « Pas touche ! » (27 secondes)](images/demo-pas-touche.mp4)

- Une petite sœur et des gardes du corps en plus du héros
- Mains, chaussures et marche redessinées ; objets qui passent d'une main à l'autre
- Regards, hésitations et silences qui racontent l'histoire
- Épisodes longs de 15 à 25 minutes : plan complet et contrôle des raccords entre les parties
- Aucun texte posé sur la vidéo, sauf si tu le demandes
- Ton accord est demandé avant de créer une nouvelle image

## Animaux, gros plans et plusieurs voix

- Un chien et un chat qui jouent comme des personnes : [voir la démo « Le patron »](images/demo-le-patron.mp4)
- Très gros plans d'objets en or : montre, téléphone, carte
- Script à plusieurs voix, prêt pour Text to Dialogue d'ElevenLabs
- Contrôle automatique : têtes coupées, personnages coincés dans un meuble

![Gros plans](images/gros-plans.jpg)

## Installation

1. Télécharge le fichier [`toi-histoires.skill`](toi-histoires.skill).
2. Dans Claude, ouvre la partie Skills et ajoute ce fichier.
3. Écris par exemple : « Fais une vidéo TOI Histoires de 1 minute ».

L'exécution de code doit être activée. Au premier lancement, le skill télécharge environ 330 Mo (la voix de brouillon). Compte environ 20 minutes de calcul par minute de vidéo en 1080p.

## Utilisation

Le skill pose quelques questions simples (sujet, durée, genre, personnages), donne le script, puis attend ta voix off en un seul MP3. Tu peux aussi prendre la voix de brouillon gratuite. Ensuite, il va jusqu'à la vidéo finie.

Pour une nouvelle histoire, écris **NOUVEAU**.

## Contenu

| Dossier | Rôle |
|---|---|
| `toi-histoires/` | le skill lisible, fichier par fichier |
| `toi-histoires.skill` | le même skill, prêt à installer |
| `images/` | démo, miniature et personnages |

## Sources et licences

Voir [`toi-histoires/LICENCES.md`](toi-histoires/LICENCES.md).
