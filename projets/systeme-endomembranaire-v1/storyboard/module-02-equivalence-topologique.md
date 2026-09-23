# Module 02 — Équivalence topologique

## Statut

`DRAFT` — premier prototype construit. La validation scientifique humaine reste ouverte.

## Première réalisation — 0.1

Le prototype initial montre trois états de la sécrétion : membrane donneuse générique, vésicule et membrane plasmique après exocytose. Le donneur peut représenter le réseau trans-golgien. Cette figure ne représente pas un transport direct du RE vers la membrane plasmique.

La présentation de 24 secondes révèle les panneaux par étapes de six secondes. Elle montre les états et leur orientation. Elle ne montre pas encore la déformation continue du bourgeon, la scission ou le pore de fusion. Les plans détaillés ci-dessous restent la cible pour la prochaine version.

Les doubles contours représentent les limites graphiques d'une seule bicouche. Ils ne représentent pas deux membranes. La lumière et le milieu extracellulaire sont placés en bas dans les coupes planes pour faciliter le suivi des domaines. Leur position dans l'image ne décrit pas un axe anatomique.

## Cadre

- Public : PASS/LAS et premier cycle en sciences de la santé.
- Objectif : l'étudiant doit suivre le côté cytosolique et le côté luminal d'une protéine transmembranaire pendant le bourgeonnement et la fusion.
- Message : le côté luminal reste luminal pendant le trafic et devient extracellulaire après exocytose.
- Représentation : coupe orthographique 2.5D. Tailles et temps non respectés.

## Légende stable

| Code | Sens |
| --- | --- |
| Triangle plein | Domaine cytosolique |
| Cercle vide | Domaine luminal ou extracellulaire |
| Cargo crème cerclé | Cargo soluble luminal |
| Membrane bleu-gris à double contour | Bicouche pédagogique |
| Flèche verte pleine | Transport antérograde illustratif |
| Flèche bleue en tirets | Recyclage ; non utilisée dans cette séquence |

Les symboles sont nécessaires avec la couleur. Ils restent visibles pendant toute la séquence.

## Plans

| Plan | Durée cible | Image | Idée unique | Classe |
| --- | ---: | --- | --- | --- |
| 1 | 4 s | Membrane donneuse en coupe. Une protéine traverse la membrane. Triangle côté cytosol, cercle côté lumière. Cargo soluble dans la lumière. | Les deux côtés de la membrane sont distincts. | MODEL ; labels ILLUSTRATION |
| 2 | 5 s | Courbure puis bourgeonnement local. Les deux symboles restent du même côté relatif de la bicouche. | Le bourgeonnement n'inverse pas l'orientation. | MODEL ; mouvement ILLUSTRATION |
| 3 | 4 s | Vésicule séparée en coupe. Cargo dans la lumière vésiculaire. | La lumière de la vésicule est topologiquement équivalente à la lumière donneuse ; après scission, elles ne sont plus physiquement continues. | MODEL |
| 4 | 5 s | Arrimage et fusion avec une membrane cible. | La fusion conserve les deux domaines de la protéine. | MODEL ; mouvement ILLUSTRATION |
| 5 | 5 s | Fusion avec la membrane plasmique. Le label `luminal` devient `extracellulaire`. | Le côté luminal devient extracellulaire après exocytose. | MODEL ; changement de label ILLUSTRATION |

## Variante ED_QUESTION

Après le plan 3, masquer les labels `cytosol`, `luminal` et `extracellulaire`. Question : « Après fusion avec la membrane plasmique, quel domaine est exposé au milieu extracellulaire ? » L'étudiant doit choisir le cercle ou le triangle.

## Variante ED_CORRECTION

Réafficher les labels, puis afficher : « Le cercle était luminal dans la vésicule : il devient extracellulaire. »

## Simplifications et risques

- La membrane est un `MODEL` continu, sans lipides individuels.
- Le mouvement est une `ILLUSTRATION`, pas une simulation de trafic vésiculaire.
- La coupe évite une rotation de vésicule qui pourrait masquer l'orientation.
- La proximité graphique entre compartiments ne signifie pas une interaction directe.
- Ajouter la mention : `Représentation schématique — tailles et temps non respectés.`

## Points à valider par une personne compétente

- Vocabulaire final : `lumière` ou `lumen` dans les labels du cours.
- Choix de la membrane donneuse et cible pour la première version : RE vers Golgi, puis membrane plasmique.
- Niveau de détail souhaité pour le cargo soluble.
