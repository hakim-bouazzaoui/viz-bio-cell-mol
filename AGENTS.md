# AGENTS.md

Instructions permanentes pour tout agent de code ou agent MCP travaillant dans ce dépôt.

## 0. PRIORITÉ OBLIGATOIRE — Manimble + BioCartoon, compatible tout agent

**Avant toute intervention :** lire ce fichier, [`docs/AGENT_WORKFLOW.md`](docs/AGENT_WORKFLOW.md), [`docs/MANIMBLE_PRODUCTION_PLAYBOOK.md`](docs/MANIMBLE_PRODUCTION_PLAYBOOK.md) et les règles scientifiques applicables.

1. **Animation scientifique, cours, diapositive, infographie pédagogique ou schéma 2D : commencer par Manimble / Manim Slides / Python.** Les fichiers `.py`, `order.txt`, `manim.cfg` et assets sont la source de vérité.
2. **Recherche d'illustrations : chercher et réutiliser avant de recréer.** Manimble intègre BioCartoon et appelle `biocartoon search` / `biocartoon fetch`. Ne jamais implémenter un moteur de recherche concurrent.
3. **Acquisition par ID :** la commande locale `scifig assets biocartoon-acquire <ID>` (alias `vizbio`) utilise la CLI officielle, valide les fichiers et écrit crédits, licence, source, date et SHA-256. Elle récupère le PNG de référence et le SVG éventuel ; seul Manimble peut en contrôler ensuite l'équivalence visuelle.
4. **Livraison : MP4 pour animation**, GIF dérivé du MP4 si réellement utile, SVG/PNG pour statique ; l'export PPTX de Manimble ne reproduit pas les animations Manim natives.
5. **Pour les protéines, complexes et ADN/ARN disposant de coordonnées PDB/mmCIF fiables : mol-blender est prioritaire pour les rendus de structure**, via son exécutable officiel isolé (pas de copie du moteur). Molecular Nodes direct, VMD, Blender/Geometry Nodes et MCell restent disponibles pour édition 3D avancée, trajectoires et simulations. **Si l'objectif est un schéma simple sans coordonnées, conserver les générateurs Manimble/Geometry Nodes existants.** Ne pas altérer les composants déjà validés.
6. **Agents sans exception :** ChatGPT, Claude, Claude Code, Codex, Hermes, Gemini et tout autre LLM ayant accès au dépôt appliquent les mêmes instructions versionnées. Aucune mémoire, connexion MCP, installation ou autorisation locale n'est implicite ; documenter ce qui n'a pas réellement été exécuté.

Cette priorité concerne les **nouveaux supports pédagogiques et diaporamas**. Les fichiers `.blend` des projets historiques restent leurs propres sources éditables ; aucune migration destructrice n'est imposée.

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
- Manimble, Manim, BioCartoon CLI, FFmpeg, un serveur MCP, Blender, `bpy`, Molecular Nodes, CellBlender/MCell ou une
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

- créer et modifier un deck Manimble/Manim Slides en Python, avec builds et animations ;
- acquérir des assets BioCartoon sélectionnés via la CLI officielle et conserver leur provenance ;
- exporter MP4 et GIF quand les outils sont réellement disponibles ;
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

## 7. Structures moléculaires — mol-blender et Molecular Nodes

Consulter **[docs/MOLECULAR_RENDERING.md](docs/MOLECULAR_RENDERING.md)** avant de générer protéine, ADN, ARN, ligand, complexe ou interface moléculaire. Pour un rendu fondé sur une structure expérimentale ou prédite adaptée, sélectionner `mol-blender` en premier : CLI amont externe, preset validé, contrôle des chaînes, résidus, ligands et orientation, manifeste source/rendu. Utiliser `vizbio molecules doctor` et `vizbio molecules render` si l'adaptateur local est disponible ; ne jamais confondre les tests hors réseau avec un rendu scientifique réussi. Aucun code tiers ou runtime n'est installé automatiquement.

**Alternative légère permanente :** pour une double hélice illustrative, des codons, des séquences, un récepteur générique ou un modèle cellulaire pédagogique sans coordonnées, garder Manimble, BioCartoon et les composants Geometry Nodes/Blender déjà validés (`MODEL`). Ne pas fabriquer une fausse protéine atomistique pour éviter une erreur de mol-blender. Pour des scènes 3D composées complexes ou de véritables trajectoires MD, utiliser directement Molecular Nodes/VMD/Blender ; les animations de caméra de mol-blender ne sont pas des simulations.

L'outil amont verrouille son propre runtime (Blender 5.0.1 et Molecular Nodes 4.5.10 dans la révision examinée), à maintenir **séparé** de Blender 5.1+ du projet. Il comporte des fichiers sous MIT et GPL-3.0-or-later. Les sessions PSE non fiables sont interdites ; tout modèle prédit doit être déclaré et les incertitudes documentées. Pas d'accès patient identifiable.

### Molecular Nodes — accès direct avancé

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

## 15. Règles techniques Manimble/BioCartoon

- **Manimble est prioritaire pour les slides, figures pédagogiques 2D et animations séquentielles.** Préserver le deck Python comme livrable maître. Les effets sont codés avec `self.play()`, les étapes avec `self.next_slide()`.
- **Tout agent, tout environnement :** lire [`docs/AGENT_WORKFLOW.md`](docs/AGENT_WORKFLOW.md) et [`docs/MANIMBLE_PRODUCTION_PLAYBOOK.md`](docs/MANIMBLE_PRODUCTION_PLAYBOOK.md). Un accès GitHub seul suffit à produire le code, mais pas à déclarer un rendu Mac validé.
- **Dans Manimble** : modifier `MANIMBLE_DECK` (copie), pas `MANIMBLE_ORIGINAL_DECK` simultanément, ne pas lancer de rendu concurrent, vérifier les sous-dossiers éventuellement liés aux sources originales, puis **Save to Original** et `git diff` avant commit.
- **BioCartoon** : le panneau intégré gère la recherche et le téléchargement via la CLI officielle. Le SVG est conservé uniquement si Manimble confirme la fidélité de son rendu ; sinon PNG. Crédit et licence restent attachés aux fichiers, mais doivent aussi être référencés dans les supports diffusés selon leurs conditions.
- **Acquisition externe par ID** : `scifig assets biocartoon-acquire <ID>` est la CLI **de ce dépôt** (alias non conflictuel : `vizbio`) ; elle n'est pas celle du dépôt `scientific-figures`. Utiliser un environnement isolé. Elle ne remplace ni `biocartoon search`, ni les contrôles de fidélité vectorielle de Manimble.
- **Traçabilité et sécurité** : conserver ID, auteur, collection, crédit, licence, URL source, SHA-256, date, état de revue scientifique ; ne pas accepter d'assets actifs ou écraser silencieusement des octets modifiés.
- **Sorties** : MP4 H.264 prioritaire, GIF optionnel depuis MP4, PNG/SVG pour statique. Le PPTX natif conserve des builds comme diapositives mais pas les mouvements Manim.
- **Conformité scientifique** : un pictogramme n'est pas une observation expérimentale ; classifier DATA/MODEL/ILLUSTRATION et revoir toute transformation explicative.

**Ne pas modifier `scientific-figures` pour cette intégration.** Blender/MCell/Molecular Nodes demeurent disponibles et les composants validés ne sont jamais supprimés au titre d'une conversion Manimble.
