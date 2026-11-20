# Ressources

**Socle vérifié le 2026-09-09 ; méthodes de simulation ajoutées le 2026-09-27.**

Ce document privilégie les documentations officielles, les bases curatées et les ressources scientifiques de référence.

## 1. Blender

### Blender MCP Server — officiel Blender Lab

https://www.blender.org/lab/mcp-server/

Usage dans le projet :

- connexion LLM ↔ Blender ;
- interface vers l'API Python Blender ;
- inspection et modification de scènes ;
- automatisation.

Point important : la page officielle avertit explicitement que du code généré par le LLM peut être exécuté dans Blender sans garde-fou protégeant les fichiers locaux.

### Blender 5.1 — Geometry Nodes

https://docs.blender.org/manual/en/5.1/modeling/geometry_nodes/

Usage :

- géométrie procédurale ;
- instances ;
- courbes ;
- meshes ;
- volumes ;
- Node Groups réutilisables ;
- simulation zones lorsque pertinent.

### Blender Python API

https://docs.blender.org/api/current/

Usage :

- automatisation `bpy` ;
- création de scènes ;
- matériaux ;
- animation ;
- caméra ;
- rendu ;
- manipulation de node trees.

---

## 1 bis. mol-blender — rendu structural prioritaire (ajout 2026-11-20)

- [Galerie et explication](https://500.kim/resources/slop)
- [Dépôt mol-blender, CLI officielle et presets](https://github.com/magnusbauer/mol_blender)
- [Instructions d'agent/installation](https://github.com/magnusbauer/mol_blender/blob/main/AGENTS.md)
- [Versions verrouillées](https://github.com/magnusbauer/mol_blender/blob/main/mol_blender/runtime.lock.json)
- [Licences et dépendances](https://github.com/magnusbauer/mol_blender/blob/main/THIRD_PARTY_NOTICES.md)
- [Procédure interne, routage et sécurité](MOLECULAR_RENDERING.md)

Utiliser ce moteur pour le rendu d'une structure réelle PDB/mmCIF de protéines/ADN/ARN/complexes, avec manifestes de provenance et styles configurables. Le runtime Blender 5.0.1/Molecular Nodes 4.5.10 est **séparé** du Blender 5.1+ interne. Ne pas copier son code dans le dépôt ; ne pas exécuter de PSE non fiables. Conserver Manimble, Geometry Nodes et les générateurs existants pour les modèles schématiques simplifiés.

---

## 2. Molecular Nodes

### Documentation

https://bradyajohnston.github.io/MolecularNodes/

### Python API

https://bradyajohnston.github.io/MolecularNodes/api/

### Releases

https://github.com/BradyAJohnston/MolecularNodes/releases

Usage :

- PDB ;
- mmCIF ;
- structures moléculaires ;
- trajectoires MD ;
- données EM ;
- sélections ;
- styles ;
- annotations ;
- intégration Geometry Nodes.

La documentation précise que l'API Python reste expérimentale. Elle doit être testée après mise à niveau.

### Trajectoires MD

https://bradyajohnston.github.io/MolecularNodes/tutorials/trajectories.html

Les trajectoires reposent notamment sur MDAnalysis et peuvent être synchronisées avec la timeline Blender.

### VMD → Blender (optionnel)

VMD peut charger des structures PDB et des trajectoires, appliquer des sélections et préparer une représentation avant l'import dans Blender.

- Documentation VMD : https://www.ks.uiuc.edu/Research/vmd/
- Chargement des structures : https://www.ks.uiuc.edu/Research/vmd/current/ug/node25.html
- Formats pris en charge : https://www.ks.uiuc.edu/Research/vmd/current/ug/node26.html

Cette voie est complémentaire à Molecular Nodes. Elle est utile lorsqu'une sélection ou une représentation VMD est nécessaire. Elle ne doit pas remplacer Molecular Nodes sans raison documentée.

Conserver dans le manifeste :

- l'identifiant et la source de la structure ou de la trajectoire ;
- la version de VMD ;
- les sélections et représentations appliquées ;
- le format et la méthode d'export vers Blender ;
- les transformations ajoutées dans Blender.

### Méthodes Blender pour membranes et organites

La synthèse opérationnelle est dans [`BLENDER_SCIENTIFIC_ILLUSTRATION_METHODS.md`](BLENDER_SCIENTIFIC_ILLUSTRATION_METHODS.md).

Tutoriels techniques étudiés :

- Brady Johnston, [Making (Procedural) Membranes — Blender for Biochemists](https://www.youtube.com/watch?v=FfXJsvxhRQk) ;
- CG Figures, [How to Make Phospholipid Bilayers and Cells in Blender 2.8](https://www.youtube.com/watch?v=LEmQoIxtbcQ) ;
- CG Figures, [How to Make Mitochondria in Blender](https://www.youtube.com/watch?v=1hag-4lX_sA) ;
- CG Figures, [How to Make the Endoplasmic Reticulum in Blender](https://www.youtube.com/watch?v=8Ta2ViBTNOY).

Ces ressources fournissent des techniques Blender. Elles ne remplacent pas les sources scientifiques de morphologie. Les méthodes anciennes doivent être adaptées aux nœuds et à l'API de Blender 5.2.

---

## 3. MCell / CellBlender

### Site

https://mcell.org/

### Téléchargement

https://mcell.org/download.html

### Documentation

https://mcell.org/documentation/

Usage :

- simulation spatiale 3D ;
- diffusion ;
- réactions ;
- interactions avec surfaces ;
- microphysiologie cellulaire ;
- visualisation dans Blender.

Baseline actuelle retenue : MCell/CellBlender 4.2.0 avec Blender 5.1.0.

---

## 4. Codex / MCP / Astra

### MCP dans Codex

https://developers.openai.com/codex/mcp

Usage :

- connexion de Codex à des serveurs MCP ;
- serveur local STDIO ou serveur HTTP ;
- partage de configuration entre clients Codex sur le même hôte.

### Release notes OpenAI

https://openai.com/products/release-notes/

Utiliser les release notes pour vérifier la disponibilité et les évolutions de GPT-6 Astra avant de figer une configuration.

---

## 5. Structures moléculaires

### RCSB Protein Data Bank

https://www.rcsb.org/

Source prioritaire pour les structures 3D expérimentales et les métadonnées associées.

Téléchargement programmatique :

https://www.rcsb.org/docs/programmatic-access/file-download-services

Format à privilégier pour les nouvelles automatisations : PDBx/mmCIF.

### AlphaFold Protein Structure Database

https://alphafold.ebi.ac.uk/

Base de structures prédites.

Règle du projet : une structure AlphaFold doit être identifiée comme prédite et les informations de confiance doivent être prises en compte lorsque la visualisation les rend pertinentes.

---

## 6. Séquences, transcrits et nomenclature génomique

Ces ressources font partie du socle du projet dès qu'une visualisation montre un gène, un transcript, un exon, un variant ou une conséquence codante.

### MANE — NCBI / EMBL-EBI

https://www.ncbi.nlm.nih.gov/refseq/MANE/

MANE fournit des couples de transcrits RefSeq/Ensembl appariés. `MANE Select` constitue un point de départ standard pour représenter un transcript humain, et `MANE Plus Clinical` ajoute des transcrits nécessaires à certains variants cliniquement pertinents.

Usage dans le projet :

- choix du transcript de référence ;
- cohérence des numéros d'exons et positions codantes ;
- liaison entre identifiants RefSeq et Ensembl ;
- documentation des variants ADN/ARN/protéine.

Ne pas supposer qu'un transcript canonique UniProt est automatiquement le meilleur transcript pour une nomenclature de variant.

### HGNC

https://www.genenames.org/

Ressource de référence pour les symboles et noms approuvés des gènes humains.

Usage :

- symboles de gènes ;
- noms approuvés ;
- identifiants HGNC ;
- contrôle d'anciens symboles et synonymes.

### Ensembl

https://www.ensembl.org/

Usage :

- contexte génomique ;
- transcripts ;
- exons ;
- annotations ;
- coordonnées ;
- visualisation de locus.

### NCBI Gene / RefSeq

https://www.ncbi.nlm.nih.gov/gene/

https://www.ncbi.nlm.nih.gov/refseq/

Usage :

- séquences et annotations de référence ;
- correspondances entre gènes, transcripts et protéines ;
- contexte documentaire.

---

## 7. Séquences et annotations protéiques

### UniProt

https://www.uniprot.org/

Documentation des annotations de séquence :

https://www.uniprot.org/help/sequence_annotation

Usage :

- séquence protéique ;
- domaines ;
- sites ;
- PTM ;
- régions ;
- variants naturels ;
- fonction ;
- localisation.

Pour les mécanismes pédagogiques importants, préférer les annotations revues et vérifier les références primaires lorsque nécessaire.

### InterPro

https://www.ebi.ac.uk/interpro/

Usage :

- familles protéiques ;
- domaines ;
- répétitions ;
- sites conservés, actifs ou de liaison ;
- architecture de domaine.

InterPro est particulièrement utile pour décider quelles régions d'une protéine doivent être mises en évidence dans une scène Molecular Nodes.

---

## 8. Voies et mécanismes biologiques

### Reactome

https://reactome.org/

Reactome est une base curatée et revue par les pairs de voies et réactions biologiques humaines.

Usage dans le projet :

- ordre et nature des événements d'une voie ;
- liaison ;
- activation ;
- translocation ;
- dégradation ;
- catalyse ;
- organisation hiérarchique des pathways.

Reactome est une source privilégiée pour construire le storyboard d'une voie de signalisation, mais la visualisation finale doit être simplifiée au niveau pédagogique visé plutôt que reproduire intégralement la complexité de la base.

---

## 9. Variants

### ClinVar

https://www.ncbi.nlm.nih.gov/clinvar/

Documentation des classifications :

https://www.ncbi.nlm.nih.gov/clinvar/docs/clinsig/

ClinVar peut servir de ressource pour certains exemples pédagogiques de variants, mais une classification de base ne suffit pas à justifier une animation mécanistique précise.

Pour un exemple de variant, distinguer :

1. nomenclature correcte ;
2. classification clinique ;
3. mécanisme moléculaire ;
4. effet structural éventuel.

Ces quatre niveaux peuvent nécessiter des sources différentes.

---

## 10. Ressources complémentaires à ajouter selon les besoins

- Gene Ontology ;
- Pfam lorsque son utilisation directe apporte quelque chose par rapport à InterPro ;
- EMDB pour les cartes de densité ;
- BioModels ;
- BioNetGen ;
- ressources de dynamique moléculaire adaptées ;
- publications primaires mécanistiques.

Ces ressources ne doivent être ajoutées au workflow que si elles répondent à un besoin précis.

---

## 11. Hiérarchie de preuve proposée

Pour une visualisation scientifique :

```text
publication primaire / consensus
        ↓
base de référence curatée
        ↓
donnée structurale / séquence / transcript de référence
        ↓
modèle pédagogique explicite
        ↓
illustration narrative
```

Une ressource visuelle trouvée sur Internet n'est pas une source scientifique par défaut.

## 12. Principe de croisement des sources

Une seule base ne répond généralement pas à toutes les questions.

Exemple pour un variant oncogénique :

```text
HGNC                → symbole du gène
MANE / RefSeq       → transcript et nomenclature
ClinVar / littérature → classification et contexte
UniProt / InterPro  → domaine et fonction
RCSB PDB / AlphaFold → structure
Reactome            → voie de signalisation
publication primaire → mécanisme précis si nécessaire
```

Le storyboard doit être construit à partir de cette hiérarchie de preuves avant la mise en scène Blender.

## 13. Simulations et modèles pour de futures animations

- [Lecture critique de Chavent et al. (2016) et Shen et al. (2017)](DYNAMIQUE_MOLECULAIRE_SOURCES_2016_2017.md) : portée scientifique, disponibilité du code et des données, règles d'animation.
- [Cellule entière Martini de Stevens et al. (2023)](CELLULE_ENTIERE_MARTINI_STEVENS_2023.md) : modèle initial de JCVI-syn3A, code de construction, audit de la composition et traduction Blender/SVG.
- [Choix des méthodes de modélisation](METHODES_DE_MODELISATION_POUR_ANIMATIONS.md) : docking, PBPK, QSAR, CFD hémodynamique, cinétique cellulaire et Monte Carlo.
- [Pipeline calcul scientifique → Blender et SVG](PIPELINE_MODELES_BLENDER_SVG.md) : données natives, adaptateurs, vues 2D/3D, SVG éditable, synchronisation et validation.
- [Manifeste des deux articles et des fichiers récupérés](../data/reference/manifests/md_sources_2016_2017.json) : DOI, URL, révision et empreintes SHA-256.
- [Manifeste Stevens–JCVI-syn3A](../data/reference/manifests/martini_cell_stevens_2023.json) et [script d'audit de la composition](../scripts/audit_martini_syn3a_composition.py) : fichier source, révisions des outils et écarts de comptage.
- [Modèle de manifeste pour une simulation](../data/reference/manifests/simulation_visualization_template.yaml) et [exemple de candidature Shen C3](../data/reference/manifests/shen_2017_c3_visualization_candidate.yaml) : provenance, limites et livrables avant production.

---

## 14. Manimble + BioCartoon — animation pédagogique 2D et ressources graphiques (examinés le 2026-11-17)

- **Manimble** : [site/documentation](https://pachterlab.github.io/Manimble/), [GitHub](https://github.com/pachterlab/Manimble), [releases macOS](https://github.com/pachterlab/Manimble/releases), [architecture moteur Python et front-end Swift](https://github.com/pachterlab/Manimble/blob/main/docs/developers/architecture.md), [édition avec agents](https://github.com/pachterlab/Manimble/blob/main/docs/ai/agents.md), [format du deck](https://github.com/pachterlab/Manimble/blob/main/docs/reference/deck-format.md), [export](https://github.com/pachterlab/Manimble/blob/main/docs/sharing/export.md), [limites](https://github.com/pachterlab/Manimble/blob/main/docs/reference/limitations.md).
- **BioCartoon** : [site/catalogue](https://biocartoon.com/), [CLI/catalogue et MCP](https://github.com/josephrich98/biocartoon), [éditeur desktop/web](https://github.com/josephrich98/biocartoon-app), [code MCP](https://github.com/josephrich98/biocartoon/blob/main/catalog/src/mcp.rs), [licences par collection et par icône](https://github.com/josephrich98/biocartoon/blob/main/NOTICE.md).
- **Source intégration native** : [`BioCartoon.swift` de Manimble](https://github.com/pachterlab/Manimble/blob/main/apps/macos/Sources/Manimble/BioCartoon.swift) et [préparation SVG + fallback PNG](https://github.com/pachterlab/Manimble/blob/main/engine/manimble/svg_icon.py).
- **Guide du dépôt** : [`MANIMBLE_BIOCARTOON_WORKFLOW.md`](MANIMBLE_BIOCARTOON_WORKFLOW.md), avec procédure macOS M2/8 Go, distinctions Blender/Manimble/BioCartoon, préservation des sources Python, crédit de chaque asset, tests et livrables.
- **Exemple source** : [`examples/manimble_biocartoon/`](../examples/manimble_biocartoon/) (non encore rendu sur Mac).

Ces ressources ne remplacent ni les données scientifiques primaires, ni Blender pour la 3D/simulation, ni `scientific-figures` pour la figure quantitative. Le catalogue et le CLI BioCartoon sont sous BSD-2-Clause, l'éditeur sous AGPLv3+ ; **les illustrations ont leurs licences propres**. Toute animation Manim destinée à PowerPoint doit être exportée en **MP4** pour conserver son mouvement.
