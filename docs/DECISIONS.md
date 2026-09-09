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

### Décisions volontairement non prises

- licence du dépôt ;
- charte graphique finale ;
- format de distribution des gros assets ;
- développement d'un MCP scientifique personnalisé ;
- choix définitif d'une nomenclature de couleurs.

Ces choix seront faits après les premiers démonstrateurs techniques.
