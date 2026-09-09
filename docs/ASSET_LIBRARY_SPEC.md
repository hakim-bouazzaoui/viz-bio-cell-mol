# Spécification de la bibliothèque d'assets

## Objectif

Construire une bibliothèque de composants scientifiques validés et réutilisables afin d'éviter de reconstruire chaque cours à partir de zéro.

## 1. Organisation

```text
assets/
├── blender/
│   ├── templates/
│   └── scenes/
├── geometry_nodes/
├── materials/
├── cell_components/
└── molecular_components/
```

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

## 4. Métadonnées

Chaque asset validé doit avoir une fiche Markdown ou YAML :

```yaml
asset_id: GN_DNA_DOUBLE_HELIX
version: 0.1.0
category: MODEL
domain: genomics
scientific_scope:
simplifications:
parameters:
dependencies:
blender_version:
review_status:
review_date:
```

## 5. Versionnement

Utiliser un versionnement simple :

- patch : correction visuelle sans changement scientifique ;
- minor : nouveaux paramètres ou amélioration compatible ;
- major : changement de sens, convention ou structure nécessitant une revue.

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

## 7. Assets Molecular Nodes

Ne pas stocker uniquement le résultat visuel.

Conserver :

- identifiant PDB/AlphaFold ;
- sélection utilisée ;
- style ;
- éventuelles transformations ;
- fichier source uniquement si sa licence et son poids rendent cela pertinent ;
- sinon un manifeste de récupération.

## 8. Critères « validé »

Un asset est `VALIDATED` lorsque :

- sa finalité est définie ;
- sa simplification est comprise ;
- ses paramètres sont documentés ;
- son comportement est testé ;
- son rendu est lisible ;
- sa signification scientifique a été revue.

Avant cela : `DRAFT`.
