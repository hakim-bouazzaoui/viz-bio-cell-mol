# Pipeline de production : calcul scientifique, Blender et SVG

**Application au dépôt, 2026-09-27.** Une méthode de calcul fournit des résultats. Blender et SVG les rendent lisibles. Le rendu ne change pas la nature du résultat.

## Parcours moléculaire et champ de ce pipeline

Ce document concerne principalement la transformation **de résultats de calcul scientifique ou de simulation** en scènes Blender, SVG et animations. Pour un **rendu statique/animé de coordonnées protéiques, ADN, ARN et complexes PDB/mmCIF**, privilégier désormais l'outil externe [mol-blender](MOLECULAR_RENDERING.md), qui conserve son propre manifeste, ses styles et son runtime. Pour une vraie trajectoire MD, conserver ce pipeline spécialisé et Molecular Nodes/VMD ; mol-blender ne transforme pas une orbite caméra en simulation. Pour les modèles pédagogiques sans coordonnées, les anciens générateurs Blender/Geometry Nodes et Manimble restent valides.

## 1. Contrat avec le workflow existant

Le dépôt construit d'abord un composant statique, puis une animation. Le composant passe par `DRAFT → REVIEW_READY → VALIDATED`. Un composant validé a un `.blend`, une fiche de métadonnées, un générateur si nécessaire et une entrée dans [`assets/COMPOSANTS.md`](../assets/COMPOSANTS.md). Une animation réutilise ce composant.

Dans le projet [`systeme-endomembranaire-v1`](../projets/systeme-endomembranaire-v1/AGENTS.md), chaque nouveau composant possède des vues 2D et 3D éditables dans Blender. Les deux vues montrent le même état biologique et le même code couleur. Les scènes et les PNG de composant ne contiennent pas de texte pédagogique. Les titres et labels sont assemblés dans le support final. Un SVG peut fournir des contours, des flèches ou des labels éditables pour ce support. Il ne remplace pas les deux sources Blender de ce projet.

Le [brief du projet](../projets/systeme-endomembranaire-v1/systeme-endomembranaire-v1.md) demande, pour les modules validés, des PNG clair et transparent, un SVG lorsque le vectoriel convient, une vidéo, une image d'arrêt, un `.blend`, un script et un manifeste. Le SVG doit contenir de vrais objets vectoriels. S'il dégrade le message d'un rendu volumique, noter `SVG_NON_PERTINENT` dans le manifeste.

Le prototype [`module02_layout.py`](../projets/systeme-endomembranaire-v1/scripts/module02_layout.py) donne un précédent utile : des identifiants, une géométrie et une règle de visibilité alimentent Blender et SVG. Pour les nouveaux modèles, garder cette **description sémantique commune**. Garder les calculs scientifiques dans leurs fichiers propres.

```text
question + sources + paramètres
             ↓
calcul externe ou données publiées
             ↓
résultats natifs + contrôles scientifiques
             ↓
adaptateur versionné : unités, sélection, temps, identifiants
             ↓
description commune des objets et états
          ↙                     ↘
Blender : .blend, PNG, vidéo      SVG : tracés, schémas, graphiques
          ↘                     ↙
        revue scientifique et pédagogique
```

L'importateur SVG de Blender charge les chemins comme courbes. Il ne préserve pas fidèlement tous les textes, images et attributs de dessin. Une importation SVG ne garantit donc pas une scène équivalente. Construire les objets Blender et SVG depuis la même description, puis comparer les exports. Voir le [manuel Blender](https://docs.blender.org/manual/en/5.3/files/import_export/svg_curve.html).

## 2. Interface entre le résultat et l'image

L'adaptateur de chaque projet DOIT produire une table ou un manifeste avec des identifiants stables. Il ne modifie pas les fichiers de simulation d'origine. Un enregistrement minimal contient :

| Champ | Question de contrôle |
| --- | --- |
| `object_id` et `class` | Quel objet `DATA_`, `MODEL_` ou `ILLUS_` est représenté ? |
| `source_id` et `source_hash` | Quel fichier ou quelle publication produit la géométrie ou la valeur ? |
| `native_value`, `native_unit` | Quelle valeur sort du calcul, avant conversion graphique ? |
| `scene_value`, `scene_unit` | Quelle conversion la scène Blender ou le SVG applique-t-il ? |
| `time_native`, `frame_display` | Quel instant simulé correspond à l'image affichée ? |
| `selection` | Quelles chaînes, molécules, cellules, régions ou lignes de données sont conservées ? |
| `visual_encoding` | Que signifient forme, couleur, taille, flèche et mouvement ? |
| `uncertainty_or_replicate` | Quelle répétition ou incertitude est montrée ? |

Garder les unités biologiques dans le manifeste, même si la scène Blender utilise une échelle graphique. Un changement de taille ou une ellipse temporelle DOIT être explicite. Un rendu transparent et un SVG doivent conserver les mêmes couleurs sémantiques et les mêmes identifiants d'état. Les labels restent dans une couche éditable du support final ; ils ne sont pas fusionnés avec le composant biologique.

### Structure recommandée pour un projet concret

```text
projets/<projet>/
├── scientific-notes/        question, faits, simplifications
├── manifests/               source, calcul, conversion, exports
├── scripts/                 préparation, construction Blender et SVG
├── blender/components/      brouillons .blend locaux
└── renders/                 PNG, SVG et vidéo locaux
```

Le modèle de manifeste spécialisé est [`data/reference/manifests/simulation_visualization_template.yaml`](../data/reference/manifests/simulation_visualization_template.yaml). Les données volumineuses restent sous `data/reference/` ou dans un stockage externe décrit par le manifeste. Ne pas les placer dans Git par défaut. Sur le Mac M2 à 8 Go, sous-échantillonner pour la prévisualisation et conserver les données natives ailleurs. Enregistrer la règle de sous-échantillonnage.

## 3. Adaptateurs par méthode

| Méthode | Données natives à conserver | Vue Blender utile | SVG utile | Contrôle scientifique avant diffusion |
| --- | --- | --- | --- | --- |
| Dynamique moléculaire | Topologie, trajectoire, champ de force, unités et pas temporel ; coordonnées initiales. | Molecular Nodes ou VMD pour une sélection ; caméra fixe ou plan court ; membrane validée comme contexte si sa composition convient. | Schéma de contacts, coupe membranaire, graphique de distance ou d'occupation. | Corriger les conditions périodiques et l'alignement ; comparer aux analyses de l'article ; ne pas inventer les images intermédiaires. |
| Docking | Structure du récepteur, état de protonation, ligand, boîte de recherche, poses, score et paramètres du logiciel. | Vue statique de quelques poses dans le site ; contacts locaux sans mouvement de liaison inventé. | Formule 2D du ligand, carte de contacts et tableau des poses. | Vérifier préparation et pose de référence ; séparer score, affinité mesurée et activité cellulaire. |
| PBPK | Équations et paramètres des compartiments, population, dose, unités, séries temporelles et observations utilisées pour la qualification. | Organes schématiques statiques ou changement d'état défini par une concentration calculée. | Courbes concentration–temps, compartiments et intervalles de variabilité. | Vérifier bilans, unités, paramètres et comparaison aux observations. |
| QSAR | Structures chimiques, descripteurs, jeu d'apprentissage, séparation de validation, modèle, prédictions et domaine d'applicabilité. | Structure 3D facultative si la géométrie apporte une information. | Nuage prédit/observé, domaine d'applicabilité et intervalle de prédiction. | Éviter fuite entre apprentissage et validation ; indiquer les composés hors domaine. |
| CFD hémodynamique | Géométrie, maillage, vitesse et pression, conditions aux limites, modèle de paroi, pas temporel et résultats natifs. | Vaisseau 3D, coupe, champ scalaire ou lignes de courant calculées. | Coupe vectorielle simplifiée, profils et courbes de débit/pression. | Vérifier unités, orientation du flux, conservation du débit, sens des sorties et dépendance au maillage. |
| Cinétique de réseau | Réactions, stœchiométrie, constantes, quantités initiales, sorties temporelles. | Composants cellulaires statiques ; état visuel commandé par la valeur du modèle si cela aide. | Graphe de réactions et courbes temporelles. | Vérifier unités, conservation et paramètres ; une courbe ne définit pas une trajectoire spatiale. |
| Cellules par agents | Règles d'agents, domaine, géométrie, états, positions, temps et sorties agrégées. | Cellules instanciées par Geometry Nodes ou `bpy` depuis positions et états sauvegardés. | Densité, lignées, chronologie et distributions. | Comparer plusieurs réalisations ; vérifier division, mort et densité ; ne pas confondre un agent avec une cellule mesurée. |
| Monte Carlo spatial ou statistique | Algorithme, distributions d'entrée, graine, nombre de répétitions et sorties de chaque répétition. | Une réalisation choisie et identifiée seulement si le trajet spatial a un sens. | Distribution, intervalles et comparaison des répétitions. | Montrer la variabilité ; ne pas sélectionner une réalisation spectaculaire comme résultat typique. |

La méthode de calcul ne décide pas du médium. Pour PBPK et QSAR, un SVG scientifique est souvent le résultat principal. Pour une protéine dans une membrane ou un champ de vitesse en 3D, Blender peut révéler une relation spatiale. La 3D n'est pas imposée à un graphique quantitatif.

## 4. Points techniques propres à Blender et SVG

### Trajectoire moléculaire

[Molecular Nodes](https://bradyajohnston.github.io/MolecularNodes/tutorials/trajectories.html) utilise MDAnalysis pour charger une topologie et une trajectoire. La scène Blender peut suivre les images de la trajectoire. Le fichier `.MNSession` associé doit rester accessible avec le `.blend` lors de la réouverture. Notre `.gitignore` exclut ce fichier : un composant `DATA` dépendant d'une trajectoire ne peut donc pas être déclaré portable sans stratégie de récupération ou de mise en cache documentée. Conserver les empreintes des fichiers et tester une réouverture sur un chemin neuf avant publication.

Les réglages de [lecture, interpolation, moyenne et correction périodique](https://bradyajohnston.github.io/MolecularNodes/api/trajectories.html) peuvent changer l'apparence du mouvement. Les noter dans le manifeste. Ne pas utiliser le lissage pour faire croire à une dynamique plus régulière. Préférer une sélection limitée et un niveau de détail `TEACHING` sur la machine M2/8 Go.

### Champs et courbes

Un champ CFD ou PBPK doit passer par un export numérique contrôlé avant la mise en scène. Pour la CFD, un résultat VTK/VTU/VTP peut être préparé hors de Blender, puis réduit à une géométrie et à des attributs importables dans `bpy`. Les [résultats SimVascular](https://simvascular.github.io/vascularmodel/filtertutorial.html) peuvent comprendre des fichiers `.vtu` et `.vtp`. Vérifier les noms des champs et leurs unités pour le cas choisi. Un maillage coloré sans valeurs conservées n'est pas une archive scientifique suffisante.

Pour les graphiques, conserver des tableaux CSV/TSV numériques, puis créer le SVG comme courbes, axes et symboles éditables. Ne pas convertir un PNG en SVG conteneur. Pour les scènes Blender, utiliser les mêmes valeurs et la même palette. Les flèches de flux, lignes de courant et particules décoratives ont des significations distinctes ; les nommer dans le manifeste.

### Synchronisation des exports

Pour chaque image d'arrêt utilisée dans un support, enregistrer l'état ou le temps simulé. Pour une vidéo, garder une table `frame_display → time_native` et marquer les pauses, coupes et accélérations. La vue 2D, la vue 3D et le SVG d'un même état doivent porter la même classification et le même code couleur. Les effets graphiques restent dans une collection `ILLUS_` désactivable.

## 5. Recettes de production par famille de modèle

Les étapes ci-dessous définissent des sorties contrôlables. Elles ne choisissent ni molécule, ni sujet clinique, ni paramètres pour un projet futur. Le manifeste du projet doit fixer ces choix avant la construction d'une scène.

### Dynamique moléculaire et docking

**Trajectoire MD :** conserver la topologie, la trajectoire et leurs versions. Calculer hors de Blender la sélection, l'alignement, les contacts ou distances utiles. Exporter un tableau `frame_native, time_ns, measure, unit` et une liste des atomes ou particules montrés. La source Blender 3D montre la géométrie à un instant défini ; la vue 2D montre le même contact en coupe. Le SVG trace les valeurs calculées ou schématise la relation. Les instantanés publiés ne remplacent pas le fichier de trajectoire. Une interpolation purement graphique est `ILLUS_` et doit être nommée.

**Docking :** figer un récepteur préparé, un ligand et une boîte de recherche. Conserver les fichiers d'entrée, les états de protonation, la configuration et chaque pose retenue. La vue 3D Blender compare des poses **statiques** au même repère du récepteur ; la vue 2D et le SVG montrent les contacts choisis, les résidus et le score avec son unité ou sa convention. Une pose est une hypothèse issue du protocole de docking. Une transition animée entre deux poses n'est pas une voie de liaison calculée. La validation d'une pose, lorsqu'une référence adaptée existe, se fait hors du rendu.

### PBPK, QSAR et cinétique biochimique

**PBPK :** exporter un tableau `time, compartment_id, concentration, unit, scenario_id` depuis le solveur. Enregistrer dose, paramètres, volumes et débits, puis vérifier le bilan pertinent. Le SVG porte les axes, unités, courbes et intervalles. Blender peut montrer des compartiments schématiques et faire varier un état visuel selon la concentration, à condition de déclarer la fonction de conversion, les bornes et la légende. Il ne montre pas le trajet d'une molécule individuelle à partir d'une concentration moyenne.

**QSAR :** exporter `compound_id, observed, predicted, uncertainty, applicability_domain` avec les unités et la partition de validation. Le résultat principal est un SVG prédit–observé avec domaine d'applicabilité et marque des composés hors domaine. Un modèle 3D Blender peut contextualiser la structure d'un composé, mais sa forme n'est pas une explication du score si le modèle QSAR n'utilise pas cette géométrie. Les points de test restent séparés des points d'apprentissage.

**Cinétique de réseau :** conserver le réseau, les constantes, les quantités initiales et les séries `time, species_id, value, unit, replicate`. Un graphe de réactions et des courbes SVG montrent le résultat principal. Un composant Blender validé peut changer de couleur ou d'occupation si une règle explicite relie la valeur calculée à cet état. Un réseau sans coordonnées spatiales ne fournit aucun trajet moléculaire. Une réaction stochastique demande la graine et plusieurs réalisations si la variabilité fait partie du message.

### CFD hémodynamique et cellules par agents

**CFD :** conserver la géométrie vasculaire, le maillage, les conditions aux limites et les champs natifs. Calculer hors de Blender les coupes, débits et mesures pariétales utiles. Exporter une surface ou une coupe réduite avec les champs et leurs unités. La vue 3D Blender peut colorer la vitesse ou la pression ; la vue 2D et le SVG peuvent montrer une coupe et un profil quantitatif au même instant. Enregistrer la palette et ses bornes. Une ligne de courant est une courbe du champ de vitesse à un instant ; pour montrer un parcours dans le temps, calculer et nommer une trajectoire de particule selon les hypothèses du modèle. Ne pas appeler cette trajectoire « globule rouge observé ».

**Cellules par agents :** exporter `time, replicate, cell_id, parent_id, x, y, z, state` et les unités. Blender instancie les cellules depuis ces enregistrements ; la vue 2D utilise la même sélection et le même instant. Le SVG montre densité, états et distributions de plusieurs répétitions. Le générateur doit pouvoir retrouver une cellule par son identifiant après une coupe ou un changement de caméra. Une division ou une mort ne doit apparaître que si la règle du modèle ou la sortie sauvegardée l'indique. Un effet de foule ajouté à la scène reste `ILLUS_`.

### Monte Carlo et réaction–diffusion spatiale

**Monte Carlo :** conserver distributions d'entrée, échantillonnage, graines, nombre de répétitions et sortie de chacune. Le SVG montre d'abord la distribution ou l'intervalle. Si Blender montre une réalisation spatiale, son numéro et sa graine figurent dans le manifeste. Le choix d'une réalisation « représentative » doit suivre une règle écrite, par exemple proximité de la médiane d'une mesure déclarée. Aucune réalisation isolée ne représente la distribution complète.

**MCell/CellBlender :** enregistrer espèces, géométrie, coefficients de diffusion, réactions, constantes, conditions initiales, pas ou durée, graine et sorties. La vue Blender peut exploiter les positions simulées ; le SVG peut représenter le réseau de réactions et les séries agrégées. Vérifier la topologie de la géométrie et les quantités de molécules avant d'interpréter les trajectoires. Une animation de particules créée seulement dans Geometry Nodes n'est pas une sortie MCell.

## 6. Correspondance avec les articles étudiés

| Source | Ce qui peut entrer dans la chaîne aujourd'hui | Première sortie révisable | Condition pour un mouvement `DATA` |
| --- | --- | --- | --- |
| Chavent et al. 2016 | Revue des échelles de MD et liste d'études primaires ; aucun système ni trajectoire propre à la revue. | Choix documenté d'une question, d'un système primaire et d'une représentation 2D/3D. Les composants locaux AQP1 et bicouche peuvent servir de prototypes après vérification de leur adéquation. | Obtenir la topologie et la trajectoire du système effectivement montré, puis vérifier composition, temps et analyses. |
| Shen et al. 2017 | Paramètres déclarés, analyses et instantanés de douze systèmes chitosane–ADN ; annexe officielle locale. | Comparaison statique des trois états des amines pour un brin choisi, en vues Blender 2D/3D et en SVG schématique. Ces objets sont `MODEL`. | Obtenir les fichiers de préparation, les topologies et la trajectoire du système choisi ; refaire les contrôles quantitatifs. |
| Stevens et al. 2023 | Modèle initial de la bactérie minimale JCVI-syn3A, rendu avec Blender ; composition JSON publique à auditer. | Vues statiques 2D/3D de l'architecture bactérienne et SVG de la chaîne d'intégration des sources. Une reconstruction simplifiée est `MODEL`. | Obtenir les coordonnées, la topologie et une véritable trajectoire du même système ; la figure publiée ne contient pas de dynamique MD complète. |

Lire le [dossier Chavent–Shen](DYNAMIQUE_MOLECULAIRE_SOURCES_2016_2017.md) et le [dossier Stevens–JCVI-syn3A](CELLULE_ENTIERE_MARTINI_STEVENS_2023.md) pour les limites, les fichiers et les décisions de représentation propres à chaque source.

## 7. Critères de validation d'un module fondé sur un calcul

1. Le résultat natif peut être relu et son empreinte correspond au manifeste.
2. Les unités et les conversions ont été contrôlées sur au moins une valeur connue.
3. Un contrôle quantitatif du résultat est conservé hors de Blender.
4. Les composants statiques sont revus avant l'animation.
5. La scène s'ouvre avec ses dépendances ou une procédure de restauration vérifiée.
6. Le PNG transparent ne contient aucun texte pédagogique.
7. Le SVG demandé contient des tracés et des valeurs éditables, ou le manifeste indique `SVG_NON_PERTINENT`.
8. Le temps simulé, le temps vidéo et la signification du mouvement restent distincts.
9. La revue scientifique humaine et la revue pédagogique sont enregistrées avant `VALIDATED`.

Appliquer aussi [`docs/REVIEW_CHECKLIST.md`](REVIEW_CHECKLIST.md) et le contrôle du module dans son support final, notamment PowerPoint.
