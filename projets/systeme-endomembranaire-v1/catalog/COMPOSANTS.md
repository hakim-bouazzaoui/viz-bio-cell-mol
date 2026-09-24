# Découpage des composants — Système endomembranaire v1

## Principe

Le projet construit les composants statiques avant les animations. Chaque ligne correspond à un asset maître. Les plans de cours réutilisent ces assets sans en modifier la source.

L'index global des composants validés est [`assets/COMPOSANTS.md`](../../../assets/COMPOSANTS.md).

Le registre machine des fichiers publiés est [`PUBLICATION.yaml`](PUBLICATION.yaml). Il sépare les fichiers validés, les fichiers prêts pour revue et les fichiers locaux bloqués par une licence absente.

## Lot 1 — langage membranaire commun

| Ordre | Composant | Statut | Fonction | Modules utilisateurs |
|---:|---|---|---|---|
| 1 | `GN_PHOSPHOLIPID_BILAYER` | REVIEW_READY | Bicouche plane avec trois niveaux de détail ; extension courbe à valider ensuite | 2, 3, 5–21 |
| 1b | `GN_PHOSPHOLIPID_BILAYER_BIOLOGICAL` | VALIDATED | Variante organique détaillée ; feuillets indépendants, ondulation faible et formes lipidiques variées | 2, 3, 5–21 |
| 2 | `GN_MEMBRANE_SHELL` | REVIEW_READY | Enveloppe continue simplifiée ; vues fermée et en coupe | 0–5, 10–21 |
| 2b | `GN_LIPID_ENVELOPE` | VALIDATED | Enveloppe détaillée agrandie ; base réutilisable, vues fermée et en coupe | 2–5, 10–21 |
| 3 | `MODEL_VESICLE_GENERIC` | DRAFT | Vésicule fermée, lumière et orientation conservées | 2–4, 11, 13–21 |
| 3b | [MODEL_VESICLE_TEXTBOOK_3D](components/MODEL_VESICLE_TEXTBOOK_3D.yaml) | REVIEW_READY | Vraie géométrie Blender, bicouche en coupe et style graphique 2D | 2–4 |
| 4 | `MODEL_PROTEIN_TM_GENERIC` | DEPRECATED | Essai en haltère rejeté ; représentation à un passage à reprendre | 2–4, 7, 11–18, 21 |
| 4b | `DATA_AQP1_1FQY` | REVIEW_READY | Exemple structural multipasse en rubans ; coupe frontale pédagogique | 7 |
| 4c | [MODEL_SINGLE_PASS_TEXTBOOK](components/MODEL_SINGLE_PASS_TEXTBOOK.yaml) | REVIEW_READY | Chaîne générique à une traversée, sources Blender 2D et 3D | 2, 7 |
| 4d | [MODEL_MULTI_PASS_TEXTBOOK](components/MODEL_MULTI_PASS_TEXTBOOK.yaml) | 3D VALIDATED ; 2D REVIEW_READY | Chaîne à trois segments hydrophobes verts, sources Blender 2D et 3D | 7 |
| 5 | `MODEL_CARGO_SOLUBLE` | DRAFT | Cargo dans un espace luminal | 2, 3, 6, 11–21 |
| 5b | [MODEL_CARGO_SOLUBLE_TEXTBOOK](components/MODEL_CARGO_SOLUBLE_TEXTBOOK.yaml) | REVIEW_READY | Symbole 3D bleu de cargo soluble ; aucune conformation moléculaire revendiquée | 2, 3, 6, 11–21 |
| 6 | `MAT_SEM_CORE` | PLANNED | Palette et réponse lumineuse communes | tous |
| 7 | `TEMPLATE_SEM_COMPONENT` | PLANNED | Caméra, lumière et export transparent communs | tous |

La bicouche simple reste disponible. La variante biologique 0.1.0 a été acceptée par l'utilisateur le 20 septembre 2026. Son fichier maître est enregistré dans `assets/geometry_nodes/`. L'enveloppe membranaire réutilise ses matériaux et attend sa propre revue.

## Lot 2 — trafic vésiculaire

| Ordre | Composant | Fonction | Modules utilisateurs |
|---:|---|---|---|
| 8 | `GN_VESICLE_BUD` | Bourgeonnement illustratif avec topologie contrôlée | 3, 11, 13 |
| 8b | [MODEL_BUD_TEXTBOOK](components/MODEL_BUD_TEXTBOOK.yaml) — VALIDATED | Tranche 3D statique ; col ouvert et continuité luminale | 3 |
| 8c | [MODEL_BUD_VOLUME_TEXTBOOK](components/MODEL_BUD_VOLUME_TEXTBOOK.yaml) — VALIDATED | Variante volumique du profil validé ; secteur de coupe avant | 3 |
| 8d | [MODEL_POST_SCISSION_TEXTBOOK](components/MODEL_POST_SCISSION_TEXTBOOK.yaml) — VALIDATED | État statique après scission ; lumières séparées | 3 |
| 8e | [MODEL_POST_SCISSION_2D](components/MODEL_POST_SCISSION_2D.yaml) — VALIDATED | Variante frontale 2D après scission, source Blender | 3 |
| 9 | `GN_VESICLE_FUSION` | Fusion illustrative avec continuité luminale | 2, 3, 11, 14–21 |
| 9b | [MODEL_FUSION_PORE_TEXTBOOK](components/MODEL_FUSION_PORE_TEXTBOOK.yaml) — REVIEW_READY | Pore ouvert, vues 2D et 3D du même état statique | 2, 3 |
| 9c | [MODEL_POST_FUSION_TEXTBOOK](components/MODEL_POST_FUSION_TEXTBOOK.yaml) — VALIDATED | Après fusion complète, cargo dans le compartiment receveur, vues 2D et 3D | 2, 3 |
| 9d | [MODEL_APPROACH_TEXTBOOK](components/MODEL_APPROACH_TEXTBOOK.yaml) — REVIEW_READY | Approche avant contact, cargo enfermé, vues 2D et 3D | 2, 3 |
| 10 | `MODEL_COAT_GENERIC` | Manteau générique et état déshabillé | 3, 11, 13 |
| 10b | [MODEL_COAT_GENERIC_TEXTBOOK](components/MODEL_COAT_GENERIC_TEXTBOOK.yaml) — VALIDATED | Revêtement cytosolique abstrait, composant séparé et aperçu sur vésicule | 3 |
| 11 | [MODEL_RAB_EFFECTOR_GENERIC](components/MODEL_RAB_EFFECTOR_GENERIC.yaml) — VALIDATED | Arrimage générique avant fusion, vues 2D et 3D | 3, 4, 11, 14–18 |
| 12 | [MODEL_SNARE_PAIR_GENERIC](components/MODEL_SNARE_PAIR_GENERIC.yaml) — REVIEW_READY | Appariement v/t-SNARE, vues 2D et 3D ; cœur structural 1SFC et ancrages schématiques | 3, 4, 11, 14–18 |
| 12b | [MODEL_SNARE_PAIR_SCHEMATIC](components/MODEL_SNARE_PAIR_SCHEMATIC.yaml) — VALIDATED | Variante simplifiée 2D et 3D ; partenaires séparés puis appariés, code bleu/corail | 3, 4, 11, 14–18 |

## Lot 3 — axe RE–Golgi

| Ordre | Composant | Fonction | Modules utilisateurs |
|---:|---|---|---|
| 13 | `GN_ER_NETWORK` | Réseau continu de citernes et tubules | 0, 1, 5–9, 11 |
| 13b | [MODEL_ER_LOBES_TEXTBOOK](components/MODEL_ER_LOBES_TEXTBOOK.yaml) — DEPRECATED | Essai rejeté par l'utilisateur. Ne pas réutiliser. | — |
| 13c | [MODEL_ER_PROVIDED](components/MODEL_ER_PROVIDED.yaml) — VALIDATED, 0.1.2 | Ribosomes internes rétablis après vérification scientifique ; 0.1.1 obsolète | 0, 1, 5–9, 11 |
| 13d | [MODEL_ER_CONVENTIONAL_SECTION](components/MODEL_ER_CONVENTIONAL_SECTION.yaml) — VALIDATED | Coupe 2D conventionnelle associée au modèle 3D ; lumière et membranes distinctes | 0, 1, 5–9, 11 |
| 14 | [MODEL_NUCLEAR_ENVELOPE](components/MODEL_NUCLEAR_ENVELOPE.yaml) — VALIDATED | Version simple : double membrane et pore abstrait ; raccord au RE à traiter lors de l'assemblage | 0, 1, 5 |
| 14b | [MODEL_NUCLEAR_ENVELOPE_LIPIDS](components/MODEL_NUCLEAR_ENVELOPE_LIPIDS.yaml) — VALIDATED | Variante détaillée : deux bicouches et phospholipides identifiables, en 2D et 3D | 0, 1, 5 |
| 15 | [MODEL_RIBOSOME_GENERIC](components/MODEL_RIBOSOME_GENERIC.yaml) — VALIDATED | Ribosome humain 80S, surface simplifiée issue de 4UG0 ; vues 2D et 3D | 5–7 |
| 15b | [DATA_RIBOSOME_4UG0](components/DATA_RIBOSOME_4UG0.yaml) — VALIDATED | Structure atomique directe Molecular Nodes ; vue 3D et projection frontale | 5–7 |
| 16 | [MODEL_TRANSLOCON_GENERIC](components/MODEL_TRANSLOCON_GENERIC.yaml) — VALIDATED | Sec61 fermé, symbole en coupe 2D et 3D dans la bicouche ; bouchon visible | 6, 7 |
| 17 | [MODEL_GOLGI_PROVIDED](components/MODEL_GOLGI_PROVIDED.yaml) — REVIEW_READY | Modèle fourni par l'utilisateur ; adaptation 3D et projection 2D de manuel | 0, 10–13, 21 |
| 18 | [MODEL_ERGIC_GENERIC](components/MODEL_ERGIC_GENERIC.yaml) — REVIEW_READY | Amas tubulo-vésiculaire pléomorphe, avec vues 2D et 3D sans texte | 11 |

## Lot 4 — axe endosome–lysosome

| Ordre | Composant | Fonction | Modules utilisateurs |
|---:|---|---|---|
| 19 | [MODEL_ENDOSOME_EARLY](components/MODEL_ENDOSOME_EARLY.yaml) — VALIDATED, 0.2.0 | Domaine vacuolaire et deux tubules avec lumière continue ; coupe 2D issue de la géométrie 3D. Version 0.1.0 rejetée. | 0, 14, 15 |
| 20 | [MODEL_ENDOSOME_LATE](components/MODEL_ENDOSOME_LATE.yaml) — REVIEW_READY, 0.1.0 | Endosome tardif multivésiculaire ; une membrane limitante et des vésicules internes. Vues 2D et 3D sans texte. | 0, 16, 17, 21 |
| 21 | `MODEL_MVB` | Vue complémentaire de la formation des vésicules intraluminales ; réutiliser l'endosome tardif. Le MVB n'est pas une étape obligatoirement distincte. | 17 |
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
