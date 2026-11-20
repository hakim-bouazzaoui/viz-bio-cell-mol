# Contrat d'exécution portable pour tous les agents

**Applicable à ChatGPT, Claude, Claude Code, Codex, Hermes, Gemini et à tout autre agent/LLM disposant du dépôt.** Une machine ou une connexion MCP n'est jamais implicite. Les règles permanentes se trouvent dans [`AGENTS.md`](../AGENTS.md).

## Priorité effective

1. **Manimble + Manim Slides + Python** : présentation, diapositives, transitions, animations explicatives 2D, figures pédagogiques et supports destinés à PowerPoint. Conserver le deck comme code source, livrer **MP4** pour toute animation. Utiliser **GIF** seulement pour une courte boucle, sur demande ou si la plateforme destinataire n'accepte pas la vidéo.
2. **Assets existants d'abord** : chercher dans les composants locaux puis dans la bibliothèque **BioCartoon** via le **moteur officiel** (`biocartoon search` ou le panneau intégré à Manimble), inspecter la proposition, vérifier licence et pertinence. Pour importer de façon contrôlée un asset sélectionné : `scifig assets biocartoon-acquire <ID>`, **commande locale de ce dépôt**, alias `vizbio`.
3. **mol-blender pour une structure réelle de protéine, ADN, ARN ou complexe** : préférer les coordonnées PDB/mmCIF et le moteur externe avec ses presets/manifeste ; utiliser `vizbio molecules doctor/render` si disponible. Pour un **schéma sans coordonnées**, garder Manimble / Geometry Nodes / anciens assets. Pour une vraie trajectoire ou une composition 3D plus libre, utiliser Molecular Nodes direct, VMD, Blender ou MCell. Conserver PNG/MP4 pour montage dans Manimble, et la provenance de la structure.
4. **`scientific-figures` (dépôt distinct)** : figures quantitatives de publication, statistiques, panneaux, métadonnées de manuscrit. **Ne pas y dupliquer la recherche BioCartoon ni modifier ce dépôt au titre de la présente intégration.**

Le code Python, le manifeste, les sources scientifiques et les citations sont l'état canonique. MP4, GIF et PNG sont des dérivés. Un moteur de rendu choisi ne devient jamais une preuve scientifique.

## Lecture obligatoire avant la tâche

1. `AGENTS.md` et ce fichier.
2. [`MANIMBLE_PRODUCTION_PLAYBOOK.md`](MANIMBLE_PRODUCTION_PLAYBOOK.md) pour l'exécution.
3. [`MANIMBLE_BIOCARTOON_WORKFLOW.md`](MANIMBLE_BIOCARTOON_WORKFLOW.md) pour l'analyse amont, les licences, la provenance, les limites d'édition et d'export.
4. `docs/SCIENTIFIC_VISUALIZATION_RULES.md`, `docs/VISUAL_COMMUNICATION_STYLE.md`, `docs/REVIEW_CHECKLIST.md`, storyboard et manifeste propres au projet.

Ne pas faire dépendre ce protocole d'un historique de conversation, d'une mémoire propriétaire, de chemins utilisateur, de clés API, de modèles sous licence non documentée, de services médicaux ou d'un MCP particulier.

## Choix moléculaire (obligatoire)

Avant de générer une protéine, une chaîne d'ADN/ARN, un complexe ou une interaction, lire [MOLECULAR_RENDERING.md](MOLECULAR_RENDERING.md). Demander si le besoin est **une structure réelle à coordonnées** ou **une illustration schématique** : cela détermine le moteur, pas l'attrait d'une image 3D. Ne pas confondre une rotation caméra avec un mouvement biologique et ne pas déduire un effet structural d'un variant sans preuve.

Les outils mol-blender, PyMOL et son runtime Blender verrouillé doivent être installés **séparément**. Sans accès à ce runtime, l'agent peut écrire les commandes et les sources, mais ne doit jamais prétendre avoir rendu une structure. `.pse` de confiance uniquement ; ne pas exécuter de code venu de sessions tierces. La CLI locale n'installe rien et n'effectue aucune recherche de structures.

## Trois situations d'exécution

### A. Accès au dépôt uniquement

L'agent peut lire le dépôt et créer/modifier les fichiers Python, manifestes et documents sur une branche/PR. Il **ne peut pas** certifier un rendu, un MP4, l'installation de Manimble ou l'insertion réelle d'une icône s'il n'a pas un environnement adapté. Il conserve des commandes de reproduction et une liste de tests locaux.

### B. Terminal Python/FFmpeg sans application Manimble

L'agent vérifie la présence effective de Python, Manim/Manim Slides, BioCartoon CLI, FFmpeg et des dépendances. Installation dans un environnement isolé uniquement si autorisée. Il peut tester syntaxe et CLI, générer des SVG/PNG et encoder GIF/MP4 lorsque les médias existent ; il n'affirme pas une édition canvas Manimble.

### C. Manimble ouvert sur macOS

- L'application travaille dans **`MANIMBLE_DECK`**, copie temporaire. Ne pas éditer `MANIMBLE_ORIGINAL_DECK` en parallèle ; utiliser **File → Save to Original** puis vérifier Git.
- **Attention** : certains sous-dossiers du deck dans la copie peuvent être des *liens* vers les sources originales ; les modifier peut contourner Save/Revert. Éviter les mutations dans ces liens sans contrôle.
- L'agent rédige/modifie `slides.py`, `common.py`, `order.txt`, ressources et notes. Manimble inspecte et rend les diapositives ; ne pas lancer des rendus parallèles `manim` depuis le terminal intégré.
- Préserver les commentaires `# manimble`, noms de classes et organisation des lignes lorsque l'on souhaite garder les objets éditables depuis le canvas.
- Export de la diapositive animée en **MP4** ; les animations ne sont pas exportées comme animations natives PPTX. Enregistrer le code source et vérifier visuellement la lecture finale.

## Livrables attendus

- `deck/*.py`, `order.txt`, `manim.cfg`, assets utilisés et leurs chemins relatifs ;
- storyboard et sources scientifiques, distinctions `DATA / MODEL / ILLUSTRATION` ;
- manifeste des icônes BioCartoon (ID, licence, auteur, crédit, hash et URL amont) et revue de leur pertinence ;
- `*.mp4` pour animation, `*.gif` seulement pour besoin spécifié, PNG/SVG pour statique ;
- mention explicite des tests réellement exécutés, limites, versions vérifiées et points restant à valider.

## Commande d'acquisition locale

La commande `scifig` est fournie par **ce dépôt** sous la distribution `viz-bio-cell-mol-tools`. Elle **n'est pas** la CLI du dépôt `scientific-figures`, même si elle partage ce nom d'exécutable à la demande. **Installer dans un venv isolé** ou utiliser l'alias `vizbio` pour éviter toute collision :

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .
biocartoon search "ribosome" --icons
scifig assets biocartoon-acquire BA001505
# Alias sans collision : vizbio assets biocartoon-acquire BA001505
```

La CLI `biocartoon` officielle doit déjà être installée/accessible. Sa propre installation n'est pas effectuée par le projet. Sans accès local, ne pas simuler une acquisition.

**Les projets restent indépendants de l'agent.** Les fichiers `CLAUDE.md` et `GEMINI.md` au besoin ne sont que des pointeurs vers les règles canoniques, et ne doivent jamais devenir une seconde source divergente.
