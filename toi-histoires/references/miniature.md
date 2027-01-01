# Miniature

**Une capture du film avec du texte n'est pas une miniature.** Une bonne miniature est une illustration faite exprès : visage énorme, émotion exagérée, couleurs très saturées, une seule idée comprise en 1 seconde, à la taille d'un timbre.

Exemple réussi à regarder avant de commencer : `assets/exemple-miniature.jpg` (modèle avant / après, histoire « J'arrive ! »).

## 1. Choisir la mise en scène
Repérées sur les vidéos les plus vues du format. Choisis celle qui montre le mieux la règle de l'histoire :

| Modèle | Ce qu'on voit | Pour |
|---|---|---|
| **Avant / après** | deux moitiés séparées par une diagonale blanche, même geste, résultat inversé ; « JOUR 1 » / « JOUR 30 » | ce qui change, progression |
| **Geste facile, preuve énorme** | le héros détendu à côté d'un objet étiqueté (« 1000 KG ») et d'un témoin choqué | force ou secret caché |
| **Pouvoir contre repère** | le héros dépasse une voiture, un avion ; deux chiffres et deux flèches | vitesse, hauteur, record |
| **Secret chuchoté** | gros plan de deux visages, une bulle courte | pensées, bébés, animaux |
| **Interdit** | un panneau rouge barré, le héros épuisé ou terrifié dessous | « Dans cette ville, il est INTERDIT de... » |
| **Contraste social** | le héros calme entouré de réactions extrêmes (cœurs, larmes, bouches ouvertes) | chef secret, seul garçon, harceleur |
| **Danger géant** | un objet immense fonce sur le héros minuscule au premier plan | rétrécir, poursuite |

## 2. Règles visuelles
- **Visages** : 1 ou 2, chacun 35 à 60 % de la hauteur. Yeux immenses, bouche grande ouverte ou sourire malin, joues roses, gouttes de sueur. Jamais un visage neutre.
- **Le héros blanc et simple contre des seconds rôles très détaillés** (cheveux brillants, cils, expressions de manga) : ce contraste attire l'œil.
- **Couleurs** vives et opposées : bleu électrique contre jaune, orange ou rose. Pas de beige, de gris ni de brun terne.
- **Décor luxueux** (marbre, or, villa, belle voiture), reconnaissable en 2 ou 3 formes, rempli, lumineux, sans gêner les visages.
- **Texte** : 0 à 4 mots, énormes, italiques, penchés, blanc et jaune, contour noir très épais. Il ajoute une information que le titre ne dit pas. Une flèche si besoin.
- **Coin en bas à droite** libre pour la durée.
- **Mains** rondes et souples, quatre doigts.

## 3. Préparer les propositions 4K
À chaque vidéo, donne **2 invites complètes, numérotées, chacune seule dans son bloc à copier**, avec 2 mises en scène différentes. L'utilisateur les colle lui-même dans son générateur. Règles :
- Invite finie : aucun crochet, aucun choix à faire, aucune explication dans le bloc. Au-dessus de chaque bloc : une ligne en français qui dit ce qu'on verra et le texte affiché.
- Envoie aussi `casting.jpg` et `assets/exemple-miniature.jpg` : à joindre à l'invite (la première image pour les personnages, la seconde pour le style). L'invite dit à quoi sert chaque image.
- Sous les blocs, ce rappel : « Colle l'invite dans ChatGPT Images ou Gemini (Nano Banana), avec les 2 images jointes. Choisis **16:9** et **4K** dans les réglages si ton outil les propose. »

**Dire la vérité sur la 4K.** Écrire « 4K » dans l'invite demande des détails fins, mais c'est le réglage de l'outil qui décide de la taille. Selon l'abonnement, l'image peut sortir plus petite. Si l'utilisateur renvoie l'image, vérifie sa taille avec `ffprobe`, puis mets-la au format YouTube :
```bash
ffmpeg -i image.png -vf "scale=3840:2160:force_original_aspect_ratio=increase:flags=lanczos,crop=3840:2160,unsharp=5:5:0.4" -q:v 2 miniature-4k.jpg
```
Agrandir garde les contours nets mais n'invente pas de détails : dis-le. YouTube recommande 3840 x 2160, 16:9, JPG ou PNG, jusqu'à 50 Mo depuis un ordinateur ; depuis un téléphone la limite peut être 2 Mo (alors `-q:v 5`).

Obtenir un accord explicite sur le concept et le texte avant de générer une image. Préciser tout coût connu avant accord. Pour une référence déjà fournie, réutiliser son identité visuelle dans la scène validée.

Prompt (en anglais, plus fiable ; seul le texte affiché est en français) :

```text
Create a viral YouTube thumbnail, full-bleed 16:9 landscape, ultra high resolution 4K UHD 3840x2160, razor-sharp clean line art, no blur, no noise, no compression artifacts.
REFERENCES: first attached image = the exact characters (keep heads, hair, clothes, shoes and colors); second attached image = drawing style and finish only, do not copy its scene nor its clothes.
STYLE: glossy anime-influenced comic illustration, very bold black ink contours, hard cel shading plus shiny highlights, bright rim light, NEON-SATURATED candy colors, zero beige, zero grey, zero muted tones, dense crisp detail, high contrast, exaggerated expressive faces.
HERO (original character): cartoon boy with a perfectly round, plain white ball head, ONE small black curl of hair on top, thick black eyebrows, no nose, no ears, bright ORANGE tailored blazer with shiny gold buttons over a black turtleneck, gold watch, navy tailored trousers, plump white four-finger cartoon hands, natural human body: sloping shoulders, bent elbows, fabric folds, premium white-and-gold sneakers.
LUXURY: every character wears immaculate high-end clothes (tailored suits, silk evening dresses, gold jewelry, polished shoes); every place is a rich, spotless, brand-new interior or villa with marble, gold trim and chandeliers. Nothing dirty, worn or poor. No real brand.
SCENE: [the exact instant; who is left, who is right, who looks at what; one giant clue].
FACES: [exact emotion of each face: eyes, mouth, eyebrows, sweat, blush].
BACKGROUND: [place in 3 bright shapes, two opposite colors].
TEXT: huge heavy italic comic lettering, very thick black outline, slightly tilted: "[0 à 4 MOTS]". Correct French spelling. No other text, no logo, no watermark.
Keep the bottom right corner free. Must read instantly at the size of a stamp: large faces, one idea.
```

Distribution africaine ou variée : change la description du héros et des proches (peau, cheveux, vêtements) pour qu'ils soient les mêmes que dans la vidéo.

Exemple d'invite finie (celle de `exemple-miniature.jpg`, scène seulement) :
```text
SCENE: split screen with a thick white diagonal line. LEFT, night, electric blue and purple luxury bedroom with a tufted gold-trimmed bed and a chandelier: the boy lies in bed, lazy smug half-closed eyes, holding a phone, a white speech bubble says "J'ARRIVE !". RIGHT, bright emerald and gold marble kitchen in a villa: his furious mother (brown bun with loose strands, ruby red silk evening dress, pearl necklace, gold earrings, huge glaring eyes, gritted teeth) holds the same boy, now tiny as a toy, in her open palm; he screams and sweats; a yellow arrow points at him.
TEXT: "JOUR 1" in white at the top left, "JOUR 3" in yellow at the top right, huge heavy italic comic lettering, very thick black outline.
```

## 4. Contrôler
Regarde l'image, puis imagine-la en 160 x 90 :
1. Comprend-on l'idée sans le titre ?
2. Le texte est-il exact, accents et apostrophes compris ?
3. Le héros a-t-il sa mèche et son blazer orange ? Tout fait-il riche et propre ? Pas de tête blanche nue avec un sweat bleu : c'est le héros de la chaîne TOI.
4. Mains, bras et pieds naturels, une seule fois chaque personnage (sauf avant / après), coin en bas à droite libre ?
5. Les couleurs claquent-elles à côté d'autres miniatures ?

Si un point échoue, corriger le prompt et vérifier que la validation couvre la nouvelle version. Ne promets jamais un taux de clic.

## Secours sans générateur
`histoire.py miniature mon-histoire 5.2 "TEXTE" MOT gauche` utilise le moteur 3D. Ajoute `def miniature(s,W,H)` à la classe avec un gros plan exprès. Rendu plus simple : préviens l'utilisateur.
