# Problèmes
| Ce qui arrive | Quoi faire |
|---|---|
| pip n'installe pas | Vérifier le message exact. Utiliser un environnement virtuel dédié et conserver les protections de Python. Si le réseau manque, continuer avec le scénario et le contrôle arc. |
| « Compilateur C absent » | Utiliser un compilateur C disponible dans le projet. Signaler un éventuel blocage de rendu. |
| La voix de brouillon ne se télécharge pas | Demande un MP3 ; tout le reste marche |
| Le modèle de calage ne se télécharge pas | `voix` se cale sur les silences, moins précis avec une voix serrée : compare les temps au texte et corrige `cuts` |
| `rendu` lent ou coupé | Relance la même commande, il continue. N'efface pas le dossier `frames...` entre-temps |
| Mémoire pleine, programme tué | `--workers 1` |
| Une image montre l'ancienne version | `--refaire s3` ; après un changement de personnage ou de lieu, efface `frames1080` |
| Il faut relancer après `--refaire` | relance `rendu` **sans** `--refaire`, sinon les images déjà refaites sont effacées |
| « Voix manquante pour... » | un nom dans `qui` n'a pas de fichier dans `MP3` |
| Erreur dans un plan | `image` à une seconde de ce plan affiche le message |
| Personne coupée ou minuscule | recule l'œil, élargis l'angle, ou change le z du regard |
| Personne cachée | un meuble est devant : déplace la personne ou l'œil |
| Pieds invisibles | un tapis les couvre : `z=.045` |
| Jambes étirées, corps dans un meuble | utilise `au_sol` à la hauteur du meuble |
| Main cassée | garde la main à moins de .42 m de l'épaule ; `z='top'` devant le corps |
| Vidéo trop lourde à envoyer | envoie la version 1080p et dis-le |
