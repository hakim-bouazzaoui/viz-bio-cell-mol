# Visuels Animations BioCell/Genet

Création de supports pédagogiques scientifiques statiques et animés avec Blender, Molecular Nodes, CellBlender/MCell, Geometry Nodes et GPT-6 Astra via Codex + MCP.

**Statut :** bibliothèque de composants en construction

**Baseline vérifiée :** 2026-09-23

**Usage :** enseignement en biologie cellulaire, génomique, génétique, protéomique, biologie structurale et oncologie moléculaire.

## Périmètre élargi : plusieurs types de projets visuels

Le dépôt conserve sa spécialisation initiale en **biologie cellulaire/moléculaire et animation scientifique**, mais peut aussi servir à cadrer des visualisations pour le travail (figures, infographies, schémas, supports de communication, présentation) et pour des **projets personnels ou loisirs créatifs** (illustrations, affiches, animations, compositions). Il ne faut pas traiter toute demande comme une scène biologique ou 3D.

**Choisir l'outil selon la tâche**, en préservant les workflows Blender déjà validés. Pour les figures statistiques ou multipanneaux de publication, travailler de préférence avec le dépôt complémentaire [`scientific-figures`](https://github.com/hakim-bouazzaoui/scientific-figures) plutôt que d'en dupliquer le moteur. Pour les autres médias, sélectionner la méthode minimale suffisante (2D, vectoriel, 3D, animation, interactif).

**Nouvelle ressource optionnelle :** le [catalogue BioTender « Visualization »](https://github.com/BioTender-max/awesome-bio-agent-skills#visualization). Consulter [`docs/OPTIONAL_VISUALIZATION_SKILLS.md`](docs/OPTIONAL_VISUALIZATION_SKILLS.md) pour les familles de skills pertinentes, les critères de sélection par projet, les restrictions de sécurité/licence et leur articulation avec les outils existants. Il ne s'agit **ni d'une dépendance obligatoire, ni d'un catalogue à installer en bloc**.

## Animation 2D et présentations : Manimble + BioCartoon

Pour les **animations pédagogiques de diapositives** (génétique, biologie cellulaire, mécanismes moléculaires, voies de signalisation), utiliser **[Manimble](https://pachterlab.github.io/Manimble/)** avec **[BioCartoon](https://biocartoon.com/)** lorsqu'une composition 2D séquentielle est plus adaptée qu'une scène Blender. Manimble utilise Manim et Manim Slides, peut être piloté par Codex/Claude Code et contient déjà un panneau de recherche BioCartoon.

- **Guide détaillé et limites** : [`docs/MANIMBLE_BIOCARTOON_WORKFLOW.md`](docs/MANIMBLE_BIOCARTOON_WORKFLOW.md) — architecture réelle, intégration, licences par icône, installation macOS, export MP4/PPTX, QC.
- **Démonstrateur source à tester sur Mac** : [`examples/manimble_biocartoon/`](examples/manimble_biocartoon/) — deck Python 16:9 avec animations simples et modèle de provenance.
- **PowerPoint** : exporter les animations Manimble en **MP4** pour les intégrer aux slides ; une exportation PPTX seule ne conserve pas leur mouvement.
- **Statut** : ressources documentées et exemple source ajouté, **pas de test de rendu local** ni d'installation effectuée dans cette opération.

Blender/Molecular Nodes/MCell restent les outils des représentations 3D et simulations ; `scientific-figures` reste prioritaire pour les figures quantitatives de publication. Choisir la méthode selon le besoin, sans imposer la 3D.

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

| Composant | Rôle |
|---|---|
| Blender 5.1+ | Modélisation 3D, animation, caméra, matériaux, éclairage, compositing, rendu |
| Manimble (optionnel, 2D/slides) | Animation de diapositives Manim/Manim Slides et édition Python/canvas sur macOS |\n| BioCartoon (optionnel) | Recherche et insertion d'illustrations scientifiques avec licences et crédits par asset |\n| Blender MCP Server | Interface entre Codex/Astra et Blender ; accès contrôlé à Blender et à son API Python `bpy` |
| GPT-6 Astra via Codex | Orchestration : transforme un storyboard en opérations Blender, inspecte et modifie les scènes, automatise les variantes |
| Molecular Nodes | Import et représentation de structures moléculaires, PDB/mmCIF, trajectoires MD, cartes de densité et autres données structurales |
| VMD → Blender | Voie optionnelle pour préparer dans VMD une structure PDB ou une trajectoire, puis importer la géométrie dans Blender pour la styliser et l'animer |
| Geometry Nodes | Composants procéduraux réutilisables : membranes, chromatine, chromosomes, organites, marqueurs, réseaux |
| MCell + CellBlender | Simulation spatiale stochastique de diffusion et de réactions dans des environnements cellulaires |
| Sources scientifiques | RCSB PDB, AlphaFold DB, UniProt et autres ressources validées selon le besoin |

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

## Workflow

```text
Question pédagogique
        ↓
Objectifs d'apprentissage
        ↓
Storyboard scientifique
        ↓
Choix de la représentation minimale suffisante
2D / orthographique / 3D statique / animation / simulation
        ↓
Classification DATA / MODEL / ILLUSTRATION
        ↓
Sources scientifiques + composants validés
        ↓
Construction Blender
 ├── Molecular Nodes
 ├── Geometry Nodes
 └── CellBlender/MCell si simulation nécessaire
        ↓
Astra/Codex + MCP pour l'orchestration et l'automatisation
        ↓
Validation scientifique
        ↓
Validation visuelle et pédagogique
        ↓
Exports
 ├── PNG transparent
 ├── image 16:9
 ├── MP4
 ├── WebM
 └── séquences d'images
```

## Documents du projet

- [`docs/INSTALLATION_BASELINE.md`](docs/INSTALLATION_BASELINE.md) — versions et compatibilités vérifiées.
- [`docs/HARDWARE_PROFILE_M2_8GB.md`](docs/HARDWARE_PROFILE_M2_8GB.md) — recommandations pour le MacBook Air M2 / 8 Go.
- [`docs/ARCHITECTURE_AND_WORKFLOW.md`](docs/ARCHITECTURE_AND_WORKFLOW.md) — architecture détaillée et workflows.
- [`docs/SCIENTIFIC_VISUALIZATION_RULES.md`](docs/SCIENTIFIC_VISUALIZATION_RULES.md) — règles de fidélité scientifique.
- [`docs/VISUAL_COMMUNICATION_STYLE.md`](docs/VISUAL_COMMUNICATION_STYLE.md) — règles de sobriété, hiérarchie visuelle et usage des effets.
- [`docs/ASSET_LIBRARY_SPEC.md`](docs/ASSET_LIBRARY_SPEC.md) — spécification de la bibliothèque de composants.
- [`assets/COMPOSANTS.md`](assets/COMPOSANTS.md) — index des composants Blender, de leur version et de leur statut de validation.
- [`docs/BLENDER_SCIENTIFIC_ILLUSTRATION_METHODS.md`](docs/BLENDER_SCIENTIFIC_ILLUSTRATION_METHODS.md) — méthodes vérifiées pour membranes, organites et protéines.
- [`docs/PROMPT_LIBRARY.md`](docs/PROMPT_LIBRARY.md) — prompts de travail pour Astra/Codex.
- [`docs/REVIEW_CHECKLIST.md`](docs/REVIEW_CHECKLIST.md) — contrôle avant export/publication.
- [`docs/RESOURCES.md`](docs/RESOURCES.md) — ressources officielles et scientifiques.
- [`docs/MANIMBLE_BIOCARTOON_WORKFLOW.md`](docs/MANIMBLE_BIOCARTOON_WORKFLOW.md) — création de diapositives animées 2D, insertion d'icônes scientifiques et export pour PowerPoint.\n- [`docs/OPTIONAL_VISUALIZATION_SKILLS.md`](docs/OPTIONAL_VISUALIZATION_SKILLS.md) — compétences de visualisation externes optionnelles, utilisables au cas par cas selon projet professionnel, scientifique ou personnel.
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
