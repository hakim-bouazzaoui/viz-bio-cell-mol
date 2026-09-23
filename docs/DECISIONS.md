# Journal des décisions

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
