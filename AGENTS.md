# AGENTS.md

Instructions permanentes pour tout agent de code ou agent MCP travaillant dans ce dépôt.

## 0. Workflow de travail

- La réflexion scientifique, la préparation des cours, les storyboards et la documentation des visualisations se font d'abord directement dans le dépôt GitHub.
- L'application Codex intervient ensuite lorsque le projet est prêt pour la création ou la modification des visualisations dans Blender.
- Avant toute production Blender, respecter ce fichier, les manifestes scientifiques et les checklists du dépôt.
- Décomposer chaque projet en composants graphiques statiques avant de construire ses animations.
- Construire, revoir et valider un composant à la fois.
- Après validation, enregistrer son fichier `.blend` dans `assets/` et l'indexer dans `assets/COMPOSANTS.md`.
- Réutiliser un composant validé dans les animations. Ne pas le reconstruire sans raison documentée.

## 1. Finalité

Ce dépôt produit des supports pédagogiques scientifiques. La priorité est :

1. exactitude scientifique ;
2. clarté pédagogique ;
3. reproductibilité ;
4. qualité visuelle ;
5. vitesse de production.

La qualité visuelle ne justifie jamais une représentation scientifiquement trompeuse.

## 2. Rôle de l'agent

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

## 3. DATA / MODEL / ILLUSTRATION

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

## 4. Style de communication visuelle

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

## 5. Règles scientifiques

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

## 6. Molecular Nodes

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

## 7. CellBlender / MCell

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

## 8. Geometry Nodes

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

## 9. Nommage Blender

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

## 10. Modifications par MCP

Avant une modification complexe ou destructive :

- inspecter les objets/collections concernés ;
- travailler dans une copie ou enregistrer un checkpoint lorsque c'est pertinent ;
- éviter les suppressions massives implicites ;
- ne pas modifier des fichiers externes non nécessaires au projet ;
- ne pas accéder à des données sensibles.

Les scripts importants doivent être enregistrés dans `scripts/` au lieu de rester uniquement dans l'historique de conversation.

## 11. Exports

Un export pédagogique final doit être contrôlé selon `docs/REVIEW_CHECKLIST.md`.

Les rendus générés vont dans `renders/` et ne sont pas commités par défaut.

Le rendu doit être évalué dans son contexte final : PowerPoint, image statique, vidéo ou autre support. Un effet lisible dans le viewport peut être inutile ou illisible sur une diapositive.

## 12. Ressources externes

Ne pas versionner aveuglément de gros fichiers PDB, AlphaFold ou MD.

Préférer un manifeste comportant :

- identifiant ;
- base/source ;
- URL ou méthode de récupération ;
- date d'accès ;
- version si applicable ;
- licence/citation si nécessaire ;
- rôle dans la scène.

## 13. Données sensibles

Aucune donnée patient identifiable ne doit être introduite dans les scènes, prompts, scripts, textures, noms de fichiers ou métadonnées.

Si un chemin sensible est visible dans l'environnement, ne pas l'explorer sans nécessité explicite.
