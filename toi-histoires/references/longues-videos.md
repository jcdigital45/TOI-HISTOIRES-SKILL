# Vidéos longues (plus de 3 minutes)
Une longue vidéo se fabrique en **parties de 2 à 3 minutes**, collées à la fin. Ainsi une erreur ne touche qu'une partie, et l'utilisateur voit le début avant d'attendre le reste.

**Temps honnête :** environ 20 minutes de calcul par minute de vidéo en 1080p. 10 minutes de film = 3 à 4 heures de calcul, en plusieurs messages. Dis-le avant de commencer et propose de tester d'abord avec 1 minute.

## Le script
Écris **tout** le script d'abord, jamais partie par partie. Une surprise toutes les 2 minutes, au plus :

| Minutes | Il se passe |
|---|---|
| 0 à 0:15 | l'image la plus folle, prise plus loin dans l'histoire, puis « mais d'abord, ce matin... » |
| 0:15 à 2 | la règle et ses premiers effets drôles |
| 2 à 4 | le pouvoir ou le problème grandit ; une erreur visible |
| 4 à 6 | quelqu'un d'autre est touché |
| 6 à 8 | la vérité cachée ; ce qui semblait clair change de sens |
| 8 à 10 | le choix, le prix, la dernière blague préparée au début |

Coupe les parties sur un moment d'attente, jamais au milieu d'une phrase. Numérote-les dans des blocs séparés, avec seulement les mots à dire.

## La voix
Un seul MP3 suffit : garde-le entier et découpe-le toi-même aux bons endroits avec `ffmpeg`. Si l'utilisateur utilise un générateur de voix, conseille 2 à 3 minutes à la fois : la voix reste plus régulière et une erreur coûte moins.

## Fabriquer
```bash
python3 SKILL/scripts/histoire.py nouveau   film-1
python3 SKILL/scripts/histoire.py suite     film-1 film-2      # mêmes personnages, mêmes lieux
python3 SKILL/scripts/histoire.py assembler mon-film.mp4 film-1 film-2 film-3
```
- Finis la partie 1, montre-la, et demande : « A) Je continue  B) Je veux changer quelque chose ». Une remarque sur la partie 1 vaut pour toutes les suivantes.
- Ne touche plus à `people`, à STYLE ni aux lieux ensuite. Pour un nouveau personnage, ajoute-le seulement.
- Pas de noir à la fin d'une partie, sauf la dernière : `END` = la fin exacte du dernier plan de `cuts` (dans l'exemple, `END` dépasse et donne 0,2 s de noir). La musique finit la partie sur une note tenue ou un silence, et la suivante repart avec la même gamme et le même motif.
- Même `--size` partout. Reste dans la même conversation : les fichiers y sont gardés.
- Après `assembler`, regarde une image avant et après chaque jonction.
