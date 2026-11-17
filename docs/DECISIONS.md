# Journal des décisions

## 2026-11-17 — Manimble et BioCartoon pour les cours animés

1. **Manimble devient une voie recommandée, optionnelle, pour les animations de diapositives 2D** et la préparation de supports de cours scientifiques. Les animations s'écrivent en Python/Manim Slides et peuvent être éditées avec l'aide d'un agent dans la copie de travail Manimble.
2. **BioCartoon devient une bibliothèque candidate d'illustrations** ; Manimble possède déjà un navigateur intégré qui utilise le CLI BioCartoon. Pas de second connecteur à développer par défaut.
3. **Blender/Molecular Nodes/MCell restent prioritaires** lorsque la géométrie 3D, la biologie structurale ou une simulation véritable sont requises ; `scientific-figures` reste la voie des figures quantitatives de publication.
4. Pour PowerPoint, le mouvement Manim est conservé par **export MP4 à insérer**, pas par l'export PPTX classique. Les icônes ne sont pas nécessairement éditables en vectoriel (SVG converti uniquement si fidèle, sinon PNG).
5. Les licences sont **vérifiées et documentées par icône** : licence du CLI (BSD) et de l'éditeur (AGPL) différentes des licences des illustrations (CC0, PD, CC BY, CC BY-SA, etc.). Stocker l'identifiant, la provenance, le crédit et les adaptations réellement effectuées.
6. Examen documentaire et code amont réalisé le 2026-11-17 ; **aucune installation sur le Mac ni rendu de bout en bout vérifiés**. La version de référence GitHub Manimble observée est v0.4.7 (2026-11-16) ; les versions locales seront enregistrées après test.
7. Livrables de cette phase : [guide](MANIMBLE_BIOCARTOON_WORKFLOW.md) et [deck exemple à tester](../examples/manimble_biocartoon/). Ne pas modifier la bibliothèque Blender déjà validée par cette opération.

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
