# Index des composants

Ce fichier est l'index humain de la bibliothèque. Le registre machine est [`PUBLICATION.yaml`](../projets/systeme-endomembranaire-v1/catalog/PUBLICATION.yaml).

## Organisation

| Dossier | Contenu | Usage |
|---|---|---|
| [`cell_components/`](cell_components/) | Masters Blender validés | Réutilisation directe |
| [`geometry_nodes/`](geometry_nodes/) | Masters Geometry Nodes validés | Réutilisation directe |
| [`review_ready/`](review_ready/) | Fichiers Blender prêts pour une revue | Ne pas réutiliser sans contrôle |
| [`previews/2d/validated/`](previews/2d/validated/) | PNG 2D des composants validés | Aperçu et supports de cours |
| [`previews/2d/review_ready/`](previews/2d/review_ready/) | PNG 2D à valider | Revue uniquement |
| [`LOCAL_ONLY.md`](LOCAL_ONLY.md) | Modèles tiers non publiés | Usage local jusqu'à confirmation de licence |

Le cycle de vie est : `DRAFT → REVIEW_READY → VALIDATED → DEPRECATED`.

## Composants validés publiés

| ID | Version | Masters Blender | PNG 2D | Fiche YAML |
|---|---:|---|---|---|
| `GN_PHOSPHOLIPID_BILAYER_BIOLOGICAL` | 0.1.0 | [Geometry Nodes](geometry_nodes/gn_phospholipid_bilayer_biological-0.1.0.blend) | [coupe](previews/2d/validated/GN_PHOSPHOLIPID_BILAYER_BIOLOGICAL-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/GN_PHOSPHOLIPID_BILAYER_BIOLOGICAL.yaml) |
| `GN_LIPID_ENVELOPE` | 0.1.0 | [Geometry Nodes](geometry_nodes/gn_lipid_envelope-0.1.0.blend) | — | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/GN_LIPID_ENVELOPE.yaml) |
| `MODEL_BUD_TEXTBOOK` | 0.1.0 | [coupe 3D](cell_components/bud-section-textbook-0.1.0.blend) | [fond blanc](previews/2d/validated/MODEL_BUD_TEXTBOOK-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_BUD_TEXTBOOK.yaml) |
| `MODEL_BUD_VOLUME_TEXTBOOK` | 0.1.0 | [volume 3D](cell_components/bud-volume-textbook-0.1.0.blend) | — | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_BUD_VOLUME_TEXTBOOK.yaml) |
| `MODEL_COAT_GENERIC_TEXTBOOK` | 0.1.0 | [master](cell_components/coat-textbook-0.1.0.blend) | — | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_COAT_GENERIC_TEXTBOOK.yaml) |
| `MODEL_ER_CONVENTIONAL_SECTION` | 0.1.0 | [2D](cell_components/er-conventional-section-2d-0.1.0.blend) | [fond blanc](previews/2d/validated/MODEL_ER_CONVENTIONAL_SECTION-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_ER_CONVENTIONAL_SECTION.yaml) |
| `MODEL_ENDOSOME_EARLY` | 0.2.0 | [2D](cell_components/early-endosome-2d-0.2.0.blend), [3D](cell_components/early-endosome-3d-0.2.0.blend) | [2D](previews/2d/validated/MODEL_ENDOSOME_EARLY-white.png), [3D](previews/3d/validated/MODEL_ENDOSOME_EARLY-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_ENDOSOME_EARLY.yaml) |
| `MODEL_ENDOSOME_LATE` | 0.1.0 | [2D](cell_components/late-endosome-2d-0.1.0.blend), [3D](cell_components/late-endosome-3d-0.1.0.blend) | [2D](previews/2d/validated/MODEL_ENDOSOME_LATE-white.png), [3D](previews/3d/validated/MODEL_ENDOSOME_LATE-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_ENDOSOME_LATE.yaml) |
| `MODEL_MULTI_PASS_TEXTBOOK` | 0.1.1 | [3D validée](cell_components/multi-pass-3d-0.1.1.blend) | [2D à valider](previews/2d/review_ready/MODEL_MULTI_PASS_2D-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_MULTI_PASS_TEXTBOOK.yaml) |
| `MODEL_NUCLEAR_ENVELOPE` | 0.1.0 | [2D](cell_components/nuclear-envelope-simple-2d-0.1.0.blend), [3D](cell_components/nuclear-envelope-simple-3d-0.1.0.blend) | [fond blanc](previews/2d/validated/MODEL_NUCLEAR_ENVELOPE-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_NUCLEAR_ENVELOPE.yaml) |
| `MODEL_NUCLEAR_ENVELOPE_LIPIDS` | 0.1.0 | [2D](cell_components/nuclear-envelope-lipids-2d-0.1.0.blend), [3D](cell_components/nuclear-envelope-lipids-3d-0.1.0.blend) | [fond blanc](previews/2d/validated/MODEL_NUCLEAR_ENVELOPE_LIPIDS-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_NUCLEAR_ENVELOPE_LIPIDS.yaml) |
| `MODEL_POST_FUSION_TEXTBOOK` | 0.1.0 | [2D](cell_components/post-fusion-2d-0.1.0.blend), [3D](cell_components/post-fusion-3d-0.1.0.blend) | [fond blanc](previews/2d/validated/MODEL_POST_FUSION_TEXTBOOK-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_POST_FUSION_TEXTBOOK.yaml) |
| `MODEL_POST_SCISSION_2D` | 0.1.0 | [2D](cell_components/scission-2d-textbook-0.1.0.blend) | [fond blanc](previews/2d/validated/MODEL_POST_SCISSION_2D-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_POST_SCISSION_2D.yaml) |
| `MODEL_POST_SCISSION_TEXTBOOK` | 0.1.0 | [3D](cell_components/scission-textbook-0.1.0.blend) | — | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_POST_SCISSION_TEXTBOOK.yaml) |
| `MODEL_RAB_EFFECTOR_GENERIC` | 0.1.0 | [2D](cell_components/rab-tether-2d-0.1.0.blend), [3D](cell_components/rab-tether-3d-0.1.0.blend) | [fond blanc](previews/2d/validated/MODEL_RAB_EFFECTOR_GENERIC-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_RAB_EFFECTOR_GENERIC.yaml) |
| `MODEL_RIBOSOME_GENERIC` | 0.2.0 | [2D lissée](cell_components/ribosome-smooth-2d-0.2.0.blend), [3D lissée](cell_components/ribosome-smooth-3d-0.2.0.blend) | [fond blanc](previews/2d/validated/MODEL_RIBOSOME_GENERIC-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_RIBOSOME_GENERIC.yaml) |
| `DATA_RIBOSOME_4UG0` | 0.2.0 | [projection](cell_components/ribosome-molecular-2d-0.2.0.blend), [3D Molecular Nodes](cell_components/ribosome-molecular-3d-0.2.0.blend) | [fond blanc](previews/2d/validated/DATA_RIBOSOME_4UG0-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/DATA_RIBOSOME_4UG0.yaml) |
| `MODEL_SNARE_PAIR_SCHEMATIC` | 0.1.0 | [2D](cell_components/snare-schematic-2d-0.1.0.blend), [3D](cell_components/snare-schematic-3d-0.1.0.blend) | [fond blanc](previews/2d/validated/MODEL_SNARE_PAIR_SCHEMATIC-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_SNARE_PAIR_SCHEMATIC.yaml) |
| `MODEL_TRANSLOCON_GENERIC` | 0.1.0 | [2D](cell_components/translocon-2d-0.1.0.blend), [3D](cell_components/translocon-3d-0.1.0.blend) | [fond blanc](previews/2d/validated/MODEL_TRANSLOCON_GENERIC-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_TRANSLOCON_GENERIC.yaml) |

Les PNG transparents sont placés à côté des PNG sur fond blanc avec le suffixe `-transparent.png`.

## Composants publiés pour revue

| ID | Blender | PNG 2D | Fiche YAML |
|---|---|---|---|
| `DATA_AQP1_1FQY` | [structure](review_ready/data-aqp1-1fqy-0.1.0.blend) | [coupe](previews/2d/review_ready/DATA_AQP1_1FQY-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/DATA_AQP1_1FQY.yaml) |
| `GN_MEMBRANE_SHELL` | [Geometry Nodes](review_ready/gn-membrane-shell-0.1.0.blend) | — | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/GN_MEMBRANE_SHELL.yaml) |
| `GN_PHOSPHOLIPID_BILAYER` | [Geometry Nodes](review_ready/gn-phospholipid-bilayer-0.1.0.blend) | [coupe](previews/2d/review_ready/GN_PHOSPHOLIPID_BILAYER-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/GN_PHOSPHOLIPID_BILAYER.yaml) |
| `MODEL_APPROACH_TEXTBOOK` | [2D](review_ready/approach-2d-0.1.0.blend), [3D](review_ready/approach-3d-0.1.0.blend) | [fond blanc](previews/2d/review_ready/MODEL_APPROACH_TEXTBOOK-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_APPROACH_TEXTBOOK.yaml) |
| `MODEL_CARGO_SOLUBLE_TEXTBOOK` | [3D](review_ready/cargo-soluble-3d-0.1.0.blend) | — | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_CARGO_SOLUBLE_TEXTBOOK.yaml) |
| `MODEL_ERGIC_GENERIC` | [2D](review_ready/ergic-2d-0.1.0.blend), [3D](review_ready/ergic-3d-0.1.0.blend) | [fond blanc](previews/2d/review_ready/MODEL_ERGIC_GENERIC-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_ERGIC_GENERIC.yaml) |
| `MODEL_FUSION_PORE_TEXTBOOK` | [2D](review_ready/fusion-pore-2d-0.1.0.blend), [3D](review_ready/fusion-pore-3d-0.1.0.blend) | [fond blanc](previews/2d/review_ready/MODEL_FUSION_PORE_TEXTBOOK-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_FUSION_PORE_TEXTBOOK.yaml) |
| `MODEL_MULTI_PASS_2D` | [2D](review_ready/multi-pass-2d-0.1.0.blend) | [fond blanc](previews/2d/review_ready/MODEL_MULTI_PASS_2D-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_MULTI_PASS_2D.yaml) |
| `MODEL_SINGLE_PASS_TEXTBOOK` | [2D](review_ready/single-pass-2d-0.1.0.blend), [3D](review_ready/single-pass-3d-0.1.0.blend) | [fond blanc](previews/2d/review_ready/MODEL_SINGLE_PASS_2D-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_SINGLE_PASS_TEXTBOOK.yaml) |
| `MODEL_SNARE_PAIR_GENERIC` | [2D](review_ready/snare-generic-2d-0.1.0.blend), [3D](review_ready/snare-generic-3d-0.1.0.blend) | [fond blanc](previews/2d/review_ready/MODEL_SNARE_PAIR_GENERIC-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_SNARE_PAIR_GENERIC.yaml) |
| `MODEL_VESICLE_TEXTBOOK_3D` | [3D](review_ready/vesicle-3d-0.1.0.blend) | [référence 2D](previews/2d/review_ready/MODEL_VESICLE_2D-white.png) | [fiche](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_VESICLE_TEXTBOOK_3D.yaml) |

## Règles de publication

- Un master validé MUST être dans `cell_components/` ou `geometry_nodes/`.
- Un master en revue MUST être dans `review_ready/`.
- Chaque fichier publié MUST être référencé dans `PUBLICATION.yaml`.
- Les brouillons rejetés et les sauvegardes Blender MUST rester hors du dépôt distant.
- Un modèle tiers sans licence de redistribution MUST rester local.
- Les scènes de production MUST rester sans texte pédagogique.
