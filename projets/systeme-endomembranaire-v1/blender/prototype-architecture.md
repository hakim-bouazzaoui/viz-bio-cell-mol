# Architecture Blender — Prototype modules 02 et 03

## Statut

`DRAFT`. Cette architecture est prévue pour un fichier maître autonome : `asset-library.blend`.

## Collections

```text
COLL_SEM_PROTO
├── COLL_MODEL_MEMBRANES
│   ├── MODEL_MEMBRANE_DONOR
│   ├── MODEL_MEMBRANE_TARGET
│   └── MODEL_MEMBRANE_PLASMA
├── COLL_MODEL_VESICLE
│   └── MODEL_VESICLE_MASTER
├── COLL_MODEL_CARGO
│   ├── MODEL_CARGO_SOLUBLE
│   └── MODEL_RECEPTOR_TM
├── COLL_MODEL_TRAFFIC
│   ├── MODEL_COAT_GENERIC
│   ├── MODEL_ADAPTOR_GENERIC
│   ├── MODEL_RAB_GENERIC
│   ├── MODEL_EFFECTOR_GENERIC
│   └── MODEL_SNARE_PAIR_GENERIC
├── COLL_ILLUS_TOPOLOGY
│   ├── ILLUS_MARKER_CYTOSOL
│   ├── ILLUS_MARKER_LUMINAL
│   └── ILLUS_TRAFFIC_ARROWS
├── COLL_LABELS
├── COLL_CAMERAS
│   └── CAM_SEM_ORTHO_16x9
└── COLL_LIGHTS
    ├── LIGHT_KEY_SOFT
    └── LIGHT_FILL_SOFT
```

## Paramètres à exposer

| Asset | Paramètres |
| --- | --- |
| `GN_MEMBRANE_CUTAWAY` | largeur, hauteur, courbure, épaisseur, niveau de détail, afficher double contour |
| `GN_VESICLE_BUD_FUSE` | rayon, état, progression de bourgeonnement, progression de fusion, afficher manteau |
| `GN_PROTEIN_TM` | nombre de segments, orientation N/C, afficher triangle, afficher cercle, couleur pédagogique |
| `MODEL_CARGO_SOLUBLE` | nombre, rayon, position luminale, contour |
| `MODEL_TRAFFIC_COMPONENTS_GENERIC` | afficher manteau, adaptateur, Rab, effecteur, SNARE ; état de cycle |
| `ILLUS_TRAFFIC_ARROWS` | type de flèche, visibilité, couleur, progression d'animation |

## Matériaux

- `MAT_MEMBRANE_BLUE_GREY` : membrane mate bleu-gris, contraste de contour.
- `MAT_LUMEN_PALE_BLUE` : lumière de compartiment bleu pâle, motif de points discret si utilisé.
- `MAT_CYTOSOL_WARM_GREY` : cytosol beige-gris clair.
- `MAT_CARGO_CREAM` : cargo soluble crème avec contour sombre.
- `MAT_PROTEIN_DARK_BLUE` : protéine transmembranaire bleu foncé.
- `MAT_SIGNAL_RED` : rouge réservé aux signaux d'adressage ; non requis dans le module 02.
- `MAT_STATE_GREYED` : étapes achevées grisées dans le module 03.

## Caméra et rendu

- Caméra orthographique, fixe, 16:9.
- Profondeur de champ désactivée.
- EEVEE par défaut ; ombres douces limitées à la séparation des plans.
- Aucun bloom, glow, particule, matériau réfléchissant ou texture décorative.
- Texte placé dans `COLL_LABELS` et désactivable sans modifier la géométrie.

## États d'animation

Utiliser des états nommés, non une simulation : `DONOR`, `BUDDING`, `COATED_VESICLE`, `UNCOATED_VESICLE`, `TETHERED`, `FUSED`, `RECYCLED`. Chaque état doit pouvoir produire une image fixe lisible.

## Vérification avant construction

Avant toute interpolation, contrôler les images clés avec le triangle et le cercle : le triangle reste cytosolique ; le cercle et le cargo restent luminal puis extracellulaires après exocytose.
