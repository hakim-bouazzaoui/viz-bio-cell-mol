# Audit de surcharge visuelle — Prototype modules 02 et 03

## Résultat

`PASS_WITH_HUMAN_REVIEW_PENDING`.

| Élément évalué | Décision | Justification |
| --- | --- | --- |
| Vue 2.5D orthographique | Conserver | Rend la topologie et les deux côtés de membrane visibles. |
| Caméra fixe | Conserver | Évite une rotation qui masquerait l'orientation. |
| Double contour de membrane | Conserver | Distingue clairement les deux feuillets du modèle. |
| Triangle et cercle | Conserver | Code redondant avec les labels ; ne dépend pas uniquement des couleurs. |
| Flèches | Conserver | Encodent une fonction unique selon une grammaire stable. |
| Ombres légères | Conserver avec limite | Séparent les plans sans créer une ambiance dramatique. |
| Profondeur de champ | Retirer | Elle masquerait des informations nécessaires. |
| Glow, bloom et particules | Retirer | Ils n'ajoutent aucune information scientifique ou pédagogique. |
| Mouvement brownien et oscillation | Retirer | Ils pourraient ressembler à une dynamique biologique simulée. |
| Rotation de caméra ou de vésicule | Retirer | Elle peut faire croire à une inversion ou masquer les marqueurs topologiques. |

## Décision requise

Une personne compétente doit valider la terminologie des labels et l'ordre final des plans avant construction et export.
