# Architecture et workflow

## 1. Architecture générale

```text
Utilisateur / enseignant
        │
        │ objectifs pédagogiques + mécanisme à expliquer
        ▼
GPT-6 Astra dans Codex
        │
        │ planification / scripts / commandes MCP
        ▼
Blender MCP Server
        │
        ▼
Blender 5.1+
 ├── bpy
 ├── Geometry Nodes
 ├── Molecular Nodes
 ├── CellBlender
 ├── animation
 ├── matériaux
 ├── caméra
 └── rendu
        │
        ▼
Validation scientifique + pédagogique
        │
        ▼
PNG / MP4 / WebM / PowerPoint
```

Le MCP ne remplace pas Blender. Il fournit à l'agent une interface permettant d'agir sur Blender.

## 2. Rôle de chaque couche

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

## 3. Workflow standard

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

### Étape C — classifier les représentations

Pour chaque plan :

| Élément | Classe | Source/justification |
|---|---|---|
| structure protéique | DATA | PDB ou source définie |
| chromosome | MODEL | modèle pédagogique |
| flèche de transition | ILLUSTRATION | narration |
| trajectoire de diffusion | DATA si MCell | simulation documentée |

### Étape D — choisir les assets existants

Avant de créer un composant :

1. chercher dans `assets/` ;
2. réutiliser si possible ;
3. étendre un Node Group générique ;
4. créer un nouvel asset seulement si nécessaire.

### Étape E — construction

Ordre recommandé :

1. géométrie principale ;
2. Molecular Nodes si nécessaire ;
3. Geometry Nodes ;
4. matériaux ;
5. annotations ;
6. caméra ;
7. animation ;
8. simulation MCell si nécessaire et scientifiquement définie ;
9. compositing.

### Étape F — intervention Astra/MCP

Les demandes à Astra doivent être explicites.

Mauvais :

> Fais une belle mutation.

Bon :

> Dans la collection `SCENE_VARIANT`, conserve les objets existants. Ajoute un marqueur `ILLUS_` sur le nucléotide 1799, anime son apparition sur 12 frames, puis crée un plan caméra montrant la transition vers la représentation protéique. Ne modifie pas la structure `DATA_BRAF_*`.

### Étape G — validation

Deux validations séparées :

1. **scientifique** ;
2. **visuelle/pédagogique**.

Voir `REVIEW_CHECKLIST.md`.

## 4. Workflows par domaine

### Biologie cellulaire

```text
géométrie cellulaire
    ↓
composants réutilisables
    ↓
protéines structurales si nécessaire
    ↓
animation narrative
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
animation caméra / comparaison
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

## 5. Combiner Molecular Nodes et CellBlender

Ils peuvent coexister dans la même production, mais ne constituent pas automatiquement un simulateur multiscalaire couplé.

Exemple :

- structure EGFR : Molecular Nodes ;
- membrane : Geometry Nodes / modèle Blender ;
- ligands : MCell ;
- liaison et diffusion : MCell ;
- zoom atomique sur le site de liaison : Molecular Nodes ;
- flèches et transition : illustration Blender.

Il faut préciser quelle partie est simulée et quelle partie est illustrative.

## 6. Reproductibilité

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
exports:
reviewed_by:
```

Un modèle est fourni dans `data/reference/manifests/scene_manifest_template.yaml`.
