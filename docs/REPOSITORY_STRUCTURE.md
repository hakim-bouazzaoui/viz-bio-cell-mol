# Arborescence du dépôt

```text
.
├── README.md
├── AGENTS.md
├── .gitignore
├── docs/
│   ├── INSTALLATION_BASELINE.md
│   ├── HARDWARE_PROFILE_M2_8GB.md
│   ├── ARCHITECTURE_AND_WORKFLOW.md
│   ├── SCIENTIFIC_VISUALIZATION_RULES.md
│   ├── ASSET_LIBRARY_SPEC.md
│   ├── PROMPT_LIBRARY.md
│   ├── REVIEW_CHECKLIST.md
│   ├── RESOURCES.md
│   ├── ROADMAP.md
│   ├── DECISIONS.md
│   └── REPOSITORY_STRUCTURE.md
├── assets/
│   ├── blender/
│   │   ├── templates/
│   │   └── scenes/
│   ├── geometry_nodes/
│   ├── materials/
│   ├── cell_components/
│   └── molecular_components/
├── data/
│   └── reference/
│       ├── manifests/
│       ├── pdb/
│       ├── alphafold/
│       ├── sequences/
│       └── trajectories/
├── examples/
│   ├── _template/
│   │   ├── README.md
│   │   ├── storyboard.md
│   │   ├── scientific_notes.md
│   │   └── scene_manifest.yaml
│   ├── cell_biology/
│   ├── genomics_genetics/
│   ├── proteomics_structural_biology/
│   └── molecular_oncology/
├── scripts/
│   ├── blender/
│   ├── molecular_nodes/
│   └── mcell/
├── tests/
│   ├── scientific_qc/
│   └── render_qc/
└── renders/
```

## Principes

### `docs/`

Décisions, méthodes et références du projet.

### `assets/`

Composants réellement réutilisables et validés.

### `data/reference/`

Données externes nécessaires à la reproduction. Les gros fichiers ne sont pas commités par défaut. Les manifestes restent dans Git.

### `examples/`

Démonstrateurs complets, chacun avec storyboard, manifeste et instructions de reproduction.

### `scripts/`

Automatisations stables. Tout script important produit par Astra/Codex doit finir ici plutôt que seulement dans une conversation.

### `tests/`

Contrôles de cohérence des assets, métadonnées, scènes et rendus.

### `renders/`

Sorties générées. Ignorées par Git par défaut.
