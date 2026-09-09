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
│   ├── VISUAL_COMMUNICATION_STYLE.md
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

Décisions, méthodes et références du projet. `VISUAL_COMMUNICATION_STYLE.md` définit les règles de sobriété visuelle et d'usage fonctionnel de la 3D, de l'animation et des effets.

### `assets/`

Composants réellement réutilisables et validés. Un asset n'est pas considéré comme validé uniquement parce qu'il est visuellement abouti : son rôle pédagogique et sa signification scientifique doivent être définis.

### `data/reference/`

Données externes nécessaires à la reproduction. Les gros fichiers ne sont pas commités par défaut. Les manifestes restent dans Git.

### `examples/`

Démonstrateurs complets, chacun avec storyboard, manifeste et instructions de reproduction.

### `scripts/`

Automatisations stables. Tout script important produit par Astra/Codex doit finir ici plutôt que seulement dans une conversation.

### `tests/`

Contrôles de cohérence des assets, métadonnées, scènes et rendus. Les tests futurs pourront inclure des contrôles simples de conventions de nommage, provenance et paramètres de niveau de détail.

### `renders/`

Sorties générées. Ignorées par Git par défaut.
