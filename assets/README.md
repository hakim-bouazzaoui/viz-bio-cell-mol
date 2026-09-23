# Bibliothèque d'assets

Commencer par [`COMPOSANTS.md`](COMPOSANTS.md). Ce fichier donne le statut, le master Blender, le PNG 2D et la fiche YAML de chaque composant.

## Où chercher

- `cell_components/` : composants validés.
- `geometry_nodes/` : groupes Geometry Nodes validés.
- `review_ready/` : composants prêts pour une revue, mais pas encore validés.
- `previews/2d/validated/` : PNG 2D validés.
- `previews/2d/review_ready/` : PNG 2D à valider.
- `LOCAL_ONLY.md` : fichiers présents seulement sur la machine locale.

Les dossiers de travail sous `projets/.../blender/` et `projets/.../renders/` sont ignorés par Git. Ils peuvent contenir des essais, des variantes rejetées et des rendus temporaires. Ils ne sont pas la bibliothèque canonique.

Le registre machine est [`projets/systeme-endomembranaire-v1/catalog/PUBLICATION.yaml`](../projets/systeme-endomembranaire-v1/catalog/PUBLICATION.yaml).
