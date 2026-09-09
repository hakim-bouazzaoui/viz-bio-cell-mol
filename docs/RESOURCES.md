# Ressources

**Vérifiées le 2026-09-09.**

Ce document privilégie les documentations officielles et les bases scientifiques de référence.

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

## 6. Séquences et annotations protéiques

### UniProt

https://www.uniprot.org/

Documentation des annotations de séquence :

https://www.uniprot.org/help/sequence_annotation

Usage :

- séquence canonique ;
- domaines ;
- sites ;
- PTM ;
- régions ;
- variants naturels ;
- fonction ;
- localisation.

Pour les mécanismes pédagogiques importants, préférer les annotations revues et vérifier les références primaires lorsque nécessaire.

---

## 7. Variants

### ClinVar

https://www.ncbi.nlm.nih.gov/clinvar/

Documentation des classifications :

https://www.ncbi.nlm.nih.gov/clinvar/docs/clinsig/

ClinVar peut servir de ressource pour certains exemples pédagogiques de variants, mais une classification de base ne suffit pas à justifier une animation mécanistique précise.

---

## 8. Sources à ajouter selon les besoins

À évaluer lors des premiers cas d'usage :

- Ensembl / MANE pour les références transcriptomiques ;
- NCBI Gene ;
- HGNC ;
- Reactome pour les voies ;
- Gene Ontology ;
- InterPro ;
- Pfam ;
- EMDB pour les cartes de densité ;
- BioModels ;
- BioNetGen ;
- ressources de dynamique moléculaire adaptées.

Ces ressources ne doivent être ajoutées au workflow que si elles répondent à un besoin précis.

---

## 9. Hiérarchie de preuve proposée

Pour une visualisation scientifique :

```text
publication primaire / consensus
        ↓
base de référence curatée
        ↓
donnée structurale ou séquence de référence
        ↓
modèle pédagogique explicite
        ↓
illustration narrative
```

Une ressource visuelle trouvée sur Internet n'est pas une source scientifique par défaut.
