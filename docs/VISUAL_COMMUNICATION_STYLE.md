# Guide de communication visuelle

## Principe directeur

Une visualisation pédagogique doit expliquer avant de chercher à impressionner.

La 3D, l'animation, la lumière, la profondeur de champ, les particules, les halos, les matériaux complexes et les mouvements de caméra ne sont pas des objectifs. Ce sont des outils. Chaque choix visuel doit avoir une fonction scientifique ou pédagogique identifiable.

## Prompt permanent de style

```text
Une visualisation maniérée remplace l'explication par l'effet. Au lieu d'indiquer une phosphorylation par un changement d'état clair et un label, elle ajoute un halo, des particules et un mouvement de caméra spectaculaire. Au lieu de montrer qu'une protéine change de localisation, elle multiplie les transitions, les effets de profondeur et les mouvements décoratifs. Ces choix existent pour rendre l'image impressionnante, pas pour transmettre le mécanisme, et ils augmentent la charge cognitive.

Ils peuvent aussi être scientifiquement imprécis. Un halo peut suggérer une émission d'énergie ou une activation physique qui n'existe pas. Une trajectoire fluide peut être interprétée comme un mouvement biologique réel. Une déformation peut être prise pour un changement conformationnel. Un matériau photoréaliste peut donner une fausse impression de précision. Une caméra qui tourne autour d'un objet peut faire croire que le point de vue lui-même apporte une information.

La règle est simple : montrer ce qui doit être compris. Quand une forme, une couleur, un label, un plan fixe, une vue orthographique ou un mouvement de caméra simple suffit, utiliser cette solution. Ajouter un effet uniquement s'il encode une information, révèle une relation spatiale, clarifie une séquence temporelle ou facilite la compréhension. Si un élément peut être retiré sans perte d'information ni de lisibilité, il est probablement superflu.
```

Ce prompt doit guider Astra/Codex lors de la conception, de la modification et de la revue des scènes.

## 1. Choisir le moyen le plus simple qui transmet correctement l'information

Ordre de préférence par défaut :

1. texte ou label court si cela suffit ;
2. schéma 2D ou vue orthographique ;
3. objet 3D statique ;
4. animation simple ;
5. simulation ou animation complexe uniquement lorsque le phénomène l'exige.

La 3D est utile lorsqu'elle montre réellement :

- une relation spatiale ;
- une topologie ;
- une interface ;
- une organisation volumique ;
- une transition d'échelle ;
- une conformation ou une structure difficile à comprendre en 2D.

Ne pas utiliser la 3D uniquement parce que Blender le permet.

## 2. Une idée principale par plan

Chaque plan doit avoir une question implicite claire :

> Qu'est-ce que l'étudiant doit regarder et comprendre ici ?

Si plusieurs éléments se disputent l'attention, simplifier la scène, masquer ce qui n'est pas utile ou séparer le contenu en plusieurs plans.

## 3. Mouvement de caméra

Un mouvement de caméra doit servir au moins une fonction :

- montrer une relation spatiale ;
- changer d'échelle ;
- révéler une structure cachée ;
- suivre une séquence causale ;
- orienter l'attention.

Par défaut, éviter :

- orbites continues autour d'un objet ;
- mouvements cinématographiques gratuits ;
- zooms répétés ;
- rotations destinées uniquement à rendre la scène dynamique.

Un plan fixe est préférable lorsqu'il explique mieux.

## 4. Mouvement des objets

Ne pas ajouter de mouvement biologique arbitraire pour éviter qu'une scène paraisse statique.

Exemples à éviter sans justification :

- protéines qui oscillent ou flottent au hasard ;
- ADN qui ondule de manière décorative ;
- organites en mouvement continu ;
- molécules suivant des trajectoires lisses inventées ;
- récepteurs qui vibrent pour signifier une activation.

Si un mouvement est illustratif, il doit rester identifiable comme `ILLUSTRATION`. S'il est présenté comme dynamique biologique, il doit dériver de données ou d'une simulation adaptée.

## 5. Halos, particules, glow et bloom

Ces effets ne sont pas interdits, mais leur signification doit être définie.

Un halo autour d'une protéine ne doit pas être utilisé par défaut pour dire « active ». Une phosphorylation est mieux représentée par exemple par :

- un marqueur de groupe phosphate ;
- un changement d'état clairement légendé ;
- une annotation ;
- un changement de couleur défini dans la légende.

Éviter les particules, lens flares, bloom ou émissions lumineuses sans fonction explicite.

## 6. Matériaux et photoréalisme

Le réalisme visuel n'est pas synonyme d'exactitude scientifique.

Privilégier des matériaux qui :

- séparent clairement les objets ;
- conservent les contours ;
- rendent les surfaces lisibles ;
- fonctionnent dans les exports pédagogiques.

Éviter par défaut :

- verre excessif ;
- surfaces très réfléchissantes ;
- textures organiques inventées ;
- intérieur cellulaire présenté comme un liquide visqueux générique ;
- matériaux complexes qui masquent la géométrie importante.

## 7. Éclairage

L'éclairage sert la lecture de la forme.

Il ne doit pas :

- créer artificiellement une hiérarchie biologique ;
- masquer des éléments importants ;
- suggérer une émission lumineuse inexistante ;
- transformer une scène scientifique en scène cinématographique si cela réduit la lisibilité.

## 8. Profondeur de champ

La profondeur de champ peut orienter l'attention, mais elle supprime aussi de l'information.

L'utiliser avec parcimonie. Pour les figures statiques, les vues moléculaires annotées et les supports PowerPoint, une profondeur de champ faible ou absente est souvent préférable.

## 9. Couleur

Une couleur doit avoir un rôle stable dans une scène ou une série de scènes.

Elle peut encoder :

- une entité ;
- un domaine ;
- un état ;
- une catégorie ;
- un avant/après ;
- une sélection.

Elle ne doit pas produire une conclusion non explicitée. Par exemple, rouge ne signifie pas automatiquement pathogène, activé ou dangereux.

Ne pas multiplier les couleurs simplement pour rendre la scène plus attractive.

## 10. Texte et labels

Préférer un label explicite à une métaphore visuelle ambiguë.

Les annotations doivent :

- nommer directement l'entité ou l'événement ;
- utiliser le vocabulaire du cours ;
- rester lisibles sur le format de diffusion final ;
- éviter les formulations décoratives ou vagues.

## 11. Structures moléculaires

Une structure réelle peut être visuellement complexe sans que toute cette complexité soit pédagogique.

Privilégier :

- cartoon/ribbon pour l'architecture globale ;
- surface pour une interface lorsque nécessaire ;
- ball-and-stick ou atomistique pour une région locale ;
- sélection explicite des chaînes, domaines ou résidus pertinents.

Ne pas afficher tous les atomes uniquement pour montrer que la donnée est détaillée.

## 12. Variants et effets moléculaires

Pour un variant, montrer uniquement les conséquences établies ou explicitement modélisées.

Éviter les conventions visuelles qui suggèrent sans preuve :

- explosion de la structure ;
- cassure arbitraire ;
- changement massif de forme ;
- perte de stabilité représentée par des vibrations ;
- activation représentée par une émission lumineuse.

Quand l'effet structural n'est pas démontré, montrer le résidu, son environnement et la conséquence fonctionnelle documentée sans inventer de déformation.

## 13. Transitions entre échelles

Les transitions cellule → noyau → chromosome → ADN → protéine sont pédagogiques.

Elles ne doivent pas donner l'impression que les échelles ou distances relatives sont conservées lorsque ce n'est pas le cas.

Utiliser :

- coupes ;
- changements de cadrage ;
- fondus simples ;
- labels d'échelle ;
- changements explicites de niveau de représentation.

## 14. Test de suppression

Avant de valider un plan, tester mentalement chaque élément :

> Si je retire cet effet, cette lumière, ce mouvement, cette particule, cette texture ou cet objet, est-ce que l'étudiant perd une information utile ?

- **Oui** : l'élément peut être justifié.
- **Non** : le retirer par défaut.

Ce test ne vise pas à produire des scènes austères. Une esthétique cohérente peut améliorer la lecture et la mémorisation. Elle doit cependant rester subordonnée au contenu.

## 15. Questions à poser avant de construire une scène

1. Quel est le message scientifique exact ?
2. Quel est le niveau du public ?
3. Quelle partie doit être DATA, MODEL ou ILLUSTRATION ?
4. La 3D apporte-t-elle une information impossible ou difficile à transmettre en 2D ?
5. Qu'est-ce que l'étudiant doit regarder en premier ?
6. Quel mouvement est réellement nécessaire ?
7. Quels effets pourraient créer une interprétation scientifique non voulue ?
8. Quels éléments peuvent être retirés sans perte d'information ?
9. Le rendu reste-t-il lisible dans PowerPoint et sur un écran standard ?
10. La scène est-elle plus claire après simplification ?

## 16. Règle courte pour l'agent

```text
Do not add visual complexity for its own sake. Use 3D, motion, lighting, depth of field, particles, glow, materials and camera moves only when they convey scientific or pedagogical information. Prefer the simplest representation that communicates the mechanism correctly. Do not make invented motion look simulated, do not make stylization look like measured data, and do not let photorealism imply scientific precision. If an effect can be removed without losing information or clarity, remove it.
```
