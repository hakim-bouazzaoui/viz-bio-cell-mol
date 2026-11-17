# Bibliothèque initiale de prompts Astra / Codex

Ces prompts servent de modèles. Ils doivent être adaptés à la scène et au mécanisme.

## Principes

Un bon prompt contient :

1. objectif pédagogique ;
2. objets concernés ;
3. distinction DATA/MODEL/ILLUSTRATION ;
4. ce qui ne doit pas être modifié ;
5. opérations attendues ;
6. critères de validation ;
7. export attendu.

Le guide de référence pour le style est `VISUAL_COMMUNICATION_STYLE.md`.

---

## 0. Prompt permanent de style visuel

À appliquer par défaut aux tâches de conception et de revue :

```text
Une visualisation maniérée remplace l'explication par l'effet. Au lieu d'indiquer une phosphorylation par un changement d'état clair et un label, elle ajoute un halo, des particules et un mouvement de caméra spectaculaire. Au lieu de montrer qu'une protéine change de localisation, elle multiplie les transitions, les effets de profondeur et les mouvements décoratifs. Ces choix existent pour rendre l'image impressionnante, pas pour transmettre le mécanisme, et ils augmentent la charge cognitive.

Ils peuvent aussi être scientifiquement imprécis. Un halo peut suggérer une émission d'énergie ou une activation physique qui n'existe pas. Une trajectoire fluide peut être interprétée comme un mouvement biologique réel. Une déformation peut être prise pour un changement conformationnel. Un matériau photoréaliste peut donner une fausse impression de précision. Une caméra qui tourne autour d'un objet peut faire croire que le point de vue lui-même apporte une information.

La règle est simple : montrer ce qui doit être compris. Quand une forme, une couleur, un label, un plan fixe, une vue orthographique ou un mouvement de caméra simple suffit, utiliser cette solution. Ajouter un effet uniquement s'il encode une information, révèle une relation spatiale, clarifie une séquence temporelle ou facilite la compréhension. Si un élément peut être retiré sans perte d'information ni de lisibilité, il est probablement superflu.
```

Version courte pour les tâches répétées :

```text
Do not add visual complexity for its own sake. Use 3D, motion, lighting, depth of field, particles, glow, materials and camera moves only when they convey scientific or pedagogical information. Prefer the simplest representation that communicates the mechanism correctly. Do not make invented motion look simulated, do not make stylization look like measured data, and do not let photorealism imply scientific precision. If an effect can be removed without losing information or clarity, remove it.
```

---

## 0 bis. Prompt par défaut, tout agent : animation Manimble avec assets existants

```text
Tu travailles dans viz-bio-cell-mol en respectant AGENTS.md et docs/AGENT_WORKFLOW.md.
Pour une figure biologique, un cours ou des diapositives animées, commence avec Manimble / Manim Slides et conserve le code Python éditable.
Définis le mécanisme scientifique et un storyboard court. Recherche d'abord les icônes déjà disponibles : ressources validées du dépôt et CLI officielle biocartoon search.
Ne recrée pas un moteur de recherche ni une illustration déjà disponible. Vérifie l'icône, ses crédits et sa licence.
Après sélection de l'ID, si la CLI officielle est accessible, utilise la commande locale scifig assets biocartoon-acquire ID (ou vizbio) afin de récupérer les fichiers et enregistrer leurs SHA-256.
Le SVG n'est fiable visuellement qu'après vérification Manimble ; utiliser PNG si nécessaire.
Implémente les objets sous forme de classes Slide, animations self.play et étapes self.next_slide ; garde une ligne par objet modifiable.
Exporte en MP4 pour PowerPoint et éventuellement en GIF pour un court aperçu. Conserve toutes les sources.
Utilise Blender/Molecular Nodes/MCell seulement si un besoin 3D ou simulation l'exige ; évite l'appel à Blender MCP pour une tâche 2D.
Explique exactement ce qui a été effectivement exécuté et ce qui reste non testé. Un asset illustratif n'est jamais une preuve scientifique.
```

**Ce prompt est indépendant du fournisseur : applicable à ChatGPT, Claude Code, Hermes, Codex ou un autre LLM.**
## 1. Inspection d'une scène

```text
Inspecte la scène Blender actuelle sans la modifier.

Donne :
- collections ;
- objets principaux ;
- caméras ;
- Geometry Node Groups ;
- objets Molecular Nodes ;
- dépendances externes visibles ;
- éléments qui ne respectent pas les préfixes DATA_/MODEL_/ILLUS_.

Indique aussi :
- le message visuel principal apparent ;
- les éléments décoratifs qui n'apportent pas d'information ;
- les mouvements ou effets pouvant être interprétés comme des phénomènes biologiques.

Ne supprime et ne renomme rien.
```

## 2. Création d'une scène pédagogique simple

```text
Objectif : expliquer l'organisation générale d'une cellule eucaryote à des étudiants débutants.

Crée une scène en coupe comprenant :
- membrane plasmique ;
- noyau ;
- deux mitochondries ;
- réticulum endoplasmique ;
- Golgi.

Tous ces éléments sont des MODEL.
Crée une caméra 16:9.
Laisse des zones libres pour les annotations.
N'ajoute aucune structure moléculaire inventée.
Organise les objets dans des collections explicites.

Privilégie une vue claire et stable. N'ajoute ni particules, ni glow, ni profondeur de champ, ni mouvement décoratif sans justification pédagogique.
```

## 3. Structure protéique Molecular Nodes

```text
Objectif : montrer la structure d'une protéine à partir d'une donnée structurale.

Importe la structure indiquée dans le manifeste de scène avec Molecular Nodes.
Classe l'objet comme DATA.
Crée :
- une représentation cartoon globale ;
- une sélection distincte du domaine indiqué ;
- un objet ou matériau permettant de mettre en évidence le résidu indiqué.

Ne modifie pas les coordonnées atomiques.
Crée une caméra de vue générale et une caméra de gros plan.
N'affiche en atomistique que les régions pour lesquelles ce niveau de détail apporte une information.
```

## 4. Variant faux-sens

```text
Objectif : expliquer le passage d'un variant nucléotidique à une modification d'acide aminé.

Construis une séquence en quatre plans :
1. ADN et codon ;
2. nucléotide modifié ;
3. traduction en acide aminé ;
4. localisation du résidu dans la structure protéique disponible.

Les plans 1 à 3 sont MODEL/ILLUSTRATION.
La structure protéique est DATA.
Ne représente aucune déformation structurale du mutant sauf si une structure ou un modèle validé correspondant est fourni.
N'utilise pas de vibration, cassure, explosion, halo ou autre effet pour suggérer une conséquence non démontrée.
```

## 5. Frameshift

```text
Objectif : expliquer un décalage du cadre de lecture.

Créer un modèle pédagogique montrant :
- séquence codante initiale ;
- insertion ou délétion fournie ;
- nouveau découpage en codons ;
- apparition d'une nouvelle séquence traduite ;
- codon stop prématuré si celui-ci est défini dans le scénario.

Ne pas extrapoler la conséquence biologique au-delà des informations fournies.
Préférer le changement de séquence et de cadre à des effets de rupture ou d'explosion.
```

## 6. Voie de signalisation

```text
Objectif : expliquer la séquence d'activation fournie dans le storyboard.

Construis les entités comme MODEL sauf les structures explicitement importées par Molecular Nodes.
Utilise des flèches ILLUS distinctes pour :
- liaison ;
- phosphorylation ;
- activation ;
- translocation.

Ne crée aucune interaction supplémentaire.
Anime les événements dans l'ordre exact du storyboard.
Chaque type de flèche, couleur ou changement d'état doit avoir une signification explicite et stable.
N'utilise pas le glow comme substitut générique du mot « activé ».
```

## 7. Réaction-diffusion avec MCell

```text
Objectif : simuler la diffusion et la liaison d'un ligand à un récepteur membranaire.

Avant toute simulation, prépare un résumé des paramètres :
- géométrie ;
- espèces ;
- coefficients de diffusion ;
- réactions ;
- constantes ;
- conditions initiales ;
- durée ;
- pas/itérations ;
- graine.

Ne lance pas la simulation si un paramètre scientifique nécessaire manque.
Une fois validés, configure CellBlender/MCell et conserve les paramètres dans le manifeste.
Ne lisse pas ensuite les trajectoires de manière à faire apparaître la dynamique simulée plus régulière qu'elle ne l'est.
```

## 8. Transition multi-échelle

```text
Créer une transition pédagogique :
cellule → noyau → chromosome → chromatine → nucléosome → ADN.

Cette transition est ILLUSTRATION/MODEL.
Ne prétends pas conserver les échelles physiques entre les plans.
Utilise la caméra et des transitions simples pour rendre le changement de niveau explicite.
Évite les mouvements complexes qui détournent l'attention du changement d'échelle.
```

## 9. Variante PowerPoint

```text
À partir de la scène validée :
- ne modifie aucun objet DATA ;
- conserve la caméra scientifique principale ;
- crée une variante statique plus lisible sur une diapositive 16:9 ;
- fond transparent ;
- espace de texte sur le tiers droit ;
- pas de texte intégré si celui-ci doit être ajouté dans PowerPoint.

Supprime les effets qui ne survivent pas bien à une image statique : profondeur de champ excessive, bloom, détails trop fins, contrastes locaux inutiles.
Exporter un PNG transparent haute résolution.
```

## 10. Audit scientifique avant rendu

```text
N'effectue aucun changement.

Inspecte la scène et liste :
- DATA sans source identifiable ;
- MODEL pouvant être confondus avec des données ;
- ILLUSTRATION pouvant être confondues avec une simulation ;
- incohérences d'échelle ;
- labels biologiques ambigus ;
- interactions non justifiées ;
- objets de structure prédite non identifiés comme tels ;
- noms d'objets non conformes.

Classe chaque point : BLOQUANT / À CORRIGER / COSMÉTIQUE.
```

## 11. Audit de surcharge visuelle

```text
N'effectue aucun changement.

Analyse chaque plan selon le principe : « montrer ce qui doit être compris ».

Pour chaque élément suivant, indique sa fonction pédagogique ou scientifique :
- objet visible ;
- couleur ;
- matériau ;
- lumière ;
- profondeur de champ ;
- mouvement de caméra ;
- mouvement d'objet ;
- halo/glow/bloom ;
- particules ;
- annotation.

Signale :
- les éléments sans fonction identifiable ;
- les effets pouvant induire une interprétation biologique non voulue ;
- les plans où la 3D n'apporte rien par rapport à une vue 2D/orthographique ;
- les plans avec plusieurs messages concurrents ;
- les détails moléculaires inutiles au niveau pédagogique visé.

Pour chaque point, propose la simplification minimale. Ne modifie rien avant validation.
```
