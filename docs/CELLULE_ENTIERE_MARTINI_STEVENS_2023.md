# Cellule entière Martini : lecture de Stevens et al. (2023)

**Vérifié le 2026-09-27.** [Stevens et al., *Molecular dynamics simulation of an entire cell*, Frontiers in Chemistry 11, 1106495](https://www.frontiersin.org/journals/chemistry/articles/10.3389/fchem.2023.1106495/full), DOI `10.3389/fchem.2023.1106495`. Il s'agit d'un article de perspective qui décrit la construction d'un modèle initial de la cellule minimale bactérienne JCVI-syn3A. Sa figure 2 est un rendu Blender de ce modèle. Les auteurs indiquent que la simulation MD de la cellule complète restait à réaliser au moment de la publication.

## 1. Résultat scientifique et état des preuves

La cellule modélisée mesure environ 400 nm de diamètre. Elle possède une membrane plasmique et un chromosome circulaire. Ce n'est pas une cellule eucaryote avec noyau, RE, Golgi ou mitochondries. Ne pas reprendre cette architecture pour illustrer le système endomembranaire.

| Élément | Résultat décrit dans l'article | Statut pour une visualisation |
| --- | --- | --- |
| Génome | 543 379 paires de bases ; 493 gènes ; 452 gènes codant des protéines. | Séquence et organisation issues de sources distinctes. La forme du chromosome est un modèle construit sous contraintes. |
| Protéines | Figure 2 : 60 887 protéines solubles, 2 200 protéines ou complexes membranaires, 503 ribosomes. | Abondances intégrées depuis la protéomique et d'autres sources. Plusieurs structures sont prédites ou remplacées par des homologues. |
| Membrane | Figure 2 : environ 1,3 million de lipides. Le texte indique cinq classes majoritaires, dont le cholestérol. | Composition fondée sur des données lipidomiques. Les deux feuillets utilisent un mélange uniforme dans ce modèle ; toutes les queues lipidiques sont saturées par simplification. |
| Métabolites | Environ 1,7 million de molécules, soit environ 55 % du nombre du métabolome complet selon les auteurs. | Sous-ensemble limité par les paramètres Martini disponibles. |
| Eau et ions | Environ 447 millions de particules d'eau et 14 millions d'ions dans la figure 2. | Inclus dans la structure initiale. Ils sont masqués dans le rendu Blender. |
| Total | 561 millions de particules à gros grains, correspondant à plus de six milliards d'atomes dans l'estimation des auteurs. | Taille du modèle initial, pas nombre d'images d'une trajectoire. |

### Chaîne de construction décrite par l'article

1. Les auteurs rapprochent cryotomographie, structures, génomique, protéomique, lipidomique, métabolomique et modèle cinétique de la cellule.
2. Ils contraignent la forme du chromosome avec la limite cellulaire et la position des ribosomes. Ils décrivent une méthode Monte Carlo sur réseau, puis une méthode continue avec relaxation par dynamique brownienne. Le chromosome final est converti en représentation Martini avec **Polyply**.
3. Ils convertissent les structures protéiques avec **Martinize2/Vermouth**. Les structures prédites par AlphaFold2 ne deviennent pas des structures expérimentales par cette conversion.
4. Ils placent protéines et complexes dans le volume avec **Bentopy**. Le placement dépend des abondances et des contraintes spatiales ; une position individuelle n'est pas une position mesurée dans une cellule vivante.
5. Ils construisent la membrane avec **TS2CG**, placent les protéines membranaires, puis ajoutent solvant et ions. Le champ de force du modèle publié est **Martini 2**, car certains composants nécessaires n'étaient pas alors disponibles dans Martini 3.

La figure 1 montre cette chaîne d'intégration. La figure 2 montre les étapes de construction et le rendu de l'état initial. L'article ne publie aucune trajectoire MD de la cellule complète. Il ne démontre donc ni diffusion intracellulaire au cours du temps, ni croissance, ni division, ni réactions métaboliques dans ce modèle MD. Les 10–100 µs mentionnées dans la discussion sont une projection, pas une durée de simulation atteinte dans cet article.

## 2. Fichiers et code vérifiés

Le [dépôt `Martini_Minimal_Cell`](https://github.com/marrink-lab/Martini_Minimal_Cell) contient un README et `composition.json`. Il présente une composition « vivante » du modèle. La copie locale du JSON est dans `data/reference/external_data/martini_minimal_cell/`, dossier exclu de Git. Le [manifeste](../data/reference/manifests/martini_cell_stevens_2023.json) conserve la révision et l'empreinte. Ce dépôt ne fournit ni coordonnées complètes, ni topologie MD, ni trajectoire de la cellule. Aucune licence de dépôt n'est déclarée dans ses métadonnées GitHub ; la licence CC BY de l'article ne vaut pas automatiquement pour le JSON ou le code lié.

Le JSON brut de la révision vérifiée n'est **pas syntaxiquement valide** : il manque la fermeture de l'objet `Envlope` avant `Cytosol`. Le nom `Envlope` est aussi écrit ainsi dans le fichier source. Le script [`audit_martini_syn3a_composition.py`](../scripts/audit_martini_syn3a_composition.py) vérifie son SHA-256, ajoute la fermeture **en mémoire seulement**, puis affiche un audit. Il ne corrige pas le fichier téléchargé. Cet audit ne valide pas le contenu biologique.

| Quantité | Figure 2 de l'article | Somme du JSON après réparation en mémoire | Conséquence |
| --- | ---: | ---: | --- |
| Lipides | environ 1 300 000 | 656 147 | Ne pas générer une figure quantitative à partir du JSON sans rapprochement avec les auteurs. |
| Particules d'eau | environ 447 000 000 | 428 066 643 | Les versions ou règles de comptage ne sont pas établies. |
| Protéines/complexes membranaires | 2 200 | 2 200 | Accord sur ce total seulement. |
| Métabolites | environ 1 700 000 | 1 699 684 | Le tableau JSON donne un total proche, sans couvrir tout le métabolome. |

Le catalogue `cytosolic proteins` du JSON totalise 60 583 copies **en incluant 503 ribosomes**. Il ne peut pas être comparé directement aux 60 887 protéines solubles **plus** 503 ribosomes de la légende. Ces écarts peuvent venir d'un état du modèle ou d'un mode de comptage différent ; leur cause n'est pas établie. Ne pas corriger les chiffres par interpolation ou par hypothèse.

Les dépôts de code suivants ont été récupérés en copie superficielle dans `data/reference/external_code/martini_ecosystem/`, dossier exclu de Git. Ils ont été lus, pas installés ni exécutés. Leurs révisions actuelles sont postérieures à l'article ; elles ne prouvent pas les versions exactes utilisées en 2023.

| Outil et dépôt | Rôle dans l'article | Révision locale | Droits vérifiés |
| --- | --- | --- | --- |
| [Martinize2/Vermouth](https://github.com/marrink-lab/vermouth-martinize) | Conversion des structures protéiques en paramètres et coordonnées à gros grains. | `a9b62eed6eec028c486ab6369a13cdd9c31f4561` | `LICENSE` Apache-2.0. |
| [Polyply](https://github.com/marrink-lab/polyply_1.0) | Topologie et coordonnées du chromosome et de certains métabolites. | `38d4d5424e1ef35c86e7cb8532fbd86ecf997221` | `LICENSE` Apache-2.0. |
| [TS2CG](https://github.com/marrink-lab/TS2CG1.1) | Construction de la membrane à partir d'une surface. | `a5ee11888e4cda110bc69410df7070ef66090adc` | Aucun fichier de licence à la racine de la copie ; droits de redistribution à vérifier. |
| [Bentopy](https://github.com/marrink-lab/bentopy) | Placement des composants sous contraintes spatiales. | `4fdaa7e346e2f0cf51c2e3b92cd124b70636a53c` | `LICENSE.txt` Apache-2.0. Le code actuel a évolué depuis 2023. |

## 3. Traduction dans notre workflow Blender et SVG

**Question pédagogique possible :** comment des données hétérogènes deviennent-elles un modèle spatial d'une cellule minimale ? Le premier module devrait expliquer la **construction** de l'architecture, sans simuler sa vie cellulaire.

| Étape | Vue Blender 2D | Vue Blender 3D | SVG éditable et preuve conservée |
| --- | --- | --- | --- |
| Contour cellulaire | Coupe orthographique de la membrane unique. | Coque simple avec coupe révélant le cytosol. | Contour vectoriel ; diamètre de 400 nm cité avec sa source. |
| Chromosome | Boucle circulaire montrée comme modèle sous contraintes. | Volume du nucléoïde simplifié. | Chaîne « génome → modèle Monte Carlo/brownien → Polyply ». Ne pas dessiner une conformation comme mesurée. |
| Ribosomes et protéines | Classes et régions, avec même palette que la 3D. | Quelques instances sélectionnées avec niveau de détail contrôlé. | Diagramme de provenance des nombres. Le nombre affiché d'instances est indiqué s'il diffère du nombre du modèle. |
| Membrane et lipides | Deux feuillets et classes utiles au message. | Surface et protéines membranaires sélectionnées. | Profil des classes lipidiques seulement après résolution des écarts entre article et JSON. |
| Eau, ions et métabolites | Présence indiquée si elle sert la question. | Sous-échantillonnage documenté ; eau et ions peuvent être masqués pour rendre la scène lisible. | Tableau quantitatif issu d'une source choisie explicitement, jamais mélange implicite des deux jeux de nombres. |

Les deux vues Blender d'un même état doivent rester éditables et sans texte, avec des PNG sans texte. Les légendes sont ajoutées au support final. Le SVG doit contenir de vrais objets vectoriels. Garder les identifiants des classes et la palette dans une description commune, puis générer Blender et SVG séparément selon le [pipeline du dépôt](PIPELINE_MODELES_BLENDER_SVG.md).

Une scène reconstruite à partir de l'article ou du JSON serait `MODEL`. Une flèche qui révèle l'ordre de construction serait `ILLUSTRATION`. Une séquence de mouvements moléculaires ne devient `DATA` que si elle provient d'une trajectoire accessible, du même système, avec sa topologie, son temps, ses paramètres et ses contrôles. Le mouvement brownien utilisé pour **préparer** le chromosome ne fournit pas une trajectoire de la cellule entière.

Sur la machine cible M2/8 Go, ne pas importer 561 millions de particules dans Blender. Commencer par une coupe, des instances représentatives et des niveaux `PREVIEW_LOW` et `TEACHING`. Conserver le facteur de sous-échantillonnage et le nombre réel de chaque catégorie dans le manifeste. La bicouche générique validée dans le dépôt peut servir de prototype `MODEL` ; elle ne porte pas automatiquement la composition lipidique de JCVI-syn3A.

## 4. Porte de validation avant animation

1. Choisir la question et le public dans un storyboard de projet.
2. Choisir **une** version de composition. Réconcilier les écarts avec les auteurs ou signaler les valeurs non résolues.
3. Trouver les coordonnées et, si un mouvement MD est voulu, la topologie et la trajectoire correspondantes. Vérifier leurs droits et leurs unités.
4. Construire et faire revoir chaque composant statique avant la vidéo. Conserver la distinction entre source expérimentale, modèle construit et effet illustratif.
5. Comparer les vues 2D/3D, les SVG et les PNG au même état. Vérifier la lisibilité dans PowerPoint et appliquer [`REVIEW_CHECKLIST.md`](REVIEW_CHECKLIST.md).

Le [manifeste de provenance](../data/reference/manifests/martini_cell_stevens_2023.json) et le [modèle de manifeste de scène](../data/reference/manifests/simulation_visualization_template.yaml) servent de base à un éventuel projet dédié à JCVI-syn3A.
