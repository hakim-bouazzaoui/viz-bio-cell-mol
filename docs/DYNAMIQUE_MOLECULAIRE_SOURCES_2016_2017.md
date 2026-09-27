# Dynamique moléculaire : deux sources pour de futures animations

**Lecture et vérification : 2026-09-27.** Ce document prépare des projets futurs. Il ne valide aucune scène ni aucune trajectoire.

## Sources et portée

| Identifiant | Source | Nature | Usage dans le projet |
| --- | --- | --- | --- |
| `CHAVENT_2016` | Chavent, Duncan et Sansom, *Molecular dynamics simulations of membrane proteins and their interactions: from nanoscale to mesoscale*, *Current Opinion in Structural Biology* 40, 8–16 (2016). [DOI](https://doi.org/10.1016/j.sbi.2016.06.007), [texte intégral](https://pmc.ncbi.nlm.nih.gov/articles/PMC5404110/) | Revue scientifique | Choix du niveau de simulation et recherche des études primaires, des structures et des trajectoires. |
| `SHEN_2017` | Shen et al., *Molecular dynamics study on the mechanism of polynucleotide encapsulation by chitosan*, *Scientific Reports* 7, 5050 (2017). [DOI et texte intégral](https://www.nature.com/articles/s41598-017-05197-0), [annexe DOCX](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41598-017-05197-0/MediaObjects/41598_2017_5197_MOESM1_ESM.docx) | Étude primaire de simulation | Exemple précis d'interactions chitosane–ADN simple brin. |

Les deux articles sont diffusés sous [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cette licence concerne les articles et les éléments couverts par leurs avis de droit. Elle ne donne pas, à elle seule, une licence au code ou aux outils cités.

## 1. Ce que la revue de Chavent et al. apporte

La revue compare des simulations atomistiques, à gros grains et mésoscopiques. Elle traite les interactions protéine–lipide, les membranes avec plusieurs lipides et protéines, et les assemblages de grande taille. Elle associe les échelles plus grandes à une perte de détail moléculaire. Elle décrit aussi des limites de calcul, de stockage et de visualisation.

Points utiles pour un storyboard :

- Une structure expérimentale peut fixer la forme d'une protéine. Une simulation peut ensuite proposer ses interactions avec les lipides. Conserver ces deux provenances séparées.
- Une interaction préférentielle entre un lipide et une protéine est propre au système étudié. Ne pas la transférer à une autre protéine ou composition membranaire sans source.
- L'encombrement et les contacts entre protéines peuvent modifier leur diffusion et leur regroupement. Un déplacement régulier de protéines indépendantes ne représente pas ces résultats.
- Une membrane complexe peut être asymétrique et contenir plusieurs espèces lipidiques. Sa composition doit venir d'une étude adaptée au type cellulaire et à la question du cours.
- Un modèle à gros grains représente des groupes d'atomes par des particules. Ne pas montrer ces particules comme des atomes mesurés.
- Les grands modèles cités dans cette revue de 2016 ne sont pas des scènes universelles prêtes à animer. Pour un projet précis, ouvrir l'étude primaire et vérifier la disponibilité des données.

Exemples de sujets à retrouver dans les études primaires citées : liaison de cardiolipine à des protéines mitochondriales, recrutement de domaines PH par des phosphoinositides, encombrement de protéines membranaires et dynamique d'enveloppes virales. Les figures de la revue assemblent des résultats de plusieurs équipes. Leurs légendes indiquent parfois une permission de reproduction distincte.

### Lecture des figures pour préparer un storyboard

| Figure de la revue | Résultat réellement illustré | Traduction possible dans notre production | Vérification requise |
| --- | --- | --- | --- |
| Figure 1 | Quatre systèmes de tailles et résolutions différentes : Aqp0 en bicouche, dimère EphA2 à gros grains, membrane plasmique asymétrique avec récepteurs S1P1, enveloppe de virion influenza A. La légende donne aussi taille, durée et volume de trajectoire. | Tableau SVG des échelles ; une seule scène Blender par système choisi. | Ne pas fusionner les quatre systèmes dans une fausse simulation continue. `DATA_AQP1_1FQY` est AQP1, pas l'Aqp0 de la figure. |
| Figure 2 | Exemples distincts de cardiolipine–ANT1 et de domaine PH GRP1–PIP₂. | Vue 3D locale de l'interface et SVG des contacts ou du recrutement si les données primaires sont obtenues. | Vérifier l'identité du lipide et de la protéine dans l'étude primaire. |
| Figure 3 | Regroupement de 72 trimères OmpF et 72 BtuB dans une membrane bactérienne modélisée à gros grains. | Vue Blender simplifiée des positions et SVG de la distribution des tailles de groupes, si la sortie primaire est accessible. | Ne pas reconstruire une trajectoire de regroupement à partir d'un instantané. |
| Figure 4 | Assemblage de grande taille et analyse de flux lipidiques corrélés. | Schéma SVG d'échelle ou visualisation Blender d'un champ calculé sélectionné. | Définir la grandeur du flux, l'intervalle temporel et la méthode d'analyse avant tout mouvement. |

Cette lecture évite de traiter les images d'une revue comme un jeu de données unique. Chaque figure renvoie à une étude primaire et à une licence d'image à vérifier séparément.

**Statut du code et des données :** la revue ne fournit pas de code source ni de trajectoire propre à l'article. Elle cite [MemProtMD](https://memprotmd.bioch.ox.ac.uk/), une base de simulations de protéines membranaires. Il faut sélectionner un système précis avant de récupérer une trajectoire ou de préparer une animation.

## 2. Ce que l'étude de Shen et al. montre

### Systèmes simulés

Les auteurs comparent trois états idéalisés d'une chaîne de dix unités : chaîne portant `–NHCOCH3`, chaîne portant `–NH2` et chaîne portant `–NH3+`. Le dernier état représente une protonation complète des amines. Ils utilisent quatre ADN simple brin homopolymères : `C3`, `G3`, `C10` et `G10`. Le tableau 1 de l'article donne douze systèmes. Chaque système contient six chaînes de chitosane. Les systèmes `C3` et `G3` contiennent vingt brins ; les systèmes `C10` et `G10` en contiennent six.

Méthodes déclarées dans l'article :

| Élément | Valeur publiée |
| --- | --- |
| Préparation du chitosane | LEaP/AMBER, modification par un script interne, optimisation Gaussian 03, charges RESP et paramètres GAFF/AMBER |
| ADN simple brin | Une chaîne extraite d'un ADN double brin de forme B construit avec Hyperchem ; paramètres Amber99sb-ildn |
| Simulation | GROMACS 5.0.7 ; eau TIP3P ; ions de neutralisation ; conditions périodiques |
| Intégration | Pas de 2 fs ; liaisons contraintes par LINCS ; électrostatique PME ; coupures de 1,2 nm |
| Conditions | 300 K ; 1 bar ; minimisation de 50 000 pas ; prééquilibration NVT de 200 ps ; production NPT de 100 ns |
| Visualisation dans l'étude | VMD ; eau masquée dans plusieurs figures pour rendre les contacts lisibles |

Les auteurs analysent notamment les distributions radiales, les contacts à moins de 6 Å des groupes fonctionnels, les liaisons hydrogène, la surface accessible au solvant et les énergies d'interaction. Pour les systèmes `C3` et `G3`, les figures 2 à 6 comparent les trois états de chaîne. La figure 7 étend l'analyse à `C10` et `G10`. L'annexe contient les structures initiales et des suites d'instantanés pour les douze combinaisons.

### Résultats à traduire sans perdre la mesure

| Figure | Variable ou état publié | Sortie SVG adaptée | Sortie Blender adaptée |
| --- | --- | --- | --- |
| 2 | Distribution radiale `g(r)` et nombre d'atomes en contact au cours du temps. Pour C3, les pics `g(r)` indiqués dans le texte sont environ 9,1 (`–NH₃⁺`), 8,9 (`–NH₂`) et 6,9 (`–NHCOCH₃`). Un contact utilise le seuil de 6 Å défini par les auteurs. | Graphique avec axe, unités, seuil et statut « valeurs publiées ». Sans tableau numérique, ne pas inventer les autres points des courbes. | Trois états statiques distincts ; densité visuelle non présentée comme `g(r)` mesuré. |
| 3 et S3–S8 | Instantanés des systèmes C3/G3, dont la figure 3 à 100 ns. | Montage d'états avec temps indiqué dans le support final. | Référence visuelle pour des composants `MODEL`. Les coordonnées atomiques exactes ne sont pas fournies. |
| 4 et 5 | Nombre de liaisons hydrogène, variation de surface accessible au solvant et énergies d'interaction ; les énergies de la figure 5 portent sur les 50 dernières ns. | Courbes et barres d'incertitude avec la fenêtre d'analyse. | Un contact local peut être mis en évidence si sa géométrie est justifiée ; un halo ne représente pas une énergie. |
| 6 | Liaisons hydrogène selon phosphate et base pour C3/G3. | Diagramme comparatif des groupes chimiques. | Zoom local limité au groupe et au brin étudiés. |
| 7 et S11–S16 | Comparaison C10/G10 : distributions, contacts, liaisons hydrogène et instantanés. | Figure distincte de C3/G3, avec le ratio de molécules propre aux longs brins. | Ne pas obtenir C10 par un simple agrandissement graphique de C3. |

Les trois valeurs de pic de `g(r)` viennent du texte de l'article, pas d'une extraction des courbes. Les points des courbes et les barres d'erreur restent indisponibles sous forme de tableau dans les fichiers récupérés. Toute numérisation ultérieure d'une figure devra enregistrer sa méthode, sa résolution et son incertitude.

### Résultat et limites de l'interprétation

Dans les systèmes simulés, les amines protonées favorisent l'association des brins aux chaînes par interaction électrostatique avec les phosphates. La compétition entre liaison au chitosane et autoagrégation des brins varie avec la base, la longueur et l'état des amines. Les résultats décrivent ces systèmes atomistiques précis.

- Les trois états de chaîne sont des cas extrêmes. Ils ne décrivent pas un chitosane à degré de désacétylation intermédiaire.
- La protonation est fixée dans chaque système. La simulation ne montre pas une variation continue du pH.
- Les brins sont courts, simples et homopolymères. L'étude ne simule pas un long ADN double brin, un ARN thérapeutique complet ni une cellule.
- Les figures montrent une association moléculaire dans une boîte de simulation. Elles ne montrent ni entrée cellulaire, ni échappement endosomal, ni transfection mesurée. La possibilité d'une meilleure efficacité de livraison reste une extrapolation des auteurs.
- Un instantané ne décrit pas à lui seul la fréquence d'un état ou la cinétique complète. Une future animation présentée comme `DATA` exige la trajectoire et ses métadonnées.

## 3. Code et fichiers récupérés

### Directement liés aux deux articles

| Élément | Vérification du 2026-09-27 | Statut |
| --- | --- | --- |
| Code de `CHAVENT_2016` | Article de revue sans dépôt de code associé dans le texte intégral. | Aucun code propre à la revue récupéré. |
| Script interne de `SHEN_2017` | La méthode cite un script interne de préparation du chitosane. L'article ne donne pas son code ni une URL de dépôt. | Introuvable dans l'article et son annexe. |
| Topologies et trajectoires de `SHEN_2017` | Aucun fichier de simulation n'est fourni avec l'annexe. | Non récupérés. La reproduction exacte reste impossible avec les seuls fichiers publiés. |
| Annexe de `SHEN_2017` | DOCX officiel de 23 750 407 octets. Le texte extrait décrit les figures S1 à S16. Le conteneur comporte des images et un objet intégré, mais aucun fichier de code identifié. | Copie locale dans `data/reference/supplements/`, exclue de Git. SHA-256 : `0e2a819eaa3d79482a62d56ccd0b9e864123d5ff019543bc1da509ee65e3759f`. |

### Code connexe : MemProtMD

Le [dépôt public MemProtMD](https://github.com/pstansfeld/MemProtMD) est connexe à une ressource citée par `CHAVENT_2016`. Son état actuel est postérieur à la revue. Il ne constitue pas le code source de la revue ni celui de `SHEN_2017`.

Deux fichiers ont été récupérés à la révision `18b7dbdd43453bf99f7f1554f17d825907c05d27` dans `data/reference/external_code/memprotmd/`, dossier exclu de Git :

| Fichier | Rôle vérifié par lecture du code | SHA-256 |
| --- | --- | --- |
| [`MemProtMD_Membrane.ipynb`](https://github.com/pstansfeld/MemProtMD/blob/18b7dbdd43453bf99f7f1554f17d825907c05d27/MemProtMD_Membrane.ipynb) | Notebook Colab : préparation d'une membrane à partir d'une structure PDB, simulation à gros grains, conversion atomistique et export. | `97398573489e54a865330f050c5b23420697e730c8338b8b30e3bc884228f0b0` |
| [`lipid-analysis.py`](https://github.com/pstansfeld/MemProtMD/blob/18b7dbdd43453bf99f7f1554f17d825907c05d27/lipid-analysis.py) | Script d'analyse de trajectoire avec MDAnalysis et Matplotlib. Il utilise des sélections de particules lipidiques et calcule des cartes à partir d'une trajectoire centrée. | `49c4753aaa67d1f5a6b385c85847a12a3743847f8e0aace45c72f3054846c79a` |

Le dépôt GitHub ne déclare pas de licence dans ses métadonnées au jour de la vérification. Les copies servent à l'inspection locale. Ne pas les intégrer dans un composant distribué avant de clarifier leurs droits. Aucun de ces fichiers n'a été exécuté. Le notebook installe des dépendances et lance des étapes de simulation ; son exécution demande un projet scientifique défini et une revue du code.

## 4. Règles pour une future animation

1. Formuler la question pédagogique et choisir une étude primaire qui correspond au mécanisme montré.
2. Identifier la structure, la composition, la résolution du modèle, les paramètres et la trajectoire. Si la trajectoire manque, classer le mouvement reconstruit comme `MODEL` ou `ILLUSTRATION`.
3. Vérifier les droits des données, du code et des images séparément.
4. Construire et valider les composants statiques : membrane, protéine, chitosane ou brin selon le projet.
5. Importer seulement les particules utiles dans VMD ou Molecular Nodes, puis dans Blender. Conserver le numéro des images de trajectoire, l'échelle spatiale et l'échelle temporelle.
6. Montrer « simulation » et les simplifications dans la légende du support final. Ne pas afficher une cinétique inventée comme si elle venait de l'article.
7. Comparer le résultat final aux figures, analyses et limites de l'étude primaire. Faire valider l'interprétation scientifique avant diffusion.

Pour une animation chitosane–ADN qui reproduit `SHEN_2017`, demander aux auteurs les topologies, le script interne, les fichiers de paramètres, les coordonnées initiales et les trajectoires. Sans eux, une représentation honnête peut comparer des états statiques et montrer des contacts issus des figures, avec le statut `MODEL`. Une animation du transport intracellulaire exige d'autres sources expérimentales ou de simulation.

Pour une animation de membrane, utiliser `CHAVENT_2016` pour choisir l'échelle et retrouver l'étude primaire. Sélectionner ensuite un système MemProtMD ou une autre trajectoire documentée. Vérifier sa composition et ses conditions avant de l'utiliser. Les travaux et les outils ont évolué depuis 2016 ; vérifier leurs versions au moment de la production.

Le manifeste des fichiers et des URL est dans [`data/reference/manifests/md_sources_2016_2017.json`](../data/reference/manifests/md_sources_2016_2017.json).

## 5. Traduction dans notre production Blender et SVG

Le [pipeline commun](PIPELINE_MODELES_BLENDER_SVG.md) fixe les conversions et les contrôles. Les deux articles n'entrent pas dans une même scène : l'un traite les protéines membranaires, l'autre l'association d'un polymère à de courts brins d'ADN en solution. Ils ne démontrent pas un mécanisme commun d'entrée dans une cellule.

### Piste A — protéine et lipides membranaires

**Question pédagogique possible :** que change la résolution du modèle lorsque l'on étudie une protéine membranaire, ses lipides voisins et l'encombrement d'une membrane ? `CHAVENT_2016` aide à choisir l'échelle. La trajectoire éventuelle doit venir d'une étude primaire ou d'une entrée précise de MemProtMD.

| Étape | Fichier ou composant du dépôt | Décision de représentation |
| --- | --- | --- |
| Structure statique | [`DATA_AQP1_1FQY`](../projets/systeme-endomembranaire-v1/catalog/components/DATA_AQP1_1FQY.yaml), actuellement `REVIEW_READY` | Exemple local de protéine multipasse importée avec Molecular Nodes. Ses coordonnées sont `DATA`. Aucune dynamique d'AQP1 n'est inférée de la revue. |
| Membrane pédagogique | [`GN_PHOSPHOLIPID_BILAYER_BIOLOGICAL`](../projets/systeme-endomembranaire-v1/catalog/components/GN_PHOSPHOLIPID_BILAYER_BIOLOGICAL.yaml), `VALIDATED` | Contexte `MODEL`. Ses lipides ne deviennent pas ceux d'une simulation par simple voisinage graphique. |
| Vue 2D Blender | Source `.blend` orthographique du composant | Coupe de la bicouche avec la protéine, même état et même palette que la vue 3D. Aucun texte pédagogique dans la scène. |
| Vue 3D Blender | Source `.blend` du composant | Montrer l'insertion et, seulement si les données le justifient, un contact lipidique défini. |
| SVG éditable | Générateur 2D séparé, alimenté par les mêmes identifiants d'objet | Coupe et code de couleur. Les graphiques d'occupation ou de distance sont créés depuis des valeurs numériques, jamais redessinés à l'œil. |
| Mouvement `DATA` | Topologie et trajectoire d'un système choisi, avec métadonnées | Import Molecular Nodes/MDAnalysis ou VMD. Conserver l'association temps simulé–image vidéo, la sélection, l'alignement et les fichiers de session. |

**Porte de validation :** aucune animation de diffusion ou de liaison spécifique aux lipides ne passe en `DATA` avant obtention d'une trajectoire correspondant au système et d'une analyse vérifiable. Une animation pédagogique sans trajectoire reste `MODEL` ou `ILLUSTRATION`.

### Piste B — chitosane et ADN simple brin

**Question pédagogique possible :** comment l'état des amines du chitosane change-t-il l'association de courts brins d'ADN dans les systèmes calculés par Shen et al. ? Le premier livrable serait une comparaison **statique** de trois états, sans prétendre reconstruire les coordonnées de leurs simulations.

1. Construire séparément un motif chitosane, un groupe phosphate et un brin court. Marquer ces formes `MODEL` tant que les coordonnées et topologies des auteurs manquent.
2. Produire une vue 2D Blender de chaque état. Le SVG correspondant montre les groupes chimiques et les contacts comme un schéma, avec les mêmes identifiants et couleurs. Le texte du cours reste hors du `.blend`.
3. Produire les vues 3D Blender des mêmes états. N'utiliser l'atomistique que pour un contact local pertinent ; limiter le reste à une représentation lisible.
4. Comparer les vues aux figures 2, 3 et 7 de l'article et aux figures S1–S16 de l'annexe. Les instantanés de S3, par exemple, montrent des états à 0, 20, 40, 60, 80 et 100 ns. Ils ne fournissent pas les positions entre ces instants.
5. Si une trajectoire originale devient disponible, enregistrer topologie, paramètres, conditions périodiques et pas temporel. Refaire la sélection et les contrôles, puis seulement produire une animation `DATA`.

Un SVG avec des flèches d'association peut résumer le résultat. Ces flèches sont `ILLUSTRATION`. Ne pas interpoler des positions entre les instantanés publiés en les présentant comme une trajectoire MD. Ne pas faire apparaître un endosome ou une transfection : ces étapes ne figurent pas dans les systèmes simulés.

### Dossier à créer lors du choix d'un premier module

Le futur projet devra avoir son propre storyboard, son manifeste construit depuis [`simulation_visualization_template.yaml`](../data/reference/manifests/simulation_visualization_template.yaml), ses scripts de préparation et ses composants statiques. Les premiers exports à revoir seront une vue 2D et une vue 3D sans texte, un PNG transparent et, si le message se prête au vectoriel, un SVG éditable. La vidéo viendra après validation des états statiques.

Une [candidature de manifeste pour la comparaison chitosane–C3](../data/reference/manifests/shen_2017_c3_visualization_candidate.yaml) applique déjà ce contrat. Elle est `DRAFT` : aucun fichier Blender, SVG ou trajectoire n'y est déclaré comme produit.
