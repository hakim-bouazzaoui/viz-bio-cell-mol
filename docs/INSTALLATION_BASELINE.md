# Installation baseline

**Date de vérification : 2026-09-09**

Ce document décrit la combinaison logicielle retenue comme point de départ. Les versions devront être revérifiées avant une mise à niveau majeure.

## Baseline

| Outil | Baseline | Pourquoi |
|---|---:|---|
| Blender | 5.1+ | Le Blender MCP Server officiel requiert Blender 5.1 ou plus récent |
| Blender MCP Server | version courante Blender Lab | Interface MCP vers Blender et son API Python |
| Molecular Nodes | 4.5.13 comme release GitHub vérifiée au 2026-09-09 | La release 4.5.12 a explicitement ajouté le support de Blender 5.1 / Python 3.13 ; 4.5.13 est la release GitHub la plus récente observée lors de cette vérification |
| MCell / CellBlender | 4.2.0 | Release stable annoncée avec Blender 5.1.0 |
| Python associé à Blender/Molecular Nodes | 3.13 dans la documentation Molecular Nodes actuelle | Molecular Nodes documente une compatibilité Python 3.13 pour sa pile actuelle |
| Codex / ChatGPT desktop / IDE | version récente prenant en charge MCP | Codex peut connecter des serveurs MCP via STDIO ou HTTP et partage la configuration MCP sur le même hôte |
| Modèle | GPT-6 Astra lorsque disponible | Orchestration de tâches complexes et multi-étapes |

## Profil matériel initial : MacBook Air M2 / 8 Go

Le développement initial se fera sur un MacBook Air Apple M2 avec 8 Go de mémoire unifiée. Ce n'est pas une machine de rendu lourd, mais elle convient pour le développement de scènes pédagogiques si l'on maîtrise la mémoire et la complexité.

Baseline de production :

- EEVEE pour le viewport, les itérations rapides et la majorité des animations ;
- Cycles uniquement lorsque le bénéfice visuel justifie le coût de calcul ;
- Metal pour Cycles lorsque disponible dans Blender ;
- éviter les structures atomistiques gigantesques affichées intégralement ;
- préférer les niveaux de détail et les sélections de résidus/domaines ;
- limiter les textures haute résolution ;
- fermer les applications lourdes lorsque Molecular Nodes, Blender et Codex utilisent beaucoup de mémoire ;
- surveiller le swap macOS pendant les premiers démonstrateurs.

Voir `HARDWARE_PROFILE_M2_8GB.md` pour les seuils pratiques.

## Pourquoi ne pas figer toutes les versions immédiatement

Le dépôt doit être reproductible sans rendre les mises à jour impossibles.

Stratégie proposée :

1. conserver cette baseline dans la documentation ;
2. ajouter plus tard un fichier `environment/versions.lock.md` après installation réelle sur la machine ;
3. enregistrer la version de Blender et des extensions dans les métadonnées de chaque production importante ;
4. tester toute montée de version sur une copie du projet.

## Blender MCP Server

Source officielle :

- https://www.blender.org/lab/mcp-server/

Le serveur MCP officiel indique :

- Blender 5.1 ou plus récent ;
- un add-on Blender ;
- un client LLM ;
- le serveur MCP lui-même.

### Sécurité

Le serveur officiel avertit qu'il peut exécuter du code généré par le LLM dans Blender sans garde-fou protégeant les fichiers locaux.

Conséquences pour ce projet :

- machine ou environnement isolé recommandé ;
- pas de données patient ;
- pas de secrets dans le répertoire de travail ;
- contrôle des chemins accessibles ;
- sauvegardes des scènes importantes.

## Codex et MCP

Documentation officielle :

- https://developers.openai.com/codex/mcp

Codex prend en charge les serveurs MCP :

- locaux via STDIO ;
- distants via HTTP streamable.

La documentation indique également que ChatGPT desktop, Codex CLI et l'extension IDE partagent la configuration MCP lorsqu'ils utilisent le même hôte Codex.

### Configuration

Ne pas ajouter ici une commande Blender MCP non vérifiée.

Lors de l'installation réelle :

1. suivre l'installation du Blender MCP Server officiel ;
2. relever la commande ou l'URL effectivement fournie ;
3. l'ajouter via l'interface MCP ou la configuration Codex ;
4. vérifier la connexion avec une scène Blender de test ;
5. documenter la configuration finale dans un fichier local puis dans une version expurgée du dépôt.

## Molecular Nodes

Documentation :

- https://bradyajohnston.github.io/MolecularNodes/
- https://bradyajohnston.github.io/MolecularNodes/api/
- https://github.com/BradyAJohnston/MolecularNodes/releases

Au 2026-09-09, la page GitHub des releases indique `v4.5.13` comme dernière release. La documentation actuelle décrit notamment :

- PDB et mmCIF ;
- trajectoires de dynamique moléculaire ;
- cartes de densité EM ;
- Geometry Nodes ;
- une API Python ;
- des fonctions de rendu et d'annotation.

### Attention

L'API Python de Molecular Nodes est explicitement décrite comme expérimentale et la documentation de développement peut évoluer plus vite que les releases GitHub. Les automatisations importantes doivent donc être testées après chaque mise à jour et la version réellement installée doit être enregistrée.

## MCell / CellBlender

Sources :

- https://mcell.org/
- https://mcell.org/download.html
- https://mcell.org/documentation/

La release stable 4.2.0 annoncée en 2026 est intégrée à Blender 5.1.0 et ajoute notamment une API Python et le support natif du langage BioNetGen.

## Validation d'installation minimale

Créer une scène de test comportant :

1. un objet Blender simple ;
2. un Node Group Geometry Nodes ;
3. une structure importée avec Molecular Nodes ;
4. une connexion MCP permettant à Astra/Codex d'inspecter puis de modifier un objet ;
5. un rendu PNG ;
6. séparément, un modèle CellBlender/MCell minimal de réaction-diffusion.

Ne pas mélanger toutes les briques dans le premier test.

## Nouveau parcours prioritaire (2026-11-17) — Manimble + BioCartoon

Pour créer des diapositives ou animations pédagogiques 2D, **Manimble/Manim Slides est prioritaire** sur Blender MCP. Sur macOS M2/8 Go, installer l'application Manimble depuis ses releases officielles, puis vérifier versions et fonctionnalités. Les performances et exports restent à tester sur cette machine.

Le projet fournit une CLI locale d'acquisition par ID BioCartoon. Pour éviter une collision avec la CLI `scifig` de `scientific-figures`, **utiliser un venv propre au dépôt**, ou l'alias `vizbio` :

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .
vizbio assets biocartoon-acquire --help
```

La CLI officielle `biocartoon` doit exister séparément (voir [`MANIMBLE_PRODUCTION_PLAYBOOK.md`](MANIMBLE_PRODUCTION_PLAYBOOK.md)). L'installation du projet ne télécharge aucune icône, ne lance pas de moteur de recherche alternatif et n'installe pas Blender.
