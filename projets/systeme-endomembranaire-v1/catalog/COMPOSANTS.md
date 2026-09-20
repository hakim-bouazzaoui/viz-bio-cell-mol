# Découpage des composants — Système endomembranaire v1

## Principe

Le projet construit les composants statiques avant les animations. Chaque ligne correspond à un asset maître. Les plans de cours réutilisent ces assets sans en modifier la source.

L'index global des composants validés est [`assets/COMPOSANTS.md`](../../../assets/COMPOSANTS.md).

## Lot 1 — langage membranaire commun

| Ordre | Composant | Statut | Fonction | Modules utilisateurs |
|---:|---|---|---|---|
| 1 | `GN_PHOSPHOLIPID_BILAYER` | REVIEW_READY | Bicouche plane avec trois niveaux de détail ; extension courbe à valider ensuite | 2, 3, 5–21 |
| 1b | `GN_PHOSPHOLIPID_BILAYER_BIOLOGICAL` | VALIDATED | Variante organique détaillée ; feuillets indépendants, ondulation faible et formes lipidiques variées | 2, 3, 5–21 |
| 2 | `GN_MEMBRANE_SHELL` | REVIEW_READY | Enveloppe continue simplifiée ; vues fermée et en coupe | 0–5, 10–21 |
| 2b | `GN_LIPID_ENVELOPE` | VALIDATED | Enveloppe détaillée agrandie ; base réutilisable, vues fermée et en coupe | 2–5, 10–21 |
| 3 | `MODEL_VESICLE_GENERIC` | DRAFT | Vésicule fermée, lumière et orientation conservées | 2–4, 11, 13–21 |
| 4 | `MODEL_PROTEIN_TM_GENERIC` | DRAFT | Protéine transmembranaire pédagogique | 2–4, 7, 11–18, 21 |
| 5 | `MODEL_CARGO_SOLUBLE` | DRAFT | Cargo dans un espace luminal | 2, 3, 6, 11–21 |
| 6 | `MAT_SEM_CORE` | PLANNED | Palette et réponse lumineuse communes | tous |
| 7 | `TEMPLATE_SEM_COMPONENT` | PLANNED | Caméra, lumière et export transparent communs | tous |

La bicouche simple reste disponible. La variante biologique 0.1.0 a été acceptée par l'utilisateur le 20 septembre 2026. Son fichier maître est enregistré dans `assets/geometry_nodes/`. L'enveloppe membranaire réutilise ses matériaux et attend sa propre revue.

## Lot 2 — trafic vésiculaire

| Ordre | Composant | Fonction | Modules utilisateurs |
|---:|---|---|---|
| 8 | `GN_VESICLE_BUD` | Bourgeonnement illustratif avec topologie contrôlée | 3, 11, 13 |
| 9 | `GN_VESICLE_FUSION` | Fusion illustrative avec continuité luminale | 2, 3, 11, 14–21 |
| 10 | `MODEL_COAT_GENERIC` | Manteau générique et état déshabillé | 3, 11, 13 |
| 11 | `MODEL_RAB_EFFECTOR_GENERIC` | Reconnaissance et arrimage génériques | 3, 4, 11, 14–18 |
| 12 | `MODEL_SNARE_PAIR_GENERIC` | Appariement v/t-SNARE simplifié | 3, 4, 11, 14–18 |

## Lot 3 — axe RE–Golgi

| Ordre | Composant | Fonction | Modules utilisateurs |
|---:|---|---|---|
| 13 | `GN_ER_NETWORK` | Réseau continu de citernes et tubules | 0, 1, 5–9, 11 |
| 14 | `MODEL_NUCLEAR_ENVELOPE` | Double membrane continue avec le RE | 0, 1, 5 |
| 15 | `MODEL_RIBOSOME_GENERIC` | Ribosome pédagogique instanciable | 5–7 |
| 16 | `MODEL_TRANSLOCON_GENERIC` | Canal de translocation simplifié | 6, 7 |
| 17 | `MODEL_GOLGI_STACK` | Citernes cis, médianes, trans et RTG | 0, 10–13, 21 |
| 18 | `MODEL_ERGIC_GENERIC` | Compartiment intermédiaire RE–Golgi | 11 |

## Lot 4 — axe endosome–lysosome

| Ordre | Composant | Fonction | Modules utilisateurs |
|---:|---|---|---|
| 19 | `MODEL_ENDOSOME_EARLY` | Station de tri avec domaines tubulaires | 0, 14, 15 |
| 20 | `MODEL_ENDOSOME_LATE` | Compartiment acidifié en maturation | 0, 16, 17, 21 |
| 21 | `MODEL_MVB` | Corps multivésiculaire avec vésicules intraluminales | 17 |
| 22 | `MODEL_LYSOSOME_GENERIC` | Compartiment lysosomal générique | 0, 18–23 |
| 23 | `MODEL_AUTOPHAGOSOME` | Double membrane autophagique simplifiée | 19, 20 |

## Lot 5 — mécanismes spécifiques

| Ordre | Composant | Fonction | Modules utilisateurs |
|---:|---|---|---|
| 24 | `MODEL_GLYCAN_GENERIC` | Glycane pédagogique avec états distincts | 8, 12 |
| 25 | `MODEL_QC_CHAPERONE_GENERIC` | Contrôle qualité du RE | 8 |
| 26 | `MODEL_M6P_SYSTEM` | Enzyme, marque M6P et récepteur | 21 |
| 27 | `MODEL_LDL_LDLR_SYSTEM` | LDL, LDLR et dissociation endosomale | 15 |
| 28 | `MODEL_ERAD_GENERIC` | Rétrotranslocation et dégradation simplifiées | 8 |

## Ordre de validation

Pour chaque composant :

1. produire un rendu statique sans texte ;
2. contrôler la morphologie et la topologie ;
3. contrôler l'identité graphique ;
4. obtenir la validation humaine ;
5. enregistrer le `.blend` maître dans `assets/` ;
6. indexer la version et les liens dans `assets/COMPOSANTS.md` ;
7. seulement ensuite, l'utiliser dans une animation.

Les animations suivent l'ordre des modules du cours. Elles assemblent ces composants et ajoutent les mouvements `ILLUSTRATION` nécessaires au mécanisme.
