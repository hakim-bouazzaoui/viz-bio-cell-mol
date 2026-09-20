# Index des composants Blender

## Règle

Ce fichier est l'index canonique des composants graphiques réutilisables. Seuls les composants `VALIDATED` sont disponibles pour une réutilisation sans nouvelle revue complète.

Un composant suit ces états :

```text
DRAFT → REVIEW_READY → VALIDATED → DEPRECATED
```

- `DRAFT` : travail local ou généré, encore modifiable ;
- `REVIEW_READY` : rendu, paramètres et fiche prêts pour la revue humaine ;
- `VALIDATED` : revue scientifique et visuelle terminée ; fichier `.blend` versionné dans `assets/` ;
- `DEPRECATED` : conservé pour la traçabilité, mais interdit pour une nouvelle production.

## Composants du système endomembranaire

| ID | Version | Statut | Rôle | Lien GitHub | Lien local | Générateur |
|---|---:|---|---|---|---|---|
| `MODEL_VESICLE_CUTAWAY` | 0.1.0 | DRAFT | Vésicule générique et coupe illustrative | — | [`asset-library.blend`](</Users/hakimbouazzaoui/Documents/visualisations pedagogiques biocell biomol/projets/systeme-endomembranaire-v1/blender/modules/modules-01/asset-library.blend>) | [`build_sem_modules.py`](../projets/systeme-endomembranaire-v1/scripts/build_sem_modules.py) |
| `MODEL_MEMBRANE_PATCH` | 0.1.0 | DRAFT | Patch membranaire simplifié | — | [`asset-library.blend`](</Users/hakimbouazzaoui/Documents/visualisations pedagogiques biocell biomol/projets/systeme-endomembranaire-v1/blender/modules/modules-01/asset-library.blend>) | [`build_sem_modules.py`](../projets/systeme-endomembranaire-v1/scripts/build_sem_modules.py) |
| `MODEL_PROTEIN_TM_GENERIC` | 0.1.0 | DRAFT | Protéine transmembranaire générique | — | [`asset-library.blend`](</Users/hakimbouazzaoui/Documents/visualisations pedagogiques biocell biomol/projets/systeme-endomembranaire-v1/blender/modules/modules-01/asset-library.blend>) | [`build_sem_modules.py`](../projets/systeme-endomembranaire-v1/scripts/build_sem_modules.py) |
| `MODEL_CARGO_SOLUBLE` | 0.1.0 | DRAFT | Cargo luminal générique | — | [`asset-library.blend`](</Users/hakimbouazzaoui/Documents/visualisations pedagogiques biocell biomol/projets/systeme-endomembranaire-v1/blender/modules/modules-01/asset-library.blend>) | [`build_sem_modules.py`](../projets/systeme-endomembranaire-v1/scripts/build_sem_modules.py) |
| `GN_PHOSPHOLIPID_BILAYER` | 0.1.0 | REVIEW_READY | Bicouche procédurale avec lipides lisibles | — | [`gn_phospholipid_bilayer-0.1.0.blend`](</Users/hakimbouazzaoui/Documents/visualisations pedagogiques biocell biomol/projets/systeme-endomembranaire-v1/blender/components/bilayer-draft-03/gn_phospholipid_bilayer-0.1.0.blend>) | [`build_phospholipid_bilayer.py`](../projets/systeme-endomembranaire-v1/scripts/build_phospholipid_bilayer.py) |
| `GN_PHOSPHOLIPID_BILAYER_BIOLOGICAL` | 0.1.0 | VALIDATED | Variante organique avec trois formes lipidiques et feuillets irréguliers | [GitHub](https://github.com/hakim-bouazzaoui/viz-bio-cell-mol/blob/main/assets/geometry_nodes/gn_phospholipid_bilayer_biological-0.1.0.blend) | [Fichier maître](</Users/hakimbouazzaoui/Documents/visualisations pedagogiques biocell biomol/assets/geometry_nodes/gn_phospholipid_bilayer_biological-0.1.0.blend>) | [`build_biological_bilayer.py`](../projets/systeme-endomembranaire-v1/scripts/build_biological_bilayer.py) |
| `GN_MEMBRANE_SHELL` | 0.1.0 | REVIEW_READY | Enveloppe continue, fermée ou en coupe | — | [Fichier Blender](</Users/hakimbouazzaoui/Documents/visualisations pedagogiques biocell biomol/projets/systeme-endomembranaire-v1/blender/components/membrane-shell-01/gn_membrane_shell-0.1.0.blend>) | [`build_membrane_shell.py`](../projets/systeme-endomembranaire-v1/scripts/build_membrane_shell.py) |
| `GN_ER_NETWORK` | 0.1.0 | PLANNED | Réseau continu de citernes et tubules | — | — | — |
| `MODEL_MITOCHONDRION_GENERIC` | 0.1.0 | PLANNED | Mitochondrie générique à double membrane | — | — | — |
| `GN_LIPID_ENVELOPE` | 0.1.0 | VALIDATED | Enveloppe courbe agrandie, cavité élargie | [GitHub](https://github.com/hakim-bouazzaoui/viz-bio-cell-mol/blob/main/assets/geometry_nodes/gn_lipid_envelope-0.1.0.blend) | [Fichier maître](</Users/hakimbouazzaoui/Documents/visualisations pedagogiques biocell biomol/assets/geometry_nodes/gn_lipid_envelope-0.1.0.blend>) | [Générateur](../projets/systeme-endomembranaire-v1/scripts/build_lipid_envelope.py) |

Les liens GitHub sont ajoutés uniquement au passage en `VALIDATED`. Le lien local d'un brouillon peut pointer vers un fichier ignoré par Git.

## Promotion vers `VALIDATED`

1. Geler l'identifiant et la version.
2. Vérifier la topologie, le rôle pédagogique et les simplifications.
3. Vérifier les vues `PREVIEW_LOW`, `TEACHING` et `FINAL_HIGH` si elles existent.
4. Vérifier qu'aucun texte pédagogique n'est intégré au composant.
5. Enregistrer le `.blend` autonome dans le sous-dossier approprié de `assets/`.
6. Marquer les collections, objets, matériaux ou groupes de nœuds utiles comme assets Blender.
7. Ajouter la fiche de métadonnées, le lien GitHub et le lien local.
8. Mettre cet index à jour dans le même commit.

Base distante du dépôt : `https://github.com/hakim-bouazzaoui/viz-bio-cell-mol`.
