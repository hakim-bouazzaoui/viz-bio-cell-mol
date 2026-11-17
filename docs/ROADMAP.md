# Roadmap initiale

## Phase 0 — dépôt et environnement

- [x] Créer le dépôt GitHub.
- [x] Ajouter l'arborescence documentaire initiale.
- [x] Définir les principes de communication visuelle et le prompt permanent Astra/Codex.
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

Chaque test doit aussi vérifier qu'Astra peut respecter :

- les conventions DATA / MODEL / ILLUSTRATION ;
- le nommage des objets ;
- les limites de modification ;
- la règle de représentation minimale suffisante.

## Phase 2 — charte visuelle

### Déjà défini

- [x] priorité à l'explication sur l'effet ;
- [x] une idée principale par plan ;
- [x] 3D uniquement lorsqu'elle apporte une information ;
- [x] mouvements et effets uniquement lorsqu'ils ont une fonction ;
- [x] photoréalisme non assimilé à l'exactitude ;
- [x] audit de surcharge visuelle avant validation.

### À définir après les premiers tests

- [ ] typographie ;
- [ ] fond clair/sombre ;
- [ ] palette et codes visuels ;
- [ ] matériaux de base ;
- [ ] style d'annotation ;
- [ ] règles précises d'animation ;
- [ ] niveaux de détail ;
- [ ] paramètres de caméra par type de scène ;
- [ ] conventions pour PowerPoint et vidéo.

La charte devra décliner `VISUAL_COMMUNICATION_STYLE.md`, pas le remplacer.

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

Chaque asset doit préciser son rôle pédagogique, son niveau de détail et les interprétations erronées qu'il faut éviter.

## Phase 4 — quatre démonstrateurs

### Démonstrateur A — génétique

Variant codant → codon → acide aminé → structure.

Objectif supplémentaire : tester le passage contrôlé 2D → 3D sans ajouter d'effet structural non démontré.

### Démonstrateur B — biologie cellulaire

Ligand → récepteur → signalisation → noyau.

Objectif supplémentaire : tester les conventions de causalité, activation, phosphorylation et translocation.

### Démonstrateur C — biologie structurale

Protéine réelle → domaine → résidu → interaction.

Objectif supplémentaire : tester le choix cartoon/surface/atomistique selon l'information à transmettre.

### Démonstrateur D — MCell

Diffusion et liaison ligand-récepteur.

Objectif supplémentaire : rendre la distinction entre simulation et illustration immédiatement compréhensible.

## Phase 5 — workflow pédagogique reproductible

Objectif :

```text
storyboard Markdown
        ↓
manifest YAML
        ↓
choix 2D / 3D / animation / simulation
        ↓
Astra/Codex
        ↓
Blender
        ↓
audit scientifique + audit visuel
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
- `audit_visual_complexity`

Ne pas développer une surcouche MCP spécifique avant d'avoir identifié les opérations réellement répétitives.

## Phase complémentaire — Manimble + BioCartoon (slides animées 2D)

- [x] Lire architecture/code/doc Manimble, fonctionnement de l'éditeur, copie de travail, animation et exports.
- [x] Lire catalogue/CLI/MCP BioCartoon, éditeur, licences et mécanisme d'intégration native à Manimble.
- [x] Documenter le routage 2D/slides vs Blender vs `scientific-figures` et créer un deck Python témoin.
- [ ] **Sur Mac M2/8 Go** : installation Manimble signée, vérification des versions/commandes et premier lancement.
- [ ] Ouvrir et rendre `examples/manimble_biocartoon/deck` à 720p puis 1080p ; constater performances.
- [ ] Insérer une icône BioCartoon choisie, consigner crédits/licence, vérifier fallback SVG/PNG.
- [ ] Exporter MP4 et importer dans PowerPoint ; évaluer lisibilité, codec et effets réels.
- [ ] Vérifier `Save to Original`, Git diff, packaging et contrôle `manimbler --check`.
- [ ] Valider scientifiquement un premier module de cours réel avant publication d'un composant réutilisable.

**Procédure** : [`MANIMBLE_BIOCARTOON_WORKFLOW.md`](MANIMBLE_BIOCARTOON_WORKFLOW.md). Aucun test Mac n'est annoncé comme accompli.
