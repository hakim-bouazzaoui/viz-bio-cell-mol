# Prototype en cours — 20 septembre 2026

## Version courante : 0.3, modules sans texte

La direction retenue utilise des composants Blender séparés, sans texte pédagogique.

- Bibliothèque de travail : `blender/modules/modules-01/asset-library.blend`.
- Modules : `blender/modules/modules-01/vesicle.blend` et `membrane.blend`.
- Images transparentes : `renders/modules/modules-01/vesicle.png` et `membrane.png`.
- Animation : `renders/modules/modules-01/vesicle-cutaway.mp4` et `vesicle-cutaway-transparent.webm`.
- Rapport technique : `renders/modules/modules-01/build-report.json`.
- Générateur : `scripts/build_sem_modules.py`.
- Statut scientifique : `DRAFT`. Revue humaine attendue.

La bibliothèque contient une vésicule, un patch membranaire, une protéine transmembranaire générique et un cargo soluble. La coupe animée révèle l'intérieur de la vésicule. Elle ne représente ni une rupture membranaire ni une simulation. Les objets biologiques restent immobiles pendant la révélation.

Les contrôles numériques vérifient que le domaine cytosolique reste hors de la vésicule et que le domaine luminal et les cargos restent à l'intérieur. Après exocytose, les domaines sont placés sur les deux côtés attendus de la membrane plasmique. Ces contrôles ne remplacent pas la validation scientifique.

La scène ne contient aucun objet texte. Les titres et labels seront ajoutés plus tard dans le support final.

## Reproduction des modules

Depuis la racine du dépôt sur ce Mac :

```sh
/Applications/Blender.app/Contents/MacOS/Blender --background --factory-startup --python-exit-code 1 --python projets/systeme-endomembranaire-v1/scripts/build_sem_modules.py -- --run-id modules-next --animation
```

Un identifiant de production existant est refusé pour préserver les rendus précédents. Le générateur crée une scène dédiée. Les polices sont incorporées au fichier Blender.

## Limites actuelles et prochaine étape

- Les composants restent `DRAFT`. Ils ne sont pas encore promus dans la bibliothèque Git globale.
- La membrane du premier prototype est une coque continue simplifiée.
- `GN_PHOSPHOLIPID_BILAYER` 0.1.0 est maintenant construit dans `blender/components/bilayer-draft-03/`. Il est `REVIEW_READY` et attend la validation humaine.
- La variante biologique 0.1.0 a été acceptée par l'utilisateur le 20 septembre 2026. Son fichier maître `VALIDATED` est dans `assets/geometry_nodes/` à la racine du dépôt. La version simple et les checkpoints restent disponibles.
- `GN_MEMBRANE_SHELL` 0.1.0 est `REVIEW_READY` dans `blender/components/membrane-shell-01/`. Les exports `closed.png` et `cutaway.png` sont dans `renders/components/membrane-shell-01/`. L'enveloppe utilise les matériaux du maître validé. La coupe est illustrative ; elle ne représente pas une ouverture biologique.
- L'animation continue de bourgeonnement et de fusion reste à construire après validation des composants statiques.
- Les tailles sont schématiques.
- Le Module 03 reste au stade du storyboard.

Le découpage complet est défini dans `catalog/COMPOSANTS.md`. Les dimensions principales restent définies par `RADIUS` et `THICKNESS`. Toute modification exige un nouveau contrôle des domaines et des cargos.

## Version précédente : 0.2, coupe 3D annotée

Le dossier `renders/module-02/volume-b/` et la scène `blender/scenes/module-02-volume-b.blend` conservent le prototype annoté. Cette version n'est plus la direction de production, car les composants doivent rester sans texte.

## Essai précédent : 0.1, schéma plat

Le dossier `renders/module-02/prototype-01/` contient les PNG et les SVG éditables du premier essai, ainsi que quatre images de présentation progressive. Cet essai a été jugé trop plat par l'utilisateur. Il reste disponible comme export vectoriel secondaire. Aucun MP4 n'a été encodé.

## Incident de démarrage

Le premier démarrage dans le bac à sable a échoué avant le script, dans un thread OpenEXR. Le lancement avec accès système autorisé a réussi. Cela ne démontre pas un défaut permanent de l'installation Blender.

L'API Geometry Nodes de Blender 5.2 utilise `modifier.properties.inputs.<identifier>.value`. Le générateur du schéma plat prend en charge ce changement. Référence : [notes officielles Blender 5.2](https://developer.blender.org/docs/release_notes/5.2/python_api/).

## Référence scientifique

[Cooper, The Cell, chapitre sur le réticulum endoplasmique](https://www.ncbi.nlm.nih.gov/books/NBK9889/), section « Insertion of Proteins into the ER Membrane ». Cette source décrit l'orientation des protéines et l'équivalence entre lumière et milieu extracellulaire. Le brief du dépôt fournit les objectifs pédagogiques et les conventions.
