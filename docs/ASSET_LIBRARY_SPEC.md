# Spécification de la bibliothèque d'assets

## Objectif

Construire une bibliothèque de composants scientifiques validés et réutilisables afin d'éviter de reconstruire chaque cours à partir de zéro.

Un asset n'est pas validé uniquement parce qu'il est techniquement propre ou visuellement réussi. Il doit avoir une fonction pédagogique définie et ne pas induire de lecture scientifique non voulue.

## 1. Organisation

```text
assets/
├── COMPOSANTS.md
├── README.md
├── LOCAL_ONLY.md
├── cell_components/
├── geometry_nodes/
├── review_ready/
├── previews/
│   └── 2d/
│       ├── validated/
│       └── review_ready/
├── blender/
│   ├── templates/
│   └── scenes/
├── geometry_nodes/
├── materials/
├── cell_components/
└── molecular_components/
```

`COMPOSANTS.md` est l'index canonique pour les humains. `projets/systeme-endomembranaire-v1/catalog/PUBLICATION.yaml` est le registre machine. Un fichier `.blend` publié DOIT être lié depuis les deux fichiers.

## 2. Types d'assets prioritaires

### Cellule

- membrane plasmique ;
- noyau ;
- enveloppe nucléaire ;
- pore nucléaire ;
- mitochondrie ;
- réticulum endoplasmique ;
- Golgi ;
- lysosome/endosome ;
- vésicule ;
- centrosome ;
- microtubule ;
- actine.

### Génétique / génomique

- ADN double hélice pédagogique ;
- paire de bases ;
- exon/intron ;
- transcription ;
- ARNm ;
- spliceosome simplifié ;
- ribosome ;
- nucléosome ;
- chromatine ;
- chromosome ;
- marqueur de variant ;
- CNV ;
- inversion ;
- translocation ;
- fusion.

### Protéines

- protéine générique ;
- domaine ;
- ligand ;
- site actif ;
- interface ;
- résidu mis en évidence ;
- phosphorylation ;
- ubiquitination ;
- complexe protéique.

### Oncologie moléculaire

- récepteur membranaire ;
- kinase ;
- GTPase ;
- facteur de transcription ;
- activation/inhibition ;
- amplification ;
- perte allélique ;
- fusion ;
- voie de signalisation générique.

## 3. Paramètres d'un asset

Chaque asset procédural doit exposer uniquement les paramètres utiles.

Exemple `GN_DNA_DOUBLE_HELIX` :

```text
length
radius
pitch
base_spacing
show_bases
show_backbone
detail_level
material_A
material_T
material_G
material_C
```

Exemple `GN_MEMBRANE_PATCH` :

```text
width
height
curvature
thickness
detail_level
show_lipids
surface_material
```

Les assets complexes devraient, lorsque pertinent, accepter des niveaux de détail cohérents avec :

- `PREVIEW_LOW` ;
- `TEACHING` ;
- `FINAL_HIGH`.

Le niveau `TEACHING` doit être optimisé pour la compréhension, pas pour le maximum de détails.

## 4. Métadonnées

Chaque asset validé doit avoir une fiche Markdown ou YAML :

```yaml
asset_id: GN_DNA_DOUBLE_HELIX
version: 0.1.0
category: MODEL
domain: genomics
pedagogical_role: ""
scientific_scope: ""
simplifications: []
recommended_representation: ""
recommended_views: []
level_of_detail_modes:
  - PREVIEW_LOW
  - TEACHING
  - FINAL_HIGH
parameters: []
dependencies: []
blender_version: ""
visual_risks: []
# Exemples :
# - "ne pas interpréter le rayon de l'hélice comme étant à l'échelle avec la cellule"
# - "animation éventuelle illustrative, pas dynamique moléculaire"
review_status: DRAFT
review_date: ""
```

### `pedagogical_role`

Décrit ce que l'asset doit aider à comprendre.

Exemple :

> Montrer l'organisation en double hélice et permettre la mise en évidence locale d'une paire de bases.

### `visual_risks`

Liste les interprétations erronées plausibles créées par la représentation.

Exemples :

- taille non à l'échelle ;
- nombre de molécules arbitraire ;
- mouvement illustratif pouvant être confondu avec une dynamique réelle ;
- surface simplifiée ;
- couleur sans signification biologique intrinsèque.

Ce champ doit guider les prompts Astra et la revue finale.

## 5. Versionnement

Utiliser un versionnement simple :

- patch : correction visuelle sans changement scientifique ;
- minor : nouveaux paramètres ou amélioration compatible ;
- major : changement de sens, convention ou structure nécessitant une revue.

Un changement d'apparence qui modifie l'interprétation scientifique n'est pas une simple correction cosmétique.

## 5.1 Cycle de vie

```text
DRAFT → REVIEW_READY → VALIDATED → DEPRECATED
```

- Un brouillon reste dans le projet qui l'a produit.
- Un composant `VALIDATED` doit être copié dans `assets/`, commité et indexé dans `assets/COMPOSANTS.md`.
- Une animation doit lier ou ajouter ce composant validé. Elle ne doit pas maintenir une copie divergente sans nouvelle version.
- Le fichier `.blend`, le script générateur et la fiche de métadonnées forment ensemble la source du composant.
- Un composant validé ne doit pas contenir de texte pédagogique.

## 6. Templates de scène

Prévoir au minimum :

- `TEMPLATE_16x9_LIGHT.blend`
- `TEMPLATE_16x9_DARK.blend`
- `TEMPLATE_TRANSPARENT.blend`
- `TEMPLATE_MOLECULAR_CLOSEUP.blend`

Les templates doivent standardiser :

- résolution ;
- caméra ;
- éclairage ;
- unité de scène ;
- collections ;
- conventions de noms ;
- compositing ;
- paramètres d'export.

Ils ne doivent pas imposer des effets décoratifs. Glow, profondeur de champ, bloom ou mouvements de caméra restent désactivés par défaut sauf justification.

## 7. Assets Molecular Nodes

Ne pas stocker uniquement le résultat visuel.

Conserver :

- identifiant PDB/AlphaFold ;
- sélection utilisée ;
- style ;
- éventuelles transformations ;
- fichier source uniquement si sa licence et son poids rendent cela pertinent ;
- sinon un manifeste de récupération.

Un asset Molecular Nodes doit préciser le niveau de représentation recommandé : cartoon, surface, ball-and-stick ou atomistique local.

## 8. Critères « validé »

Un asset est `VALIDATED` lorsque :

- sa finalité est définie ;
- son rôle pédagogique est défini ;
- sa simplification est comprise ;
- ses risques d'interprétation sont documentés ;
- ses paramètres sont documentés ;
- son comportement est testé ;
- son rendu est lisible ;
- sa signification scientifique a été revue ;
- il respecte `VISUAL_COMMUNICATION_STYLE.md`.

Avant cela : `DRAFT`.
