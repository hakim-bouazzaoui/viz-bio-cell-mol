# Architecture et workflow

## 1. Architecture générale — Manimble en premier

```text
Utilisateur → objectif pédagogique + sources vérifiées + storyboard
                          ↓
Tout agent/LLM capable d'éditer du Python (ChatGPT, Claude, Hermes, Codex, etc.)
                          ↓
Inventaire des éléments existants → BioCartoon officiel + bibliothèque validée
                          ↓
Manimble / Manim / Manim Slides (deck Python, builds, animations 2D)
          │                       │
          │         3D réelle ou simulation indispensable ?
          │                       ↓
          │         mol-blender (structure réelle) / Blender / MCell
          │                       ↓
          └──────────────── PNG / MP4 ────────────────┘
                          ↓
Revue scientifique, provenance/licences, QC visuel
                          ↓
Sources Python + assets → MP4 principal / GIF optionnel / SVG/PNG / PDF/PPTX
```

**Manimble est le moteur par défaut des nouveaux cours, schémas et animations explicatives** ; l'agent n'a pas besoin du Blender MCP pour les produire. Blender et son MCP restent des outils spécialisés. L'agent contrôle le code source ; Manimble gère l'édition visuelle et les rendus lorsqu'il est disponible.

**Recherche et acquisition d'icônes :** le sélecteur Manimble utilise directement `biocartoon search` et `biocartoon fetch`. Il vérifie visuellement la conversion SVG et conserve PNG si nécessaire. Pour récupérer un ID déjà sélectionné de manière traçable hors du panneau, utiliser le `scifig assets biocartoon-acquire <ID>` **local au dépôt** (alias `vizbio`) ; ne jamais réimplémenter les mécanismes de recherche BioCartoon.

## 2. Rôle de chaque couche

### Manimble / Manim / Manim Slides — composant central

- deck d'animation comme **code Python standard** (`common.py`, `slides.py`, `order.txt`, `manim.cfg`) ;
- création et réordonnancement de diapositives, objets, textes, mathématiques et plots ;
- animations `self.play`, builds `self.next_slide`, contrôle graphique par canvas et édition par un agent ;
- export MP4 H.264 destiné aux slides ; GIF éventuel dérivé du MP4 ; export PPTX/PDF sans animations natives ;
- copie de travail dans l'application Mac : `MANIMBLE_DECK` puis **Save to Original**, sans édition simultanée de l'original.

### BioCartoon officiel — bibliothèque de ressources

- rechercher via `biocartoon search` ou le sélecteur intégré à Manimble, sans dupliquer son index ;
- examiner la source, la représentation, la licence, l'auteur et le crédit avant de retenir un asset ;
- acquérir via le panneau Manimble (validation visuelle SVG/PNG) ou `scifig assets biocartoon-acquire ID` (format et provenance, vérification visuelle restant à faire) ;
- ne pas attribuer à une icône illustrative la valeur probante d'une donnée scientifique.

### Agents LLM indépendants des fournisseurs

- ChatGPT, Claude, Claude Code, Hermes, Codex, Gemini, autres outils : **mêmes sources et règles dans Git** ;
- pas d'hypothèse d'accès local, de MCP installé, de secrets ou de mémoire de conversation ;
- création, modification et contrôle statique du code ; rendu seulement si les outils sont réellement disponibles ;
- consignes opérationnelles : [`AGENT_WORKFLOW.md`](AGENT_WORKFLOW.md), [`MANIMBLE_PRODUCTION_PLAYBOOK.md`](MANIMBLE_PRODUCTION_PLAYBOOK.md), [`../AGENTS.md`](../AGENTS.md).
### Blender

Responsable de :

- scène 3D ;
- objets ;
- transformations ;
- matériaux ;
- éclairage ;
- caméra ;
- animation ;
- compositing ;
- rendu ;
- organisation des assets.

### GPT-6 Astra / Codex

Responsable de l'orchestration :

- traduire un storyboard en tâches Blender ;
- inspecter une scène ;
- créer et modifier les objets ;
- générer ou exécuter des scripts `bpy` ;
- construire des Node Groups ;
- appliquer des conventions du dépôt ;
- générer des variantes ;
- automatiser les exports ;
- documenter les actions reproductibles.

Astra ne constitue pas l'autorité scientifique finale.

### Blender MCP Server

Interface entre l'agent et Blender.

Utilisations prévues :

- inspection structurée ;
- exécution d'opérations Blender ;
- accès à `bpy` ;
- modification de scènes ;
- automatisation de workflows.

### mol-blender — voie privilégiée de rendu structural (optionnelle)

**À privilégier pour une protéine, ADN, ARN, ligand ou complexe avec un PDB/mmCIF approprié** : importer les coordonnées réelles, cadrer les chaînes/résidus pertinents, sélectionner un style/preset, générer PNG et, si demandé, MP4 et `.blend`. Le projet **appelle la CLI amont** (directement ou via `vizbio molecules render`) ; il n'embarque ni son renderer, ni un nouveau moteur PyMOL/Molecular Nodes. Conserver `NAME.render/manifest.json` et ses hashes/paramètres.

Le runtime amont Blender 5.0.1/Molecular Nodes 4.5.10 reste isolé de Blender 5.1+ du projet. N'utiliser que des sessions PSE de confiance. Un rendu de structure réelle ne suffit pas à prouver sa qualité scientifique : vérifier identifiant, isoforme, chaînes, domaines, ligands, incertitudes et géométrie. Les animations de présentation ne sont pas des trajectoires simulées. Voir [MOLECULAR_RENDERING.md](MOLECULAR_RENDERING.md).

**Voie simple conservée :** sans coordonnées pertinentes ou pour expliquer un concept schématique (ADN en hélice générique, protéine transmembranaire symbolique, codon), utiliser d'abord Manimble, les assets existants ou Geometry Nodes/Blender (`MODEL`). Ne pas produire de fausse géométrie atomistique ni basculer silencieusement d'une voie à l'autre en cas d'échec.

### Molecular Nodes

À utiliser pour les objets issus de biologie structurale :

- protéines ;
- acides nucléiques ;
- complexes ;
- ligands ;
- structures PDB/mmCIF ;
- trajectoires MD ;
- cartes de densité ;
- représentations atomiques, cartoon, surfaces, etc.

Molecular Nodes utilisé **directement** reste préférable pour composer des scènes 3D libres, éditer des assemblages, manipuler de grandes structures ou exploiter des trajectoires non prises en charge par les presets mol-blender. Un ancien script Blender validé ne doit pas être remplacé si l'objet est pédagogique et qu'une structure réelle n'est pas requise.

### VMD → Blender

Voie optionnelle pour une structure ou une trajectoire qui doit être préparée dans VMD avant son usage dans Blender.

```text
Source PDB/mmCIF ou trajectoire documentée
        ↓
VMD : chargement, sélection et représentation
        ↓
Export de géométrie et manifeste de transformation
        ↓
Blender : matériaux, annotations, cadrage et animation pédagogique
```

Utiliser cette voie lorsque VMD apporte une sélection ou une préparation utile. Préférer Molecular Nodes lorsqu'il importe directement la donnée avec une meilleure continuité de métadonnées dans Blender.

Exigences :

- le manifeste DOIT contenir l'identifiant de la source, la version de VMD, les sélections et la méthode d'export ;
- la géométrie exportée reste `DATA` seulement si la transformation ne change pas son sens scientifique ;
- les matériaux, les labels, les flèches et les mouvements ajoutés dans Blender doivent être classés séparément ;
- une trajectoire exportée ne doit pas être accélérée, lissée ou présentée comme une simulation nouvelle sans le signaler ;
- un export de maillage ne remplace pas la source PDB/mmCIF ou la trajectoire dans le manifeste.

### Geometry Nodes

À utiliser pour des composants procéduraux :

- membrane ;
- bicouche simplifiée ;
- ADN pédagogique ;
- nucléosomes ;
- chromatine ;
- chromosomes ;
- microtubules ;
- réseaux ;
- répétition de motifs ;
- particules non simulées ;
- marqueurs pédagogiques.

### MCell / CellBlender

À utiliser lorsque le comportement spatial doit résulter d'une simulation de réaction-diffusion.

Exemples :

- diffusion d'un ligand ;
- liaison ligand-récepteur ;
- réactions membranaires ;
- diffusion cytoplasmique ;
- changement d'état moléculaire ;
- compétition entre réactions.

Pour les autres méthodes de calcul, suivre le [choix des méthodes](METHODES_DE_MODELISATION_POUR_ANIMATIONS.md), puis le [pipeline Blender et SVG](PIPELINE_MODELES_BLENDER_SVG.md). Ce pipeline conserve les données natives, les unités et le temps avant de produire les composants et les exports.

## 3. Choisir la représentation avant de construire

**Manimble est l'outil de production par défaut pour une présentation animée**, mais l'animation n'est pas obligatoire. Blender est réservé aux besoins 3D/simulation non couverts en 2D.

Pour chaque information à transmettre, choisir la représentation minimale suffisante :

```text
label / texte court
        ↓
schéma 2D ou vue orthographique
        ↓
objet 3D statique
        ↓
animation simple
        ↓
simulation ou animation complexe
```

Monter d'un niveau uniquement si le niveau précédent ne transmet pas correctement l'information.

La 3D est particulièrement utile pour :

- interfaces moléculaires ;
- organisation volumique ;
- topologie membranaire ;
- relations spatiales ;
- structure protéique ;
- changements d'échelle ;
- géométries nécessaires à MCell.

Une vue 2D ou orthographique est souvent préférable pour :

- séquences ADN/ARN ;
- codons ;
- exons/introns ;
- schémas causaux simples ;
- certaines voies de signalisation ;
- comparaisons avant/après.

Voir `VISUAL_COMMUNICATION_STYLE.md`.

## 4. Workflow standard

### Étape A — définir l'objectif pédagogique

Exemple :

> À la fin de la séquence, l'étudiant doit comprendre comment une substitution nucléotidique peut modifier un résidu protéique et, dans certains cas, perturber une fonction moléculaire.

Définir :

- public ;
- prérequis ;
- message central ;
- mécanismes indispensables ;
- détails qui peuvent être omis.

### Étape B — storyboard scientifique

Écrire les plans avant de construire la scène.

Exemple :

```text
1. chromosome
2. locus
3. exon
4. codon
5. substitution
6. ARNm
7. protéine
8. résidu
9. domaine fonctionnel
10. conséquence
```

Chaque plan doit avoir une idée principale et une question pédagogique implicite.

### Étape C — choisir le médium et le niveau de détail

Pour chaque plan, décider :

- 2D ou 3D ;
- statique ou animé ;
- caméra fixe ou mobile ;
- niveau moléculaire global ou local ;
- simulation réelle ou illustration.

La complexité doit être justifiée par le contenu.

### Étape D — classifier les représentations

Pour chaque plan :

| Élément | Classe | Source/justification |
|---|---|---|
| structure protéique | DATA | PDB ou source définie |
| chromosome | MODEL | modèle pédagogique |
| flèche de transition | ILLUSTRATION | narration |
| trajectoire de diffusion | DATA si MCell | simulation documentée |

### Étape E — choisir les assets existants

Avant de créer un composant :

1. chercher dans `assets/` **et via le moteur officiel BioCartoon** (`biocartoon search` ou panneau Manimble) ;
2. examiner la représentation, la licence et les crédits ; acquérir l'ID sélectionné avec la CLI locale traçable si nécessaire ;
3. réutiliser si possible un SVG/PNG/une scène validée, sans reconstruire l'image ;
4. pour un vrai besoin 3D, étendre un Node Group validé ; sinon créer un nouvel asset seulement si aucune ressource ne convient.

Consulter `assets/COMPOSANTS.md`. Un composant `VALIDATED` est la référence graphique commune. Un composant `DRAFT` peut servir à un prototype, mais il exige encore une revue avant sa réutilisation générale.

### Étape F — construction

**Pour une présentation/animation 2D :** commencer par créer un deck Manimble en Python ; importer les icônes existantes, déclarer les objets explicitement et les animer dans `self.play()` avec des étapes `self.next_slide()`. Passer au parcours Blender ci-dessous **uniquement si la 3D ou une simulation est justifiée**.

Ordre recommandé pour une scène 3D Blender :

1. géométrie principale ;
2. Molecular Nodes si nécessaire ;
3. Geometry Nodes ;
4. matériaux ;
5. annotations ;
6. caméra ;
7. animation ;
8. simulation MCell si nécessaire et scientifiquement définie ;
9. compositing.

Les effets décoratifs ne sont pas une étape obligatoire.

### Étape F1 — composants statiques avant animation

Pour un nouveau cours :

1. rechercher d'abord les icônes et illustrations existantes (BioCartoon et assets locaux) ;
2. pour les éléments sans ressource fiable, découper le contenu en composants visuels statiques ;
3. construire un composant à la fois ;
4. valider la morphologie, la lisibilité et le style ;
5. enregistrer le `.blend` pour les composants Blender ou le SVG/PNG et ses métadonnées pour les assets 2D ;
6. construire ensuite les plans animés **en Python avec Manimble** en réutilisant ces composants.

L'animation peut créer un composant spécifique si aucun asset validé ne couvre le besoin. Ce composant repasse alors par le même cycle de validation avant une réutilisation générale.

### Étape G — intervention de l'agent (tout LLM)

Les demandes aux agents doivent être explicites. Préférer des modifications du deck Python et de l'animation Manimble pour les slides ; utiliser Blender MCP seulement si le plan 3D le nécessite.

Mauvais :

> Fais une belle mutation.

Bon :

> Dans la collection `SCENE_VARIANT`, conserve les objets existants. Ajoute un marqueur `ILLUS_` sur le nucléotide 1799, anime son apparition sur 12 frames, puis crée un plan caméra montrant la transition vers la représentation protéique. Ne modifie pas la structure `DATA_BRAF_*`. N'ajoute aucun effet supplémentaire si celui-ci n'améliore pas la compréhension.

### Étape H — audit scientifique et visuel

Avant le rendu final :

1. audit scientifique ;
2. audit DATA / MODEL / ILLUSTRATION ;
3. audit de surcharge visuelle ;
4. validation pédagogique ;
5. validation du rendu final.

Voir `REVIEW_CHECKLIST.md` et `PROMPT_LIBRARY.md`.

## 5. Workflows par domaine

### Biologie cellulaire

```text
géométrie cellulaire
    ↓
composants réutilisables
    ↓
protéines structurales si nécessaire
    ↓
animation narrative si nécessaire
    ↓
MCell uniquement si simulation spatiale requise
```

### Génétique / génomique

```text
chromosome
    ↓
chromatine
    ↓
ADN
    ↓
variant
    ↓
ARN
    ↓
protéine
    ↓
fonction / phénotype cellulaire
```

L'échelle peut changer fortement entre les plans. Ces transitions sont pédagogiques et doivent être assumées comme telles.

Les séquences et changements de codons gagnent souvent à rester en 2D ou en vue orthographique plutôt qu'à être transformés en objets 3D complexes.

### Protéomique / biologie structurale

```text
annotation UniProt
    +
structure PDB / modèle approprié
    ↓
Molecular Nodes
    ↓
sélection domaine/résidu/interface
    ↓
annotation
    ↓
vue ou animation caméra seulement si nécessaire
```

### Oncologie moléculaire

```text
variant
    ↓
conséquence moléculaire
    ↓
voie de signalisation
    ↓
phénotype cellulaire
```

Ne pas sauter directement de « mutation » à « activation » sans documenter l'étape mécanistique lorsque celle-ci est essentielle.

## 6. Combiner Molecular Nodes et CellBlender

Ils peuvent coexister dans la même production, mais ne constituent pas automatiquement un simulateur multiscalaire couplé.

Exemple :

- structure EGFR : Molecular Nodes ;
- membrane : Geometry Nodes / modèle Blender ;
- ligands : MCell ;
- liaison et diffusion : MCell ;
- zoom atomique sur le site de liaison : Molecular Nodes ;
- flèches et transition : illustration Blender.

Il faut préciser quelle partie est simulée et quelle partie est illustrative.

## 7. Reproductibilité

Pour chaque production importante, conserver un petit manifeste :

```yaml
title:
date:
learning_objective:
audience:
blender_version:
molecular_nodes_version:
mcell_version:
scientific_sources:
assets_used:
simulation_parameters:
simplifications:
visual_choices:
exports:
reviewed_by:
```

`visual_choices` peut documenter les décisions importantes : choix 2D/3D, représentation moléculaire, animation, effets nécessaires et changements d'échelle.

Un modèle est fourni dans `data/reference/manifests/scene_manifest_template.yaml`.
