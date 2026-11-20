# Journal des décisions

## 2026-11-20 — Rendu moléculaire mol-blender, sans suppression des modèles simples

1. Pour les **protéines, ADN, ARN et complexes ayant des coordonnées adaptées** (PDB/mmCIF), essayer en premier [mol-blender](https://github.com/magnusbauer/mol_blender) : moteur amont PyMOL/Molecular Nodes, presets, PNG/MP4, `.blend` éditable et provenance `NAME.render/manifest.json`.
2. `vizbio molecules doctor` et `vizbio molecules render` appellent **la CLI amont externe**. Pas de fork, duplication du renderer, installation implicite, recherche automatique de structures ni serveur MCP imposé.
3. **Les anciennes voies simples sont maintenues et explicitement recommandées** pour ADN/ARN schématique, codons, protéines génériques et exemples pédagogiques sans structure source : Manimble/BioCartoon, Geometry Nodes, Blender et assets validés restent disponibles. Aucun remplacement destructeur.
4. Molecular Nodes direct et VMD restent les voies nécessaires pour certaines scènes complexes ou trajectoires réelles ; MCell demeure réservé aux phénomènes réaction-diffusion. Les déplacements de caméra de mol-blender ne constituent pas une dynamique biologique.
5. Runtime amont verrouillé Blender 5.0.1 + Molecular Nodes 4.5.10 **isolé** du Blender 5.1+ de ce dépôt. Licences mixtes MIT/GPL, sessions PyMOL PSE de confiance seulement, aucune donnée patient identifiable.
6. CI = tests d'interface simulée et hors réseau ; **rendu réel Mac M2/8 Go non vérifié** jusqu'à exécution de `doctor` et d'un exemple PDB/mmCIF public. Ne pas présenter les mocks comme des résultats scientifiques.
7. Guide canonique : [MOLECULAR_RENDERING.md](MOLECULAR_RENDERING.md).

## 2026-11-17 — Décision prioritaire : Manimble + BioCartoon, indépendante de l'agent

1. **Manimble / Manim Slides / Python devient le moteur par défaut pour les nouveaux cours, figures explicatives, slides et animations 2D.** Le deck Python est le fichier maître ; le MP4 est le format animé prioritaire, le GIF un dérivé occasionnel.
2. **BioCartoon conserve sa recherche officielle** : `biocartoon search` ou le sélecteur de Manimble, qui appelle `search`/`fetch`, compare le rendu du SVG avec le PNG puis conserve le format fidèle ; les informations d'attribution demeurent dans les fichiers.
3. La commande **locale** `scifig assets biocartoon-acquire <ID>` (alias `vizbio`) est ajoutée **dans `viz-bio-cell-mol`, pas dans `scientific-figures`**. Elle exécute le CLI officiel, vérifie formats/risques élémentaires, conserve le PNG de référence, inscrit crédit, licence, auteur et SHA-256 et signale si la fidélité SVG reste à confirmer.
4. **Architecture LLM neutre** : ChatGPT, Claude, Claude Code, Hermes et tout agent respectent les mêmes règles `AGENTS.md` et `docs/AGENT_WORKFLOW.md`, sans dépendance à une mémoire de chat ni à Blender MCP.
5. Blender/Molecular Nodes/MCell restent opérationnels pour la 3D et les simulations. L'ancienne décision de septembre 2026 (« Blender moteur central ») est **supplantée pour les nouveaux cours 2D/slides**, pas pour les composants 3D déjà validés.
6. La commande et les tests hors réseau sont ajoutés à la PR #2 ; l'application Manimble et son rendu sur Mac M2/8 Go restent à tester réellement. Ne pas confondre vérification de code et qualification graphique finale.
## 2026-11-15 — Skills optionnels de visualisation et ouverture à plusieurs usages

1. Le dépôt `viz-bio-cell-mol` conserve son socle spécialisé en Blender, biologie cellulaire, génomique et animation pédagogique, mais peut aussi cadrer **d'autres visuels pour le travail ou les loisirs**. Aucun rendu 3D ou style scientifique n'est imposé par défaut aux demandes non biologiques.
2. La rubrique [Visualization du catalogue BioTender](https://github.com/BioTender-max/awesome-bio-agent-skills#visualization) est ajoutée comme **source de compétences candidates**, à consulter seulement si elle apporte un intérêt à une tâche concrète. Aucun skill tiers n'est installé ou intégré par ce changement.
3. Pour chaque tâche : identifier l'objectif, le médium, l'outil adapté et les ressources présentes ; vérifier la source, le `SKILL.md`, la licence, les dépendances, la sécurité et l'utilité d'un skill avant toute éventuelle adoption.
4. Les figures quantitatives reproductibles continuent à relever en priorité du dépôt complémentaire `scientific-figures` ; la création d'une seconde implémentation concurrente dans ce dépôt est à éviter.
5. Les règles de provenance, de validation et `DATA / MODEL / ILLUSTRATION` restent strictes pour le scientifique. Les projets créatifs personnels ne requièrent pas de taxonomie biologique artificielle.
6. Référence opérationnelle et règles détaillées : [`docs/OPTIONAL_VISUALIZATION_SKILLS.md`](OPTIONAL_VISUALIZATION_SKILLS.md).

## 2026-09-09 — Architecture initiale

### Décisions retenues

1. **Blender 5.1+** est le moteur central de production.
2. **Blender MCP Server** sert d'interface de pilotage entre Codex/Astra et Blender.
3. **Molecular Nodes** est la voie privilégiée pour les structures et données de biologie structurale.
4. **Geometry Nodes** sert à construire les modèles pédagogiques procéduraux et réutilisables.
5. **MCell/CellBlender** n'est utilisé que lorsqu'une véritable simulation spatiale de réaction-diffusion apporte quelque chose au message pédagogique.
6. **GPT-6 Astra via Codex** orchestre et automatise ; il ne valide pas seul la science.
7. Toute scène distingue **DATA / MODEL / ILLUSTRATION**.
8. Les gros fichiers générés et jeux de données externes ne sont pas commités par défaut ; les manifestes de provenance le sont.
9. Les productions importantes doivent être reproductibles à partir des scènes/scripts, versions, sources et paramètres.
10. L'environnement Blender/MCP est isolé des données patient identifiables.
11. **EEVEE est le moteur de rendu par défaut** pour le workflow pédagogique et les animations sur la machine initiale (MacBook Air M2, 8 Go). **Cycles reste optionnel** pour les rendus finaux qui bénéficient réellement du path tracing.
12. **La représentation minimale suffisante est préférée.** La 3D n'est utilisée que si elle apporte une information supplémentaire par rapport à une vue 2D ou orthographique.
13. **Un effet visuel doit avoir une fonction identifiable.** Mouvements de caméra, glow, bloom, particules, profondeur de champ, matériaux complexes et mouvements d'objets ne sont pas ajoutés par défaut.
14. **Le photoréalisme n'est pas assimilé à l'exactitude scientifique.** Une représentation stylisée et claire est préférable si elle transmet mieux le mécanisme.
15. **Un mouvement illustratif ne doit pas ressembler à une simulation.** Toute dynamique doit rester interprétable comme DATA, MODEL ou ILLUSTRATION.
16. **Une idée principale par plan** est la règle de base de la mise en scène pédagogique.
17. Le guide `VISUAL_COMMUNICATION_STYLE.md` et son prompt permanent s'appliquent aux tâches Astra/Codex de conception et de revue.

### Décisions volontairement non prises

- licence du dépôt ;
- charte graphique finale ;
- format de distribution des gros assets ;
- développement d'un MCP scientifique personnalisé ;
- choix définitif d'une nomenclature de couleurs.

La charte graphique future devra respecter les règles de communication visuelle déjà fixées ; elle définira l'apparence sans modifier ces principes.

Ces choix seront faits après les premiers démonstrateurs techniques.

## 2026-09-20 — Production par composants validés

### Décisions retenues

1. Chaque projet est découpé en composants graphiques statiques avant la production des animations.
2. Les composants sont construits et validés un par un.
3. Le cycle de vie commun est `DRAFT → REVIEW_READY → VALIDATED → DEPRECATED`.
4. Seul un composant `VALIDATED` est enregistré comme source réutilisable dans `assets/`.
5. Chaque composant validé possède un fichier `.blend` versionné, une fiche de métadonnées, un générateur si nécessaire et une entrée dans `assets/COMPOSANTS.md`.
6. Les animations réutilisent les composants validés. Elles ne maintiennent pas de copies divergentes sans changement de version.
7. Les composants Blender et leurs exports sont sans texte pédagogique. Les textes sont ajoutés dans le support final.
8. L'identité graphique est commune à tous les composants et à toutes les animations.
9. Les tutoriels Blender sont des sources de méthode. Les sources scientifiques gouvernent la morphologie et l'interprétation.
10. Pour le système endomembranaire, `GN_PHOSPHOLIPID_BILAYER` est le prochain composant à construire. Il doit fixer le niveau d'abstraction commun des membranes.

## 2026-09-27 — Intégration des méthodes de simulation

1. Les deux articles de 2016 et 2017 servent de sources scientifiques et de points de départ pour retrouver des données. Ils ne fournissent pas, à eux seuls, une animation reproductible.
2. Le script interne, les topologies et les trajectoires de Shen et al. ne sont pas présents dans l'article ou son annexe. Toute reproduction exacte reste en attente de ces fichiers.
3. Les fichiers MemProtMD récupérés sont du code connexe. Ils ne sont pas attribués aux deux articles. Ils restent hors Git tant que leur licence n'est pas clarifiée.
4. Les futurs projets peuvent envisager docking, PBPK, QSAR, CFD hémodynamique, cinétique cellulaire et Monte Carlo. La question pédagogique et les données disponibles déterminent la méthode.
5. Une sortie de modèle garde son étiquette de simulation et ses limites. Un mouvement reconstruit sans trajectoire source est classé `MODEL` ou `ILLUSTRATION`.
6. Un adaptateur versionné relie les données calculées aux objets Blender et SVG. Il conserve les identifiants, unités, temps, sélections et conversions. Les sorties graphiques ne remplacent pas les données natives.
7. Les nouveaux composants sont d'abord revus en statique. Pour le projet endomembranaire, les vues Blender 2D et 3D portent le même état biologique et la même palette. Un SVG scientifique doit rester éditable quand il est pertinent.
8. Une première candidature de comparaison chitosane–C3 est documentée en `DRAFT`. Sans topologie ni trajectoire des auteurs, elle ne peut produire que des composants `MODEL` statiques.

## 2026-09-27 — Article sur le modèle Martini de JCVI-syn3A

1. La figure Blender de Stevens et al. (2023) montre une structure initiale construite. L'article n'établit aucune trajectoire MD de la cellule entière. Tout mouvement ajouté depuis cette seule figure reste `ILLUSTRATION`.
2. JCVI-syn3A est une bactérie minimale. Son architecture ne sert pas de modèle au système endomembranaire eucaryote.
3. Le fichier public `composition.json` est gardé brut hors Git. Sa syntaxe invalide et les écarts avec les totaux publiés sont documentés. Le script d'audit ne répare ce fichier qu'en mémoire et ne valide pas les nombres pour une scène finale.
4. Les copies des outils Martini servent à examiner la méthode. Leur révision actuelle ne représente pas automatiquement la révision employée en 2023.
