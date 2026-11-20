# Méthodes Blender pour l'illustration scientifique

> **Mise à jour du routage (2026-11-20) :** les techniques Blender/Geometry Nodes ci-dessous restent valides pour les modèles `MODEL` (membranes, organites, protéines génériques). Pour les rendus de structures moléculaires réelles PDB/mmCIF, commencer désormais par [mol-blender](MOLECULAR_RENDERING.md) ; revenir à Molecular Nodes direct pour une composition/édition avancée ou à cette méthode simple si aucune coordonnée pertinente n'est nécessaire. Ne pas migrer les assets validés.

## Objectif

Ce document transforme des tutoriels, la documentation Blender et les sources scientifiques en méthodes de production réutilisables. Les tutoriels servent à apprendre une technique. Ils ne définissent ni la morphologie correcte ni le style final du projet.

## 1. Principe de production

La production suit cet ordre :

```text
source scientifique
        ↓
composant statique minimal
        ↓
validation scientifique et visuelle
        ↓
fichier .blend versionné dans assets/
        ↓
animation qui réutilise les composants validés
```

Un composant validé devient la source graphique commune. Une animation NE DOIT PAS reconstruire une membrane, une vésicule ou un organite si un composant validé répond déjà au besoin.

## 2. Membrane et bicouche phospholipidique

### Méthode retenue

1. Construire un phospholipide pédagogique comme une collection instanciable : une tête hydrophile et deux queues hydrophobes.
2. Utiliser une surface pilote distincte de la géométrie visible.
3. Distribuer les lipides avec Geometry Nodes et `Instance on Points`.
4. Aligner leur axe principal sur la normale de la surface.
5. Générer les deux feuillets à partir de la même surface. Inverser l'orientation du second feuillet pour que les queues se fassent face.
6. Exposer la densité, l'écartement des feuillets, la graine, la variation angulaire, le niveau de détail et les matériaux.
7. Conserver les instances tant qu'une opération ne demande pas de géométrie réelle. `Realize Instances` est réservé aux opérations qui en ont besoin.

### Variantes réutilisables

- `GN_MEMBRANE_PATCH` : surface plane ou faiblement courbe ;
- `GN_PHOSPHOLIPID_BILAYER` : lipides visibles ;
- `GN_MEMBRANE_SHELL` : membrane continue simplifiée pour les vues éloignées ;
- `GN_VESICLE` : surface fermée avec orientation intérieur/extérieur ;
- `GN_MEMBRANE_PROTEINS` : placement de protéines sur une surface séparée.

Les niveaux de détail DOIVENT être explicites :

- `PREVIEW_LOW` : enveloppe continue, sans lipides individuels ;
- `TEACHING` : lipides lisibles et densité réduite ;
- `FINAL_HIGH` : densité supérieure uniquement si le support final la rend utile.

### Limites scientifiques

- Une distribution aléatoire est une convention graphique. Elle n'est pas une simulation de fluidité membranaire.
- Une ondulation procédurale est une forme illustrative. Elle n'est pas une fluctuation thermodynamique calculée.
- Les têtes hydrophiles doivent faire face aux milieux aqueux. Les queues hydrophobes doivent se faire face.
- L'asymétrie lipidique, le cholestérol et les microdomaines ne doivent être ajoutés que si le cours les traite.
- L'orientation d'une protéine transmembranaire doit être vérifiée. Elle ne peut pas être déduite de son apparence seule.

## 3. Réticulum endoplasmique

Le composant de base doit être un réseau membranaire continu. Il combine :

- des citernes ou feuillets aplatis ;
- des tubules ramifiés ;
- des jonctions, souvent tripartites dans un modèle pédagogique ;
- une lumière continue ;
- une continuité contrôlée avec l'enveloppe nucléaire lorsque celle-ci est montrée.

### Construction recommandée

1. Utiliser des courbes pour définir le réseau tubulaire.
2. Générer les tubules avec `Curve to Mesh` ou un volume converti en maillage.
3. Construire les citernes comme des surfaces avec une épaisseur cohérente.
4. Fusionner visuellement les raccords sans multiplier les subdivisions partout.
5. Placer les ribosomes comme des instances sur les régions du réticulum rugueux. Ne pas les distribuer sur toutes les régions par défaut.
6. Séparer la forme du RE, les ribosomes et les matériaux en composants ou sous-composants.

Le sculpting peut servir à préparer une forme pilote. La version validée doit rester paramétrique ou disposer d'un script de reconstruction lorsque cela est raisonnable.

## 4. Mitochondrie et autres organites

La mitochondrie générique doit séparer :

- membrane externe ;
- espace intermembranaire ;
- membrane interne ;
- crêtes ;
- matrice.

Une simple coque avec des bandes internes ne suffit pas si la continuité de la membrane interne est le message. Les crêtes sont des invaginations de la membrane interne et leur morphologie varie. Le modèle générique doit documenter la forme retenue et ne pas la présenter comme universelle.

La même logique s'applique aux autres organites : construire d'abord l'enveloppe, les compartiments et la topologie, puis ajouter seulement les détails nécessaires au plan pédagogique.

## 5. Protéines et complexes

- Utiliser Molecular Nodes pour une structure PDB/mmCIF ou une trajectoire documentée.
- Utiliser VMD → Blender lorsque VMD apporte une sélection, une représentation ou une préparation utile.
- Employer une surface simplifiée ou un cartoon pour la communication globale.
- Réserver l'atomistique aux sites où elle transmet une information.
- Vérifier la transformation, l'échelle, l'orientation membranaire et l'identifiant structural.
- Conserver les attributs et la provenance aussi longtemps que possible.

Le tutoriel de membrane de Brady Johnston montre une méthode ancienne fondée sur Blender 2.92. Le principe reste valide, mais les nœuds doivent être traduits vers Blender 5.2 : `Distribute Points on Faces`, `Instance on Points`, champs de rotation, normales et groupes de nœuds réutilisables.

## 6. Identité graphique

Tous les composants DOIVENT utiliser les mêmes règles de :

- palette sémantique ;
- rugosité et réponse lumineuse ;
- épaisseur visuelle ;
- contraste ;
- caméra orthographique ou perspective ;
- échelle d'abstraction ;
- niveaux de détail.

Les fichiers Blender de composants ne contiennent pas de texte pédagogique. Les labels sont ajoutés plus tard dans le support final.

## 7. Règles d'animation

- Réutiliser les fichiers validés par liaison ou ajout depuis la bibliothèque d'assets.
- Garder les mouvements illustratifs séparés des objets `DATA` et `MODEL`.
- Ne pas utiliser de mouvement brownien, de déformation ou de fusion pour décorer.
- Déclarer `simulation: false` pour les mouvements conçus à la main.
- Utiliser MCell ou une autre simulation seulement si le comportement calculé constitue une information du cours.

## 8. Sources techniques étudiées

### Tutoriels

- [Making (Procedural) Membranes — Blender for Biochemists — Geometry Nodes](https://www.youtube.com/watch?v=FfXJsvxhRQk), Brady Johnston, 41 min 13 s. Transcription complète consultée le 2026-09-20. Techniques utiles : surface pilote subdivisée et déplacée, distribution avec distance minimale, instanciation d'un lipid, deux feuillets opposés, variation de rotation, placement de protéines et simplification visuelle.
- [How to Make Phospholipid Bilayers and Cells in Blender 2.8](https://www.youtube.com/watch?v=LEmQoIxtbcQ), CG Figures. Techniques utiles : motif phospholipidique réutilisable, bicouche et adaptation à une membrane cellulaire. La description et les métadonnées ont été consultées ; aucune transcription n'était disponible.
- [Blender for Scientists — How to Make Mitochondria in Blender](https://www.youtube.com/watch?v=1hag-4lX_sA), CG Figures. Exemple de construction d'un organite à double membrane et de ses crêtes. Les métadonnées ont été consultées ; aucune transcription n'était disponible.
- [Blender for Scientists — How to Make the Endoplasmic Reticulum in Blender](https://www.youtube.com/watch?v=8Ta2ViBTNOY), CG Figures, 20 min 16 s. Le 21 septembre 2026, la transcription automatique anglaise complète est devenue accessible et a été lue. Les étapes ont été inspectées visuellement à 4:03, 8:06, 12:09 et 14:11. Voir l'adaptation ci-dessous.

### RE : adaptation du tutoriel CG Figures, 21 septembre 2026

Le tutoriel construit un lobe ouvert, lui donne une épaisseur avec des métaballes, puis lisse et déforme ses parois. Des copies variées partagent une cage de déformation. Cette méthode produit des citernes profondes et courbées.

Pour ce projet :

- Construire un lobe maître, puis réutiliser des copies avec des proportions différentes.
- Utiliser une enveloppe de courbe et une fusion volumique pour rendre la méthode reproductible dans Blender 5.2.
- Contrôler les raccords entre les lobes. Leur lumière MUST rester continue.
- Conserver une géométrie fermée et une copie en coupe. Une coupe MUST NOT être présentée comme une ouverture biologique.
- Garder la palette turquoise du projet. Omettre les oscillations décoratives du tutoriel.

Générateur : [`build_er_lobes_tutorial.py`](../projets/systeme-endomembranaire-v1/scripts/build_er_lobes_tutorial.py). Les essais `er-network-textbook-01` et `02` restent des archives non validées ; ils ne constituent pas la version issue de cette étude.

### Références techniques et méthodologiques

#### RE : géométrie regroupée, version 0.2.0

**Statut : rejetée par l'utilisateur le 21 septembre 2026.** Cette construction reste une archive de méthode. Elle MUST NOT être réutilisée pour les modules.

La capture fournie par l'utilisateur sert de référence de forme. Le nouveau [générateur](../projets/systeme-endomembranaire-v1/scripts/build_er_fan.py) produit sept lobes de proportions différentes. Des sections elliptiques suivent des splines. Des extrémités arrondies ferment chaque sac. Une transformation polaire regroupe les lobes en arcs. Des tubules raccordent les sacs avant la fusion volumique. La coupe inclinée expose les citernes de devant et conserve les surfaces fermées derrière.

L'[aperçu public du modèle de Cem Gürbüz](https://sketchfab.com/3d-models/endoplasmic-reticulum-15ea78c8537b476e8a4660859b7f5ebf), réalisé dans Blender, a été examiné le 21 septembre 2026. Il montre un regroupement de citernes courbées autour du noyau. Sa page indique CC BY 4.0. Aucun maillage tiers n'a été téléchargé ou intégré.

Le [modèle TurboSquid 2265628](https://www.turbosquid.com/3d-models/3d-model-smooth-endoplasmic-reticulum-2265628) reste à examiner : la page bloque l'accès par une vérification anti-robot. Son titre désigne le RE lisse. Il MUST NOT servir de preuve scientifique pour une géométrie cisternale.

Les modèles commerciaux et les tutoriels sont des références visuelles, pas des mesures biologiques. La continuité du maillage MUST NOT être assimilée à une validation complète de la lumière ou de la morphologie. Le composant reste en revue humaine.

#### RE : modèle fourni par l'utilisateur

**Correction scientifique du 21 septembre 2026 :** la version 0.1.1 supprimait à tort les ribosomes de la citerne proche du noyau en la qualifiant de transition. Elle est obsolète. La version 0.1.2 rétablit les ribosomes dans les vues actives. La coupe conventionnelle suit la même règle. Le [RE de transition](https://www.ncbi.nlm.nih.gov/books/NBK26841/) correspond aux sites de sortie du RE et alimente le [côté cis du Golgi](https://www.ncbi.nlm.nih.gov/books/NBK9838/), pas son côté trans. La [membrane nucléaire externe peut porter des ribosomes](https://www.ncbi.nlm.nih.gov/books/NBK26932/). La position près du noyau MUST NOT servir de critère pour retirer les ribosomes.

Le ZIP utilisateur contient `source/ER.glb` et aucun fichier de licence. Le [script d'import](../projets/systeme-endomembranaire-v1/scripts/import_er_provided.py) conserve les trois maillages et leurs transformations. Il sauvegarde une copie Blender originale avant de changer les matériaux. Les citernes et les tubules utilisent la palette turquoise ; les ribosomes utilisent un bleu foncé. Deux caméras orthographiques montrent le même état. Aucun remeshing, découpage ou ajout de géométrie n'est effectué.

La [fiche du composant](../projets/systeme-endomembranaire-v1/catalog/components/MODEL_ER_PROVIDED.yaml) conserve la provenance et les limites. La géométrie reste un MODEL illustratif. Les ouvertures et les connexions MUST faire l'objet d'une revue humaine. Les fichiers tiers MUST NOT être publiés avant confirmation des droits.

- [Blender Manual — Instances](https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/instances.html) : instances légères et réalisation différée.
- [Molecular Nodes](https://bradyajohnston.github.io/MolecularNodes/) : import de données moléculaires et travail procédural dans Geometry Nodes.
- [Molecular Nodes — Attributes](https://bradyajohnston.github.io/MolecularNodes/attributes.html) : conservation des attributs moléculaires, dont `is_lipid`.
- [Ten Simple Rules for Better Figures](https://doi.org/10.1371/journal.pcbi.1003833) : public, message, support, couleur, lisibilité et absence d'éléments trompeurs.

### Références morphologiques

- [Endoplasmic reticulum architecture: structures in flux](https://pmc.ncbi.nlm.nih.gov/articles/PMC4264046/) : continuité, citernes, tubules et jonctions du RE.
- [Structural Diversity within the Endoplasmic Reticulum](https://pmc.ncbi.nlm.nih.gov/articles/PMC10394098/) : diversité structurale du RE et limites d'un modèle unique.
- [Mitochondrial Cristae Morphology Reflecting Metabolism](https://pmc.ncbi.nlm.nih.gov/articles/PMC10615093/) : membrane interne, crêtes et jonctions de crêtes.

Les tutoriels sont des sources de méthode. Les références scientifiques gouvernent la morphologie et l'interprétation.
