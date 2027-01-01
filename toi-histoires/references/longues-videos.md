# Construire un épisode long

Écrire la trajectoire complète avant le découpage technique. Une partie de rendu peut traverser une étape du récit. Garder une seule histoire et un seul dénouement. Prévoir une durée en fonction du texte lu, des réactions et des scènes sans paroles.

## Écrire quatre questions

1. Que vient-il de se passer et comment vérifier la règle ?
2. Qui va découvrir le secret ? Quelle réussite provisoire le héros peut-il obtenir ?
3. Que coûte cette réussite à un proche ? Quelle information change le sens des scènes précédentes ?
4. Que risque le héros pour réparer ce qu’il n’avait pas vu ? Quelle image répond au titre ?

Pour chaque passage, noter le point de vue, la décision qui provoque le suivant, un détail visible, un changement de connaissance et le lieu. Donner à un proche le pouvoir de changer l’issue. Revoir toute suite de scènes qui se contentent d’augmenter un chiffre.

## Exemple de 20 minutes

Lire `exemples/pas-touche/arc.json` pour les décisions, les rappels et les rôles. Les minutes sont des repères d’écriture à adapter après lecture.

| Temps | Ce que le public cherche à comprendre | Ce qui fait avancer le récit |
|---|---|---|
| 0 à 2 min | Qui commande ici ? | Une consigne au petit déjeuner arrête les gardes. Un homme se trompe de temps. |
| 2 à 5 min | Pourquoi les gardes ont-ils disparu de la cour ? | Retour au premier jour de collège. Le frère réclame de l’espace. La sœur traite avec Marcel. |
| 5 à 8 min | Comment garde-t-elle son secret ? | Elle invente un signal. Le frère se fait enfin un ami et décide de sortir avec lui. |
| 8 à 11 min | Peut-il se passer de protection ? | Il réussit une sortie et renvoie les gardes. Sa sœur surveille pourtant la rue et manque une répétition. |
| 11 à 14 min | Qu’a-t-elle déjà perdu pour lui ? | Les absences sur une partition révèlent ses renoncements. Son dernier concert approche. |
| 14 à 17 min | Les voitures vont-elles s’arrêter ? | Elle s’interpose. L’orchestre attend. Lui connaît le signal, mais réclamer l’escorte le rendra visible. |
| 17 à 20 min | Qui protège qui ce soir ? | Il rappelle les gardes devant ses copains. Elle monte sur scène. Marcel attend enfin son signal. |

Pour **4 à 10 minutes**, fusionner la découverte et le premier essai. Garder une victoire, un prix et un retour. Pour **15 à 18 minutes**, resserrer le retour en arrière et le nombre de tentatives. Pour **22 à 25 minutes**, donner une décision à un autre proche. La faire échouer pour une raison compréhensible et réutiliser son résultat dans le choix final. Garder un temps calme après un moment fort.

## Vérifier la continuité avant le calcul

Dupliquer le JSON exemple dans le projet puis remplacer tout son contenu narratif. Indiquer `duree` et les fins de séquences `fin` en secondes cumulées. Utiliser des identifiants stables pour les personnes et les rappels. Relier les choix à la personne qui les prend. Inscrire un accessoire dans `plante` à sa première utilisation et dans `reprend` lors du retour. Décrire son sens dans le texte. Donner au minimum les étapes `accroche`, `victoire`, `prix`, `choix`, `fin` dans cet ordre. Une étape `scene` permet les développements intermédiaires.

```bash
python3 SKILL/scripts/histoire.py arc projet/arc.json
python3 SKILL/scripts/histoire.py nouveau film-1
python3 SKILL/scripts/histoire.py bilan film-1
python3 SKILL/scripts/histoire.py suite film-1 film-2
python3 SKILL/scripts/histoire.py bilan film-1 film-2
python3 SKILL/scripts/histoire.py assembler mon-film.mp4 film-1 film-2
```

Le contrôle vérifie la structure déclarée. Relire ensuite les choix pour en juger le sens, repérer les coïncidences et vérifier que les indices paient. Pour ajuster les actes, changer les fins des séquences à la main. Ne pas étirer le son pour remplir une case.

## Produire par parties

- Donner le script complet en blocs de deux à trois minutes, paroles seules, en terminant chaque bloc sur une action ou une attente naturelle. Garder les numéros à l’extérieur des mots à prononcer. Pour une piste enregistrée en continu, couper entre les phrases. Recalculer les intervalles protégés en secondes locales de chaque fichier.
- Conserver une fiche de raccord par partie. Y noter le côté du regard, le bras occupé, l’objet et son propriétaire, le lieu, l’heure et les secrets déjà connus. Dans `film.py`, renseigner par exemple `RACCORD_FIN={'cuillere':'soeur/R','heure':'soir'}` puis le même dictionnaire en `RACCORD_DEBUT` de la suivante. À une ellipse, annoncer d’abord le changement sur le dernier plan ou dans la reprise.
- Garder la distribution et les voix entre les parties. Ajouter une variante nommée pour l’âge ou un costume. Dans chaque suite, mettre à jour les répliques, la piste source, les gestes, les sons, les plans, les tenues de pose et les raccords. Contrôler le premier extrait avant les suivants. Tenir compte des retours déjà reçus.
- Éviter le noir entre deux parties. Placer `END` à la fin du dernier plan. Garder le même format et la même cadence. Prolonger la musique par une note tenue ou laisser l’ambiance traverser la coupe. Après assemblage, vérifier l’image et le son juste avant et juste après chaque jonction.
