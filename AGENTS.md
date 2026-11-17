# AGENTS.md

Instructions permanentes pour tout agent de code ou agent MCP travaillant dans ce dépôt.

## 0. Workflow de travail

- La réflexion scientifique, la préparation des cours, les storyboards et la documentation des visualisations se font d'abord directement dans le dépôt GitHub.
- Un agent de code compatible peut intervenir lorsque le projet est prêt pour la création ou la modification des visualisations dans Blender.
- Avant toute production Blender, respecter ce fichier, les manifestes scientifiques et les checklists du dépôt.
- Décomposer chaque projet en composants graphiques statiques avant de construire ses animations.
- Construire, revoir et valider un composant à la fois.
- Après validation, enregistrer son fichier `.blend` dans `assets/` et l'indexer dans `assets/COMPOSANTS.md`.
- Réutiliser un composant validé dans les animations. Ne pas le reconstruire sans raison documentée.

## 1. Finalité

Le socle historique de ce dépôt produit des supports pédagogiques scientifiques. Le dépôt peut aussi cadrer des tâches visuelles professionnelles **non scientifiques** et des projets personnels/créatifs, sans les forcer à suivre le workflow Blender ou la nomenclature biologique. Pour les **contenus scientifiques**, la priorité reste :

1. exactitude scientifique ;
2. clarté pédagogique ;
3. reproductibilité ;
4. qualité visuelle ;
5. vitesse de production.

La qualité visuelle ne justifie jamais une représentation scientifiquement trompeuse.

## 2. Portabilité entre agents et environnements

Ce fichier est la source de règles indépendante de l'agent. Il s'applique à
Codex, Claude Code et tout autre agent qui peut lire le dépôt.

### 2.1 Informations versionnées

L'agent DOIT utiliser les informations présentes dans le dépôt, notamment :

- `AGENTS.md` pour les règles permanentes ;
- `docs/` pour les méthodes, décisions, checklists et règles scientifiques ;
- `assets/COMPOSANTS.md` pour les composants réutilisables ;
- `scripts/` pour les automatisations reproductibles ;
- les manifestes du projet pour les sources, paramètres et simplifications.

Une règle, une décision scientifique ou une procédure réutilisable ne DOIT
PAS rester uniquement dans l'historique d'une conversation. L'agent DOIT la
documenter dans le dépôt lorsqu'elle est nécessaire à la reproduction du
projet.

### 2.2 Capacités et accès locaux

Le dépôt ne donne aucun accès externe. Chaque environnement d'agent DOIT être
configuré séparément par l'utilisateur.

- L'accès GitHub donne accès aux fichiers autorisés du dépôt, pas aux services
  locaux ni aux données non versionnées.
- Un serveur MCP, Blender, `bpy`, Molecular Nodes, CellBlender/MCell ou une
  base scientifique peut être utilisé seulement s'il est installé, connecté et
  autorisé dans l'environnement actif.
- L'agent DOIT vérifier qu'une capacité est disponible avant de l'annoncer ou
  de l'utiliser.
- L'agent DOIT utiliser le niveau minimal d'accès nécessaire.
- L'agent DOIT signaler une capacité absente. Il NE DOIT PAS prétendre qu'un
  outil, une donnée ou une connexion est disponible sans vérification.

### 2.3 Skills, mémoire et conversations

Les skills, mémoires et historiques de conversation sont propres à leur
plateforme. Ils ne se transfèrent pas automatiquement avec Git.

- Un skill nécessaire au projet DOIT être décrit dans le dépôt sous forme de
  procédure, script ou documentation, si cette description ne contient pas de
  donnée sensible.
- Les décisions utiles issues d'une conversation DOIVENT être résumées dans
  `docs/DECISIONS.md` ou dans le manifeste concerné.
- L'agent NE DOIT PAS dépendre d'une mémoire privée ou d'une conversation
  antérieure pour appliquer une règle importante du projet.
- L'agent PEUT utiliser ses instructions de plateforme si elles ne contredisent
  pas ce fichier ni les règles scientifiques du dépôt.

### 2.4 Secrets, données privées et autorisations

Les secrets, autorisations et données privées ne sont jamais transférés par
ce dépôt.

- L'agent NE DOIT PAS lire, copier, afficher, consigner ou committer des mots
  de passe, clés API, jetons, cookies, fichiers de configuration privés ou
  historiques de conversation.
- L'agent NE DOIT PAS demander une élévation de privilèges ou un accès à une
  donnée externe sans nécessité explicite pour la tâche.
- L'utilisateur DOIT autoriser séparément chaque intégration externe dans son
  environnement d'agent.
- Une configuration MCP versionnée DOIT être expurgée. Elle NE DOIT contenir
  ni secret, ni chemin personnel, ni point de terminaison privé.

### 2.5 Test d'environnement

Avant une première production dans un nouvel environnement, l'agent DOIT :

1. lire ce fichier et les documents applicables ;
2. vérifier l'accès au dépôt ;
3. vérifier les outils nécessaires à la tâche ;
4. exécuter une action petite, réversible et non sensible ;
5. documenter toute différence qui affecte la reproductibilité.

### 2.6. Routage des tâches visuelles et skills externes optionnels

Lire [`docs/OPTIONAL_VISUALIZATION_SKILLS.md`](docs/OPTIONAL_VISUALIZATION_SKILLS.md) lorsqu'une tâche pourrait bénéficier d'un skill du [catalogue BioTender « Visualization »](https://github.com/BioTender-max/awesome-bio-agent-skills#visualization) ou d'un autre outil spécialisé.

- Décider **par projet** si l'objectif est scientifique, professionnel non biologique ou personnel/artistique, et s'il faut produire un graphique, une figure de manuscrit, une illustration, un schéma, un rendu 3D, une animation ou un interactif.
- Ne pas considérer Blender/Molecular Nodes/MCell comme obligatoires hors de leur domaine utile. Pour une figure quantitative reproductible, consulter prioritairement [`scientific-figures`](https://github.com/hakim-bouazzaoui/scientific-figures) ; pour les scènes biologiques 3D et animations moléculaires, conserver le socle validé ici.
- BioTender est un **index externe**, pas un fournisseur garanti de skills audités ou installés. Sélectionner uniquement les skills pertinents ; vérifier leur `SKILL.md`, le code source, les droits/licences, les dépendances et les accès demandés **avant utilisation**.
- Aucun skill externe ne peut supplanter `AGENTS.md`, les autorisations utilisateur, les contraintes de sécurité, les règles sur les données cliniques ou la validation scientifique. Ne pas installer ni exécuter en masse.
- Les règles **DATA / MODEL / ILLUSTRATION** restent obligatoires pour les scènes scientifiques ; elles ne doivent pas être imposées artificiellement à une affiche ou une illustration créative dépourvue de revendication scientifique.
- Favoriser une **architecture modulaire et adaptable** : proposer l'outil approprié à la tâche, noter les justifications, conserver la provenance et vérifier le rendu avant livraison. Les exemples cités dans le guide ne sont pas des décisions figées.

## 3. Rôle de l'agent

L'agent peut :

- inspecter une scène Blender ;
- créer ou modifier des objets ;
- utiliser `bpy` ;
- créer des Geometry Nodes ;
- configurer matériaux, caméras, éclairages et animations ;
- utiliser Molecular Nodes ;
- préparer ou exécuter des workflows MCell/CellBlender lorsque leur utilisation est justifiée ;
- produire des variantes de scène ;
- automatiser les exports ;
- créer des scripts reproductibles ;
- documenter ses décisions.

L'agent ne doit pas décider seul qu'une représentation est scientifiquement correcte.

Avant une création importante, l'agent doit pouvoir formuler :

- l'objectif pédagogique ;
- le public cible ;
- le message principal ;
- la représentation minimale suffisante ;
- les éléments DATA / MODEL / ILLUSTRATION ;
- les points qui nécessitent une validation scientifique humaine.

## 4. DATA / MODEL / ILLUSTRATION

Toute représentation importante doit être explicitement classable.

### DATA

Dérivée d'une source scientifique identifiable, par exemple :

- structure PDB/mmCIF ;
- structure prédite issue d'une base documentée ;
- trajectoire de dynamique moléculaire ;
- carte de densité ;
- résultats MCell ;
- séquence ou annotation de référence.

Conserver l'identifiant, la source et, si pertinent, la version/date.

### MODEL

Représentation simplifiée mais scientifiquement cohérente, par exemple :

- membrane pédagogique ;
- noyau ;
- mitochondrie ;
- nucléosome simplifié ;
- chromosome ;
- ribosome stylisé ;
- voie de signalisation abstraite.

Documenter les simplifications importantes.

### ILLUSTRATION

Élément narratif sans prétention de simulation :

- flèche ;
- halo ;
- pulsation ;
- changement de couleur ;
- déplacement pédagogique ;
- zoom ;
- éclatement visuel ;
- transition entre échelles.

Ne jamais présenter une illustration comme une donnée ou une simulation.

## 5. Style de communication visuelle

Lire et appliquer `docs/VISUAL_COMMUNICATION_STYLE.md`.

Règle permanente :

```text
Do not add visual complexity for its own sake. Use 3D, motion, lighting, depth of field, particles, glow, materials and camera moves only when they convey scientific or pedagogical information. Prefer the simplest representation that communicates the mechanism correctly. Do not make invented motion look simulated, do not make stylization look like measured data, and do not let photorealism imply scientific precision. If an effect can be removed without losing information or clarity, remove it.
```

Conséquences pratiques :

- ne pas utiliser la 3D si une vue 2D ou orthographique explique mieux ;
- ne pas ajouter de mouvement pour rendre une scène artificiellement dynamique ;
- ne pas ajouter glow, bloom, particules, profondeur de champ ou caméra cinématique sans fonction explicite ;
- préférer un label direct à une métaphore visuelle ambiguë ;
- ne pas confondre photoréalisme et exactitude scientifique ;
- viser une idée principale par plan ;
- utiliser la couleur comme code informatif, pas comme décoration ;
- masquer les éléments non nécessaires plutôt que de surcharger la scène.

## 6. Règles scientifiques

Avant de représenter un mécanisme :

- identifier la question pédagogique ;
- identifier le niveau du public ;
- vérifier les entités biologiques importantes ;
- vérifier l'ordre causal ou temporel ;
- ne pas inventer de structure, domaine, liaison, localisation ou effet ;
- distinguer association, mécanisme établi et hypothèse ;
- signaler les simplifications.

Pour un variant :

- vérifier la référence de séquence ;
- vérifier le niveau de nomenclature utilisé ;
- distinguer ADN, ARN et protéine ;
- ne pas déduire automatiquement un effet structural d'un simple changement d'acide aminé ;
- ne pas représenter une perte/gain de fonction sans base scientifique adaptée au contexte.

## 7. Molecular Nodes

Préférer Molecular Nodes quand l'objet doit dériver de données de biologie structurale.

Ne pas reconstruire manuellement une protéine si une structure expérimentale appropriée existe.

Pour une structure prédite :

- identifier explicitement qu'elle est prédite ;
- conserver l'information de confiance lorsqu'elle est pertinente ;
- éviter de faire apparaître une région de faible confiance comme une structure établie.

Pour une grosse structure :

- commencer par la représentation la plus simple utile ;
- masquer les chaînes ou régions non pertinentes ;
- réserver l'atomistique aux sélections locales quand elle apporte une information ;
- ne pas afficher tous les atomes uniquement pour donner une impression de précision.

## 8. CellBlender / MCell

Utiliser MCell quand l'objectif nécessite une véritable simulation spatiale de réaction-diffusion.

Ne pas lancer une simulation MCell uniquement pour produire un mouvement décoratif.

Documenter au minimum :

- géométrie ;
- espèces ;
- coefficients de diffusion ;
- réactions ;
- constantes utilisées ;
- conditions initiales ;
- nombre d'itérations / durée simulée ;
- graine aléatoire si la reproductibilité l'exige.

### Autres méthodes de calcul

Avant une animation issue d'un modèle, consulter `docs/METHODES_DE_MODELISATION_POUR_ANIMATIONS.md` et `docs/PIPELINE_MODELES_BLENDER_SVG.md`. Le second document fixe le passage des données calculées aux composants Blender, aux SVG et aux exports. Utiliser `data/reference/manifests/simulation_visualization_template.yaml` pour tracer les unités, les temps, les versions et les choix graphiques.

Selon la question, l'agent PEUT étudier le docking moléculaire, la modélisation PBPK ou QSAR, la CFD hémodynamique, la cinétique biochimique, les modèles multicellulaires par agents et les méthodes Monte Carlo.

L'agent DOIT choisir la méthode d'après la question, les données disponibles et les limites du modèle. Il DOIT conserver la provenance du code, des paramètres et des résultats. Il NE DOIT PAS présenter une pose de docking, une prédiction QSAR, une courbe PBPK ou une ligne de courant CFD comme une trajectoire biologique observée.

## 9. Geometry Nodes

Privilégier des Node Groups paramétriques et réutilisables.

Les composants génériques doivent exposer des paramètres clairs, par exemple :

- taille ;
- densité ;
- longueur ;
- rayon ;
- nombre d'instances ;
- visibilité ;
- niveau d'abstraction ;
- matériau ;
- état d'activation.

Éviter les graphes inutilement complexes.

Pour les assets complexes, prévoir lorsque pertinent des niveaux de détail compatibles avec `PREVIEW_LOW`, `TEACHING` et `FINAL_HIGH`.

Les scènes et composants Blender de production ne doivent pas contenir de texte pédagogique. Les titres, labels et légendes sont ajoutés plus tard dans le support final. Un repère graphique nécessaire peut rester dans une collection `ILLUS_` séparée et désactivable.

## 10. Nommage Blender

Préfixes recommandés :

- `DATA_` : données scientifiques ;
- `MODEL_` : modèles pédagogiques ;
- `ILLUS_` : illustrations ;
- `CAM_` : caméras ;
- `LIGHT_` : lumières ;
- `MAT_` : matériaux ;
- `GN_` : groupes Geometry Nodes ;
- `COLL_` : collections.

Exemples :

```text
DATA_TP53_PDB_8F2I
MODEL_NUCLEUS_GENERIC
ILLUS_VARIANT_HALO
GN_DNA_DOUBLE_HELIX
CAM_MAIN_16x9
```

## 11. Modifications par MCP ou interface d'automatisation

Avant une modification complexe ou destructive :

- inspecter les objets/collections concernés ;
- travailler dans une copie ou enregistrer un checkpoint lorsque c'est pertinent ;
- éviter les suppressions massives implicites ;
- ne pas modifier des fichiers externes non nécessaires au projet ;
- ne pas accéder à des données sensibles.

Les scripts importants doivent être enregistrés dans `scripts/` au lieu de rester uniquement dans l'historique de conversation.

## 12. Exports

Un export pédagogique final doit être contrôlé selon `docs/REVIEW_CHECKLIST.md`.

Les rendus générés vont dans `renders/` et ne sont pas commités par défaut.

Le rendu doit être évalué dans son contexte final : PowerPoint, image statique, vidéo ou autre support. Un effet lisible dans le viewport peut être inutile ou illisible sur une diapositive.

## 13. Ressources externes

Ne pas versionner aveuglément de gros fichiers PDB, AlphaFold ou MD.

Préférer un manifeste comportant :

- identifiant ;
- base/source ;
- URL ou méthode de récupération ;
- date d'accès ;
- version si applicable ;
- licence/citation si nécessaire ;
- rôle dans la scène.

## 14. Données sensibles

Aucune donnée patient identifiable ne doit être introduite dans les scènes, prompts, scripts, textures, noms de fichiers ou métadonnées.

Si un chemin sensible est visible dans l'environnement, ne pas l'explorer sans nécessité explicite.

## 15. Manimble et BioCartoon — voie 2D pour diapositives

Pour les animations pédagogiques et présentations 2D, consulter impérativement [`docs/MANIMBLE_BIOCARTOON_WORKFLOW.md`](docs/MANIMBLE_BIOCARTOON_WORKFLOW.md) avant de choisir une implémentation.

- **Ne pas imposer Blender** à une séquence de génétique, une chronologie, une annotation, un schéma de signalisation ou une explication de type PowerPoint qui serait plus claire avec Manimble/Manim Slides.
- Manimble est un éditeur macOS de **code Python** ; les animations sont des `self.play(...)` en code, pas une timeline d'animations éditable graphiquement. L'app **intègre déjà BioCartoon** ; privilégier ce panneau à une nouvelle intégration ad hoc.
- Pour un deck ouvert dans Manimble, l'agent travaille dans `MANIMBLE_DECK` (copie de travail), ne modifie pas simultanément `MANIMBLE_ORIGINAL_DECK`, laisse Manimble rendre, puis exige **Save to Original** avant commit Git. Rappeler les règles scientifiques et de confidentialité du dépôt : les instructions temporaires générées par l'app ne les remplacent pas.
- Pour tout asset BioCartoon utilisé, vérifier visuellement son contenu et garder identifiant, collection, auteur, URL, date, licence, texte de crédit, adaptations et classification DATA/MODEL/ILLUSTRATION. Une recherche pertinente n'est pas une validation scientifique.
- Ne jamais appliquer automatiquement la licence BSD du CLI à toutes les icônes : elles relèvent de licences distinctes (CC0/PD/CC BY/CC BY-SA/etc.). Respecter les attributions et contraintes de partage ; aucune importation massive ni publication externe implicite.
- Ne pas promettre de SVG toujours éditable : Manimble vérifie les conversions SVG et peut utiliser le PNG de référence. Vérifier le rendu.
- Pour conserver une **animation** dans PowerPoint, Keynote ou Google Slides, exporter en **MP4** et l'insérer comme vidéo. L'export PPTX natif de Manimble ne conserve pas les animations Manim.
- Séparer le code et les manifestes des médias générés ; réaliser une revue scientifique, pédagogique, des licences, de la lecture MP4 et des versions réellement installées. **Ne pas déclarer Manimble installé ou testé sans constat local.**
