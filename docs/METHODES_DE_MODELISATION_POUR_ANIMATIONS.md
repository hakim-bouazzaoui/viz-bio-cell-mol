# Méthodes de modélisation pour les futures animations

**Repères vérifiés le 2026-09-27.** Ce document sert à choisir une méthode après définition de la question pédagogique. Le [pipeline Blender–SVG](PIPELINE_MODELES_BLENDER_SVG.md) définit ensuite les données à conserver, les conversions, les vues et les contrôles. Il ne qualifie aucun modèle particulier et n'installe aucun logiciel.

## Choisir la méthode selon la question

| Méthode | Question adaptée | Résultat à montrer | Limite à rendre visible |
| --- | --- | --- | --- |
| Dynamique moléculaire | Comment un système moléculaire évolue-t-il dans les conditions simulées ? | Positions atomiques ou particules à gros grains au cours du temps. | Le champ de force, l'échelle de temps et l'échantillonnage limitent l'interprétation. Une structure initiale préparée pour MD n'est pas une trajectoire. Voir [Chavent–Shen](DYNAMIQUE_MOLECULAIRE_SOURCES_2016_2017.md) et [Stevens–JCVI-syn3A](CELLULE_ENTIERE_MARTINI_STEVENS_2023.md). |
| Docking moléculaire | Quelle pose d'un ligand est compatible avec un site et un protocole de calcul ? | Poses candidates, contacts et score du modèle. | Une pose ou un score ne démontre pas une liaison expérimentale, une affinité mesurée ou une voie de liaison dans le temps. |
| Modélisation PBPK | Comment une substance se distribue-t-elle entre les organes au cours du temps ? | Concentrations et expositions simulées par compartiment. | Les paramètres physiologiques, les données du composé, la population et la validation définissent la portée du résultat. |
| Modélisation QSAR | Quelle propriété ou activité un modèle prédit-il à partir de la structure chimique ? | Prédiction et incertitude pour une molécule. | La prédiction est limitée au domaine d'applicabilité et au jeu de données utilisés. |
| CFD hémodynamique | Comment le sang s'écoule-t-il dans une géométrie vasculaire et avec quelles conditions aux limites ? | Champs de vitesse, pression et contrainte de cisaillement pariétale. | La géométrie, le maillage, les conditions aux limites et les hypothèses du fluide influencent les champs. |
| Cinétique biochimique cellulaire | Comment les quantités de molécules ou les états d'un réseau évoluent-ils ? | Séries temporelles de concentrations, nombres de molécules ou états. | Le réseau et les paramètres doivent être établis. Une courbe ne donne pas une trajectoire spatiale de chaque molécule. |
| Simulation multicellulaire par agents | Comment des cellules individuelles interagissent-elles dans un tissu modélisé ? | Positions, états, divisions et morts de cellules simulées. | Les règles des agents et du milieu sont des hypothèses du modèle. |
| Monte Carlo / simulation stochastique | Quelle variabilité produit un mécanisme aléatoire ou une incertitude de paramètres ? | Plusieurs réalisations et une distribution de résultats. | Une réalisation n'est pas une trajectoire typique ni une observation. |

Ces catégories peuvent se combiner, mais elles ne sont pas interchangeables. Par exemple, une simulation PBPK peut inclure de la variabilité Monte Carlo. Une simulation de réaction–diffusion peut suivre des molécules dans l'espace. La classification `DATA / MODEL / ILLUSTRATION` reste obligatoire pour les objets et les mouvements du rendu.

## Décider de la forme du premier composant

| Si la question porte sur… | Premier composant à revoir | Donnée qui peut commander une animation | Livrable graphique principal |
| --- | --- | --- | --- |
| Une pose moléculaire | Site et ligand statiques, avec contacts vérifiables | Trajectoire issue d'une méthode dynamique distincte, si la question demande une voie de liaison | Blender 3D local et SVG des contacts |
| Une évolution atomique ou à gros grains | Même état moléculaire en vues Blender 2D et 3D | Topologie et trajectoire correspondante, avec temps et unités | Blender pour la relation spatiale ; SVG pour les mesures |
| Une concentration ou activité calculée | Compartiments ou réseau statiques | Série temporelle et règle de conversion en état visuel | SVG quantitatif ; Blender seulement si la disposition apporte une information |
| Une propriété prédite par QSAR | Structure et domaine d'applicabilité | Pas de trajectoire définie par une prédiction ponctuelle | SVG des prédictions et de leur incertitude |
| Un flux vasculaire | Géométrie, coupe et orientation vérifiées | Champs CFD temporels ou trajectoires de particules calculées | Blender 3D/coupes et SVG des profils |
| Des cellules simulées individuellement | Types et états cellulaires statiques | Positions et événements horodatés des agents | Blender pour les positions ; SVG pour les statistiques |
| Une variabilité stochastique | Un état et son mécanisme expliqués | Réalisations identifiées avec graine | SVG de distribution ; Blender si une réalisation spatiale est utile |

Dans le projet endomembranaire, les nouveaux composants ont des vues Blender **2D et 3D éditables** et des PNG sans texte. Le SVG est un export vectoriel séparé lorsque le message s'y prête ; il ne remplace pas ces deux vues. Construire et valider chaque composant statique avant de l'animer. Voir les [règles du projet](../projets/systeme-endomembranaire-v1/AGENTS.md) et les [exports attendus](../projets/systeme-endomembranaire-v1/systeme-endomembranaire-v1.md).

## Sources de méthode et code à consulter

| Domaine | Source primaire ou documentation officielle | Rôle pour le projet |
| --- | --- | --- |
| Docking | [AutoDock Vina : procédure de docking](https://autodock-vina.readthedocs.io/en/stable/docking_basic.html) et [code source](https://github.com/ccsb-scripps/AutoDock-Vina) | Définir récepteur, ligand, espace de recherche, score, poses et version. Examiner ensuite la validation de la pose pour le système précis. |
| PBPK | [Guide FDA sur le contenu des analyses PBPK](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/physiologically-based-pharmacokinetic-analyses-format-and-content-guidance-industry) et [documentation PK-Sim](https://docs.open-systems-pharmacology.org/v12/working-with-pk-sim/pk-sim-documentation) | Documenter la physiologie, les propriétés du composé, les hypothèses, les observations de comparaison et le domaine d'usage. |
| QSAR | [Principes de validation de l'OCDE](https://www.oecd.org/content/dam/oecd/en/topics/policy-sub-issues/assessment-of-chemicals/oecd-principles-for-the-validation-for-regulatory-purposes-of-quantitative-structure-activity-relationship-models.pdf) et [cadre d'évaluation OCDE](https://www.oecd.org/en/publications/q-sar-assessment-framework-guidance-for-the-regulatory-assessment-of-quantitative-structure-activity-relationship-models-and-predictions_d96118f6-en.html) | Définir le paramètre prédit, l'algorithme, les performances, le domaine d'applicabilité et l'interprétation. |
| CFD hémodynamique | [Documentation SimVascular](https://simvascular.github.io/documentation/index.html), [solveur et conditions aux limites](https://simvascular.github.io/documentation/flowsolver.html), [code source](https://github.com/SimVascular/SimVascular) | Relier la géométrie, les entrées/sorties et le solveur aux champs de débit. Utiliser des données anatomiques sans identité patient. |
| Réseaux biochimiques | [COPASI](https://copasi.org/) et [méthodes de simulation temporelle](https://copasi.org/Support/User_Manual/Methods/Time_Course_Calculation/) | Choisir ODE, simulation stochastique ou hybride selon les nombres de molécules et la question. |
| Systèmes multicellulaires | [PhysiCell et son code](https://github.com/MathCancer/PhysiCell) | Décrire explicitement les règles de croissance, d'interaction, de division et de mort des agents cellulaires. |
| Réaction–diffusion spatiale | [Documentation MCell/CellBlender](https://www.mcell.org/documentation/index.html) | Simuler le déplacement et les réactions de molécules dans une géométrie 3D avec des paramètres et une graine enregistrés. |

## Informations minimales avant une animation

Un manifeste de scène qui utilise une simulation DOIT nommer :

1. la question, l'échelle spatiale et l'échelle temporelle ;
2. la publication ou la base de données, le code, la version et les droits ;
3. les données d'entrée, leur provenance et les unités ;
4. les équations, règles ou paramètres qui déterminent le mouvement ;
5. la préparation des données et les conditions initiales ou aux limites ;
6. la calibration, les comparaisons aux observations et les limites de validité ;
7. les répétitions, la graine et les résumés de variabilité si le modèle est stochastique ;
8. le traitement effectué pour Blender et SVG, y compris les changements d'échelle et de vitesse ;
9. la correspondance des identifiants, états, couleurs et valeurs entre les deux vues Blender, les PNG et le SVG.

Pour la CFD, consigner aussi la géométrie, le maillage, le modèle du sang, les propriétés de paroi et les profils d'entrée et de sortie. Une ligne de courant décrit un champ calculé. Elle ne représente pas automatiquement la trajectoire d'une cellule sanguine.

Pour le docking, montrer les poses comme des hypothèses structurales. Une animation d'approche ou d'entrée du ligand est `ILLUSTRATION` si elle ne provient pas d'une méthode dynamique adaptée.

Pour le PBPK, montrer les compartiments et les courbes de concentration. Ne pas transformer une courbe de concentration en trajet individuel d'une molécule.

Pour la QSAR, montrer la structure utilisée et la valeur prédite avec son domaine d'applicabilité. Ne pas présenter la prédiction comme une mesure.

Pour les simulations stochastiques, montrer plusieurs répétitions ou une distribution lorsque la variabilité fait partie du message. Documenter la graine de toute réalisation montrée comme résultat de simulation.

Un projet concret utilise le [modèle de manifeste](../data/reference/manifests/simulation_visualization_template.yaml) et les recettes du [pipeline de production](PIPELINE_MODELES_BLENDER_SVG.md). Vérifier les données et les capacités locales avant de choisir un outil. Cette liste n'autorise pas une simulation décorative.
