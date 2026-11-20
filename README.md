# Visuels Animations BioCell/Genet

Création de figures, animations et présentations scientifiques reproductibles **en Python**, avec **Manimble / Manim Slides en priorité**, la bibliothèque d'illustrations BioCartoon et des moteurs spécialisés (Blender, Molecular Nodes, MCell) seulement lorsque nécessaires. Compatible avec ChatGPT, Claude, Claude Code, Hermes, Codex et tout agent capable de travailler sur Git.

**Statut :** bibliothèque de composants en construction

**Baseline vérifiée :** 2026-09-23

**Usage :** enseignement en biologie cellulaire, génomique, génétique, protéomique, biologie structurale et oncologie moléculaire.

## Périmètre élargi : plusieurs types de projets visuels

Le dépôt conserve sa spécialisation initiale en **biologie cellulaire/moléculaire et animation scientifique**, mais peut aussi servir à cadrer des visualisations pour le travail (figures, infographies, schémas, supports de communication, présentation) et pour des **projets personnels ou loisirs créatifs** (illustrations, affiches, animations, compositions). Il ne faut pas traiter toute demande comme une scène biologique ou 3D.

**Choisir l'outil selon la tâche**, en préservant les workflows Blender déjà validés. Pour les figures statistiques ou multipanneaux de publication, travailler de préférence avec le dépôt complémentaire [`scientific-figures`](https://github.com/hakim-bouazzaoui/scientific-figures) plutôt que d'en dupliquer le moteur. Pour les autres médias, sélectionner la méthode minimale suffisante (2D, vectoriel, 3D, animation, interactif).

**Nouveau parcours moléculaire :** [mol-blender](https://github.com/magnusbauer/mol_blender) devient la voie privilégiée pour rendre une **structure réelle** de protéine, ADN, ARN, ligand ou complexe à partir de PDB/mmCIF. Il s'utilise dans un environnement Blender/Molecular Nodes **isolé**, via sa CLI officielle, éventuellement avec `vizbio molecules render` pour une vérification locale. Les modèles schématiques de séquence, double hélice, protéine générique et organites restent faits simplement avec Manimble ou Geometry Nodes, comme avant. Voir [le guide et les limites](docs/MOLECULAR_RENDERING.md). Aucune migration destructrice.

**Nouvelle ressource optionnelle :** le [catalogue BioTender « Visualization »](https://github.com/BioTender-max/awesome-bio-agent-skills#visualization). Consulter [`docs/OPTIONAL_VISUALIZATION_SKILLS.md`](docs/OPTIONAL_VISUALIZATION_SKILLS.md) pour les familles de skills pertinentes, les critères de sélection par projet, les restrictions de sécurité/licence et leur articulation avec les outils existants. Il ne s'agit **ni d'une dépendance obligatoire, ni d'un catalogue à installer en bloc**.

## Priorité : Manimble + BioCartoon — animation et slides en Python

**Manimble est le premier choix du projet** pour les animations pédagogiques, cours scientifiques, présentations, schémas biologiques séquentiels et supports PowerPoint. La source reste **un deck Manim Slides en Python** : objets, textes, styles, étapes et animations sont modifiables par n'importe quel agent LLM. Pour les figures statiques, privilégier les SVG/PNG existants. Blender/Molecular Nodes/MCell restent spécialisés pour la 3D et les simulations réelles, sans obligation de passer par leur MCP.

**Récupérer les illustrations déjà disponibles en priorité** : Manimble intègre BioCartoon. Son sélecteur appelle `biocartoon search` et `biocartoon fetch` ; il conserve le **SVG uniquement lorsque son rendu correspond à la référence**, sinon utilise le **PNG**. Les crédits sont associés aux fichiers. Le dépôt ne réimplémente pas ce moteur de recherche.

**Acquisition traçable** : choisir un ID via `biocartoon search` ou le panneau Manimble, puis `scifig assets biocartoon-acquire <ID>` (alias `vizbio`). Cette commande **appartient à ce dépôt**, et non à `scientific-figures`. Elle utilise la CLI officielle et enregistre le crédit, l'auteur, la licence, la provenance, la date et les hashes SHA-256 dans `.vizbio/assets/biocartoon/manifest.json`. Le SVG récupéré reste à valider visuellement dans Manimble.

**Livrables** : MP4 par défaut pour les animations, GIF dérivé du MP4 selon le besoin, SVG/PNG pour les figures statiques, PPTX/PDF pour les diapositives. Une exportation PPTX seule ne conserve pas les mouvements Manim.

**Règles communes pour ChatGPT, Claude, Claude Code, Hermes ou tout autre agent** : [`AGENTS.md`](AGENTS.md), [`docs/AGENT_WORKFLOW.md`](docs/AGENT_WORKFLOW.md), [`docs/MANIMBLE_PRODUCTION_PLAYBOOK.md`](docs/MANIMBLE_PRODUCTION_PLAYBOOK.md), [`docs/MANIMBLE_BIOCARTOON_WORKFLOW.md`](docs/MANIMBLE_BIOCARTOON_WORKFLOW.md). Exemple : [`examples/manimble_biocartoon/`](examples/manimble_biocartoon/).

**État de validation** : acquisition et tests hors réseau ajoutés ; fonctionnement et rendus sur le Mac M2/8 Go non vérifiés.

## Objectif

Construire une bibliothèque de scènes, composants et workflows réutilisables permettant d'expliquer visuellement :

- des processus cellulaires ;
- des fonctions moléculaires ;
- des protéines et complexes ;
- l'organisation de l'ADN, de la chromatine et des chromosomes ;
- des mutations/variants et leurs conséquences ;
- des voies de signalisation ;
- des mécanismes pathologiques et oncogéniques ;
- des phénomènes de diffusion et de réaction dans des géométries cellulaires.

Le projet privilégie la **fidélité scientifique**, la **clarté pédagogique**, la **réutilisabilité** et la **traçabilité**. L'IA assiste la production ; elle ne remplace pas la validation scientifique.

## Rendu moléculaire avec provenance

Le routage est explicite : **coordonnées scientifiques vérifiées → mol-blender** ; **concept simple sans coordonnées → Manimble ou anciens générateurs Blender/Geometry Nodes**. Aucune protéine atomique n'est inventée par défaut.

```bash
vizbio molecules doctor --mol-blender-bin /chemin/vers/mol-blender
mkdir -p renders/molecules
vizbio molecules render une-structure-publique.cif -o renders/molecules/proteine.png --rough \
  --preset mint_sky_assembly --save-blend --mol-blender-bin /chemin/vers/mol-blender
```

Le fichier source `.cif` doit exister et le moteur tiers doit avoir été installé séparément et vérifié. Chaque rendu doit conserver le dossier amont `NAME.render/`, son manifeste, ses versions et les choix de sélection. **La CI ne réalise aucun rendu Blender réel**. Voir [le guide mol-blender](docs/MOLECULAR_RENDERING.md).

## Trouver les fichiers Blender et les PNG

- Ouvrir [`assets/COMPOSANTS.md`](assets/COMPOSANTS.md) pour voir tous les composants publiés.
- Les `.blend` validés sont dans [`assets/cell_components/`](assets/cell_components/) et [`assets/geometry_nodes/`](assets/geometry_nodes/).
- Les `.blend` à valider sont dans [`assets/review_ready/`](assets/review_ready/).
- Les PNG 2D sont dans [`assets/previews/2d/`](assets/previews/2d/).
- Les exceptions locales liées aux licences sont dans [`assets/LOCAL_ONLY.md`](assets/LOCAL_ONLY.md).

Les dossiers `projets/.../blender/` et `projets/.../renders/` sont des espaces de travail locaux. Ils ne sont pas la bibliothèque canonique.

## Principe de communication visuelle

Le projet ne cherche pas à rendre chaque scène spectaculaire ou photoréaliste. Il cherche à rendre le mécanisme compréhensible.

La 3D, l'animation, les mouvements de caméra, les matériaux, la lumière, les halos, les particules et la profondeur de champ ne sont utilisés que lorsqu'ils apportent une information ou améliorent clairement la lecture. Si une vue 2D, orthographique, un plan fixe, un label ou un changement de couleur suffit, cette solution est préférée.

Un effet visuel ne doit jamais créer une conclusion biologique non voulue. Une trajectoire inventée ne doit pas ressembler à une simulation, un halo ne doit pas suggérer une activation ou une émission physique non démontrée, et le photoréalisme ne doit pas être confondu avec la précision scientifique.

Voir [`docs/VISUAL_COMMUNICATION_STYLE.md`](docs/VISUAL_COMMUNICATION_STYLE.md).

## Stack principale

| Outil | Usage |
|---|---|
| **Manimble + Manim + Manim Slides (prioritaire)** | Slides en Python, animation 2D, builds, code éditable et MP4 |
| **BioCartoon officiel (prioritaire)** | Recherche et insertion d'icônes scientifiques avec licences/crédits |
| **`scifig` local / `vizbio` (acquisition)** | Download ciblé par ID, vérification et manifestes SHA-256, sans recherche réimplémentée |
| **Tout agent LLM disposant du dépôt** | ChatGPT, Claude, Claude Code, Hermes, Codex, autres : mêmes sources et instructions Git |
| Blender 5.1+ / Blender MCP (spécialisé) | 3D réelle, scènes, caméra et rendu ; MCP optionnel |
| **mol-blender (optionnel, privilégié pour structures réelles)** | Rendus de protéines, ADN, ARN et complexes PDB/mmCIF, presets, PNG/MP4, manifeste et scène Blender éditable |
| Molecular Nodes / VMD | Import avancé, composition de scènes et véritables trajectoires moléculaires |
| Geometry Nodes | Composants 3D procéduraux |
| MCell / CellBlender | Simulations spatiales de réactions-diffusion |
| `scientific-figures` (dépôt distinct) | Figures quantitatives de publication ; non modifié |

## Machine de développement initiale

**MacBook Air Apple M2, 8 Go de mémoire unifiée.** Cette machine est suffisante pour construire le workflow et produire des supports pédagogiques légers à intermédiaires. Le projet adopte donc une stratégie adaptée :

- **EEVEE comme moteur de rendu par défaut** pour le travail interactif, les figures et la majorité des animations ;
- **Cycles comme option** pour certaines images finales lorsque son gain visuel est utile ;
- limitation du nombre d'atomes/instances visibles simultanément ;
- usage des représentations cartoon/surface plutôt que atomistiques complètes pour les grosses structures ;
- textures raisonnables et géométrie procédurale optimisée ;
- rendu par séquences d'images pour les animations longues ;
- possibilité de déporter plus tard les rendus lourds sans changer les scènes sources.

Voir [`docs/HARDWARE_PROFILE_M2_8GB.md`](docs/HARDWARE_PROFILE_M2_8GB.md).

## Trois catégories obligatoires

Tout élément important d'une scène doit pouvoir être rattaché à l'une des catégories suivantes :

- **DATA** : dérivé directement d'une donnée ou simulation scientifique identifiable.
- **MODEL** : représentation simplifiée, conçue pour l'enseignement, mais scientifiquement cohérente.
- **ILLUSTRATION** : élément narratif ou graphique : flèche, halo, transition, zoom, accentuation, déplacement pédagogique.

Une animation ne doit jamais laisser croire qu'un mouvement de type `ILLUSTRATION` est le résultat d'une simulation physique.

## Workflow par défaut

```text
Objectif pédagogique et sources scientifiques
        ↓
Storyboard et classification DATA/MODEL/ILLUSTRATION
        ↓
Rechercher des illustrations existantes (BioCartoon + assets validés)
        ↓
Acquérir les IDs sélectionnés, conserver crédits, licences et hashes
        ↓
Manimble / Manim Slides : classes Python, animations, builds
        ↓
ChatGPT / Claude / Hermes / Codex / tout agent modifie le même code
        ↓
Revue scientifique et contrôle visuel (3D/simulation si nécessaire)
        ↓
Conserver les sources puis exporter MP4, GIF si utile, PNG/SVG/PDF/PPTX
```

Les scènes Blender validées restent disponibles pour les parties réellement 3D.

## Documents du projet

- [`docs/INSTALLATION_BASELINE.md`](docs/INSTALLATION_BASELINE.md) — versions et compatibilités vérifiées.
- [`docs/HARDWARE_PROFILE_M2_8GB.md`](docs/HARDWARE_PROFILE_M2_8GB.md) — recommandations pour le MacBook Air M2 / 8 Go.
- [`docs/AGENT_WORKFLOW.md`](docs/AGENT_WORKFLOW.md) — protocole portable pour tout agent.
- [`docs/MANIMBLE_PRODUCTION_PLAYBOOK.md`](docs/MANIMBLE_PRODUCTION_PLAYBOOK.md) — workflow principal Python/Manimble/BioCartoon, MP4 et GIF.
- [`docs/ARCHITECTURE_AND_WORKFLOW.md`](docs/ARCHITECTURE_AND_WORKFLOW.md) — architecture détaillée et workflows.
- [`docs/SCIENTIFIC_VISUALIZATION_RULES.md`](docs/SCIENTIFIC_VISUALIZATION_RULES.md) — règles de fidélité scientifique.
- [`docs/VISUAL_COMMUNICATION_STYLE.md`](docs/VISUAL_COMMUNICATION_STYLE.md) — règles de sobriété, hiérarchie visuelle et usage des effets.
- [`docs/ASSET_LIBRARY_SPEC.md`](docs/ASSET_LIBRARY_SPEC.md) — spécification de la bibliothèque de composants.
- [`assets/COMPOSANTS.md`](assets/COMPOSANTS.md) — index des composants Blender, de leur version et de leur statut de validation.
- [`docs/BLENDER_SCIENTIFIC_ILLUSTRATION_METHODS.md`](docs/BLENDER_SCIENTIFIC_ILLUSTRATION_METHODS.md) — méthodes vérifiées pour membranes, organites et protéines.
- [`docs/PROMPT_LIBRARY.md`](docs/PROMPT_LIBRARY.md) — prompts de travail pour Astra/Codex.
- [`docs/REVIEW_CHECKLIST.md`](docs/REVIEW_CHECKLIST.md) — contrôle avant export/publication.
- [`docs/RESOURCES.md`](docs/RESOURCES.md) — ressources officielles et scientifiques.
- [`docs/MANIMBLE_BIOCARTOON_WORKFLOW.md`](docs/MANIMBLE_BIOCARTOON_WORKFLOW.md) — création de diapositives animées 2D, insertion d'icônes scientifiques et export pour PowerPoint.
- [`docs/OPTIONAL_VISUALIZATION_SKILLS.md`](docs/OPTIONAL_VISUALIZATION_SKILLS.md) — compétences de visualisation externes optionnelles, utilisables au cas par cas selon projet professionnel, scientifique ou personnel.
- [`docs/DECISIONS.md`](docs/DECISIONS.md) — journal daté des décisions et des choix encore ouverts.
- [`docs/ROADMAP.md`](docs/ROADMAP.md) — séquence de mise en place et premiers démonstrateurs.
- [`AGENTS.md`](AGENTS.md) — règles de fonctionnement pour Codex/Astra.

## Exemples pédagogiques visés

### Génétique : variant codant

```text
chromosome → gène → exon → codon → variant → protéine → domaine → conséquence fonctionnelle
```

### Biologie cellulaire : signalisation

```text
ligand → récepteur → effecteurs → noyau → réponse cellulaire
```

### Protéomique / structure

```text
séquence → domaine → structure 3D → interface → résidu → conséquence documentée
```

### Réaction-diffusion

```text
géométrie cellulaire → espèces → diffusion → réactions → simulation MCell → visualisation Blender
```

## Sécurité

Le Blender MCP Server peut permettre l'exécution de code généré par le modèle dans Blender. L'environnement de production pédagogique doit donc être isolé des données sensibles.

**Interdit dans cet environnement :**

- données patient identifiables ;
- identifiants ou secrets ;
- montages réseau cliniques contenant des données sensibles ;
- répertoires de production médicale accessibles sans nécessité.

Voir `AGENTS.md` et `docs/SCIENTIFIC_VISUALIZATION_RULES.md`.

## Principe de reproductibilité

Un rendu final n'est pas l'unité scientifique principale du projet. Il doit, autant que possible, être reproductible à partir de :

1. la scène `.blend` ou du script source ;
2. la version des outils ;
3. un manifeste des données scientifiques utilisées ;
4. les paramètres essentiels ;
5. la validation scientifique documentée.

Les gros fichiers de rendu et trajectoires ne doivent pas être commités par défaut.
