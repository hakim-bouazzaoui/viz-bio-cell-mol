# Roadmap initiale

## Phase 0 — dépôt et environnement

- [x] Créer le dépôt GitHub.
- [x] Ajouter l'arborescence documentaire initiale.
- [ ] Choisir une licence.
- [ ] Installer Blender 5.1+.
- [ ] Installer/configurer Blender MCP Server.
- [ ] Installer Molecular Nodes compatible.
- [ ] Installer/tester MCell/CellBlender 4.2.0.
- [ ] Connecter Codex/Astra au serveur MCP.
- [ ] Enregistrer les versions réelles dans un lock documentaire.

## Phase 1 — validation technique minimale

Créer quatre tests indépendants :

1. Blender + MCP ;
2. Geometry Nodes ;
3. Molecular Nodes ;
4. CellBlender/MCell.

Puis seulement construire un exemple combiné.

## Phase 2 — charte visuelle

Définir :

- typographie ;
- fond clair/sombre ;
- matériaux ;
- codes visuels ;
- style d'annotation ;
- règles d'animation ;
- niveaux de détail.

## Phase 3 — bibliothèque MVP

Créer et valider :

- membrane ;
- noyau ;
- ADN ;
- nucléosome ;
- chromatine ;
- chromosome ;
- marqueur de variant ;
- protéine générique ;
- récepteur ;
- ligand ;
- flèche activation/inhibition.

## Phase 4 — quatre démonstrateurs

### Démonstrateur A — génétique

Variant codant → codon → acide aminé → structure.

### Démonstrateur B — biologie cellulaire

Ligand → récepteur → signalisation → noyau.

### Démonstrateur C — biologie structurale

Protéine réelle → domaine → résidu → interaction.

### Démonstrateur D — MCell

Diffusion et liaison ligand-récepteur.

## Phase 5 — workflow pédagogique reproductible

Objectif :

```text
storyboard Markdown
        ↓
manifest YAML
        ↓
Astra/Codex
        ↓
Blender
        ↓
QC
        ↓
exports
```

## Phase 6 — automatisation avancée

Créer progressivement des fonctions/scripts stables :

- `create_cell_scene`
- `create_dna_model`
- `highlight_variant`
- `import_structure`
- `highlight_residue`
- `create_pathway`
- `create_annotation`
- `render_slide`
- `render_animation`

Ne pas développer une surcouche MCP spécifique avant d'avoir identifié les opérations réellement répétitives.
