# Système endomembranaire v1

## Brief scientifique, pédagogique et technique pour Astra dans Blender

**Statut :** PRÊT POUR PROTOTYPAGE - production autorisée, validation scientifique obligatoire

**Projet :** banque modulaire d'illustrations et d'animations sur le système endomembranaire

**Public présumé :** étudiants PASS/LAS ou premier cycle en sciences de la santé

**Usages principaux :** refaire les diapositives, composer un cours différent et construire des supports d'enseignement dirigé

**Supports finaux :** diapositives 16:9, figures statiques, micro-animations, exercices guidés et séquences vidéo courtes

**Langue des labels :** français

**Moteur de rendu par défaut :** EEVEE

---

## Finalité centrale

Le résultat principal n'est pas un film unique ni une copie visuelle du cours actuel. Le résultat principal est une **banque d'assets pédagogiques modulaires**.

Cette banque DOIT permettre de :

1. remplacer progressivement les anciennes illustrations du cours ;
2. recomposer une diapositive sans reconstruire une scène ;
3. modifier l'ordre et le niveau de détail d'un cours ;
4. créer une version courte ou longue d'une même explication ;
5. construire un enseignement dirigé avec des étapes, des questions et des corrections ;
6. réutiliser un organite, une membrane, un cargo ou une animation dans plusieurs séquences ;
7. exporter une version sans texte pour ajouter les labels dans PowerPoint ;
8. produire des variantes sans modifier l'asset maître.

Chaque module DOIT donc être autonome, paramétrique et combinable. Astra DOIT privilégier des composants réutilisables à une scène monolithique.

---

## 1. Instructions impératives pour Astra

Avant toute création, lire et appliquer :

- `AGENTS.md` ;
- `docs/VISUAL_COMMUNICATION_STYLE.md` ;
- `docs/SCIENTIFIC_VISUALIZATION_RULES.md` ;
- `docs/REVIEW_CHECKLIST.md` ;
- `docs/ASSET_LIBRARY_SPEC.md`.

Ce document définit un projet pédagogique. Il ne remplace pas les règles générales du dépôt.

Astra DOIT :

1. préserver les fichiers sources du cours ;
2. travailler dans une scène ou une copie dédiée au projet ;
3. enregistrer les scripts importants dans le dossier du projet ou dans `scripts/` après validation ;
4. classer chaque élément important en `DATA`, `MODEL` ou `ILLUSTRATION` ;
5. utiliser les préfixes de nommage du dépôt ;
6. produire une représentation minimale suffisante ;
7. conserver une seule idée principale par plan ;
8. utiliser la 3D uniquement lorsqu'elle explique une topologie, un volume, une orientation ou un changement spatial ;
9. utiliser une vue orthographique ou 2.5D lorsqu'elle explique mieux le mécanisme ;
10. demander une validation humaine avant de marquer un asset ou une scène `VALIDATED`.

Astra NE DOIT PAS :

- modifier les documents généraux du dépôt ;
- modifier le PDF ou les vidéos sources ;
- inventer une structure moléculaire ;
- inventer une trajectoire biologique et la présenter comme une simulation ;
- ajouter des particules, du glow, du bloom ou une profondeur de champ décorative ;
- faire flotter ou vibrer des organites pour rendre la scène plus vivante ;
- utiliser un matériau photoréaliste qui suggère une précision absente des données ;
- afficher simultanément toutes les voies du système endomembranaire dans chaque plan ;
- utiliser une couleur comme seul moyen de distinguer deux catégories ;
- représenter la lumière d'un compartiment comme du cytosol.

---

## 2. Sources du projet

### 2.1 Support principal

- Fichier versionné dans le projet : `sources/SEM2026-27.pdf`
- Copie locale d'origine : `/Users/hakimbouazzaoui/Downloads/SEM2026-27.pdf`
- Type : support de cours de 117 pages.
- Auteur indiqué : Pr S. Delbecq.
- Rôle : source pédagogique principale.
- Statut : document de cours, pas source primaire pour les détails scientifiques.

### 2.2 Vidéo principale

- Fichier local : `/Users/hakimbouazzaoui/Downloads/720p_Adhoc_20260911-095300Z_S1R1_2026-09-11_13-30-23.499532.mp4`
- Durée totale : environ 2 h 12.
- Partie utile : environ 00:00 à 01:55.
- Contenu : origine, principes généraux, transport vésiculaire, réticulum endoplasmique, Golgi et introduction aux endosomes.
- Rôle : identifier les explications orales, les priorités et les exemples donnés par l'enseignant.

### 2.3 Vidéo de continuation

- Fichier local : `/Users/hakimbouazzaoui/Downloads/720p_UE3_DELBECQ_20260915-080146Z_S1R1_2026-09-15_12-04-30.713912.mp4`
- Durée totale : environ 1 h 48.
- Partie utile pour ce projet : environ 00:00 à 00:35.
- Contenu : maturation des endosomes, corps multivésiculaires, exosomes, recyclage, transcytose, lysosomes, autophagie, adressage M6P et pathologies lysosomales.
- Rôle : préciser les messages oraux de la fin du chapitre.

### 2.4 Règle de provenance

Le PDF du cours a été ajouté au projet sur demande explicite. Avant de rendre le dépôt public, vérifier que les droits permettent sa diffusion. Les vidéos restent des références locales et NE DOIVENT PAS être copiées dans Git sans nouvelle décision explicite.

Les éléments scientifiques précis utilisés dans une scène finale DOIVENT être reportés dans un manifeste. Toute mise à jour scientifique qui dépasse le contenu du cours DOIT avoir une source identifiable.

---

## 3. Lecture pédagogique du cours

### 3.1 Fil directeur oral

Le cours suit principalement le devenir des protéines dans les compartiments cellulaires.

Le fil directeur est :

```text
synthèse d'une protéine
        ↓
adressage au réticulum endoplasmique
        ↓
translocation et acquisition d'une topologie
        ↓
repliement et modifications
        ↓
transport vers le Golgi
        ↓
maturation et tri
        ↓
sécrétion, membrane plasmique, endosome ou lysosome
        ↓
recyclage, dégradation ou fonction spécialisée
```

Cette continuité DOIT guider les nouvelles illustrations. Les compartiments ne doivent pas être enseignés comme des objets indépendants.

### 3.2 Deux concepts transversaux prioritaires

#### Concept A - Équivalence topologique

La lumière du réticulum endoplasmique, du Golgi, des vésicules, des endosomes et des lysosomes est topologiquement équivalente au milieu extracellulaire.

Conséquences visuelles :

- le côté luminal d'une protéine transmembranaire reste luminal pendant le trafic ;
- ce côté devient extracellulaire après fusion avec la membrane plasmique ;
- une vésicule ne retourne pas une protéine transmembranaire ;
- un bourgeonnement vers la lumière d'un endosome place les domaines cytosoliques dans une vésicule intraluminale.

Cette règle DOIT être visible et répétée dans plusieurs modules.

#### Concept B - Flux avec tri et recyclage

Le trafic n'est pas un trajet linéaire unique.

Il combine :

- un flux antérograde ;
- un flux rétrograde ;
- des voies de recyclage ;
- des voies de rétention ;
- des voies de dégradation ;
- des voies de sécrétion constitutive ou régulée.

Les flèches DOIVENT avoir une signification stable. Une flèche ne doit jamais signifier simultanément transport, activation et transformation.

### 3.3 Priorités exprimées oralement

Les vidéos insistent sur les points suivants :

1. suivre les protéines à travers les compartiments ;
2. comprendre l'orientation membranaire ;
3. comprendre la spécificité du ciblage vésiculaire ;
4. distinguer adressage, rétention, recyclage et dégradation ;
5. comprendre que les compartiments sont dynamiques ;
6. comprendre que la maturation endosomale associe acidification et changement d'identité ;
7. comprendre l'intérêt économique du recyclage des récepteurs ;
8. comprendre le principe du signal mannose-6-phosphate sans surcharger le détail chimique ;
9. comprendre que le trafic vésiculaire déplace à la fois le contenu luminal, les lipides et les protéines membranaires ;
10. comprendre qu'un signal porté par un cargo luminal doit être relié au manteau cytosolique par un récepteur transmembranaire ou un adaptateur ;
11. comprendre que les flux antérograde et rétrograde participent au bilan de membrane et au maintien des compartiments ;
12. relier les défauts lysosomaux à une accumulation progressive de matériel.

Les nombres de membres des familles Rab ou SNARE ne sont pas une priorité pédagogique. Les nombres utilisés pour donner un ordre de grandeur de surface ou de volume cellulaire ne sont pas à mémoriser. Pour la N-glycosylation, retenir les grandes étapes, la présence de mannoses et le transfert en bloc. La stœchiométrie détaillée du précurseur ne doit apparaître que dans une version avancée.

---

## 4. Objectifs d'apprentissage

À la fin de la séquence, l'étudiant DOIT pouvoir :

1. définir le système endomembranaire ;
2. nommer ses compartiments principaux ;
3. expliquer l'équivalence topologique entre lumière et milieu extracellulaire ;
4. décrire les étapes générales d'un transport vésiculaire ;
5. expliquer le rôle général des manteaux, Rab et SNARE ;
6. distinguer flux antérograde, flux rétrograde et recyclage ;
7. expliquer comment une protéine soluble entre dans le réticulum endoplasmique ;
8. expliquer comment la topologie d'une protéine transmembranaire est établie ;
9. citer les principales fonctions du réticulum endoplasmique ;
10. expliquer le rôle du contrôle qualité du repliement ;
11. décrire l'organisation cis-médiane-trans du Golgi ;
12. relier la compartimentation du Golgi aux étapes de maturation ;
13. distinguer sécrétion constitutive et sécrétion régulée ;
14. présenter l'endosome précoce comme une station de tri ;
15. expliquer le recyclage du récepteur LDL ;
16. expliquer la maturation d'un endosome précoce en compartiment tardif ;
17. expliquer la formation des vésicules intraluminales ;
18. distinguer une vésicule intraluminale d'un exosome libéré ;
19. décrire les propriétés fonctionnelles d'un lysosome ;
20. citer les voies qui alimentent la dégradation lysosomale ;
21. expliquer le principe de l'autophagie ;
22. expliquer l'adressage des hydrolases par le mannose-6-phosphate ;
23. relier un défaut lysosomal à une surcharge ou à une inflammation.

---

## 5. Périmètre et niveau de détail

### 5.1 Contenu inclus

- origine pédagogique de la compartimentation eucaryote ;
- carte du système endomembranaire ;
- transport vésiculaire ;
- topologie membranaire ;
- manteaux vésiculaires ;
- Rab, effecteurs et SNARE ;
- réticulum endoplasmique rugueux et lisse ;
- translocation co-traductionnelle ;
- protéines solubles et transmembranaires ;
- N-glycosylation, ancrage GPI, repliement et contrôle qualité ;
- synthèse et distribution de lipides ;
- appareil de Golgi ;
- glycosylation et sulfoconjugaison ;
- tri au réseau trans-golgien ;
- sécrétion constitutive et régulée ;
- endosomes, recyclage et transcytose ;
- maturation endosomale ;
- corps multivésiculaires et exosomes ;
- lysosomes, autophagie et adressage M6P ;
- fonctions spécialisées et exemples pathologiques.

### 5.2 Contenu non prioritaire

- simulation quantitative du trafic ;
- cinétique réelle de fusion membranaire ;
- structure atomique de toutes les protéines ;
- liste exhaustive des Rab, SNARE, adaptateurs et sous-unités ESCRT ;
- détail complet de toutes les glycosyltransférases ;
- représentation exhaustive de toutes les maladies lysosomales ;
- photoréalisme du cytoplasme.

### 5.3 Niveaux de lecture

Chaque asset complexe DEVRAIT proposer :

- `PREVIEW_LOW` : géométrie légère et sans texte secondaire ;
- `TEACHING` : niveau utilisé dans le cours ;
- `FINAL_HIGH` : contours propres et détails locaux utiles au rendu final.

Le niveau `TEACHING` est la référence scientifique et pédagogique.

---

## 6. Corrections et précautions scientifiques

Les illustrations nouvelles ne doivent pas reproduire automatiquement les limites ou conventions anciennes du support.

### 6.1 Origine du système endomembranaire

L'invagination d'une membrane ancestrale est un `MODEL` évolutif simplifié. Ne pas la présenter comme une observation directe ou comme un scénario unique définitivement établi.

### 6.2 Cavéosomes

Le terme « cavéosome » est historique et ne doit pas être représenté comme un organite universel autonome. Préférer « voie caveolaire » ou « compartiment endosomal associé à l'endocytose caveolaire » si ce contenu est conservé.

### 6.3 Transport intra-Golgi

Ne pas présenter un seul mécanisme comme exclusif. La maturation des citernes et le transport vésiculaire ou tubulaire peuvent contribuer au trafic. Le niveau débutant peut montrer une progression cis vers trans sans affirmer un mécanisme unique.

### 6.4 Lipides du réticulum endoplasmique

Pour l'équilibrage des phospholipides entre les deux feuillets du réticulum endoplasmique, employer « scramblase » lorsque le mécanisme représenté est non sélectif. Ne pas utiliser « flippase » comme terme universel.

### 6.5 Corps multivésiculaires et exosomes

Une vésicule dans la lumière d'un endosome est une **vésicule intraluminale**. Elle devient un **exosome** après libération dans le milieu extracellulaire. Ne pas appeler toutes les vésicules intraluminales « exosomes ».

### 6.6 Autophagie

Un autophagosome possède une double membrane. Après fusion, le compartiment fonctionnel est un autolysosome. La membrane interne et le matériel séquestré sont dégradés. Ne pas montrer une conversion instantanée arbitraire de deux membranes en une seule.

### 6.7 Transcytose des anticorps maternels

Le transport par FcRn dépend de l'espèce, du tissu et du stade du développement. Pour un cours humain général, préférer une transcytose épithéliale générique ou préciser le contexte biologique. Ne pas affirmer que le transfert systémique postnatal d'IgG par l'intestin est le mécanisme principal chez l'humain.

### 6.8 Adressage M6P

Le signal M6P n'est pas ajouté par une kinase classique directement sur le mannose.

Représenter :

1. reconnaissance d'un patch conformationnel de l'hydrolase ;
2. action de la GlcNAc-1-phosphotransférase ;
3. retrait du GlcNAc par l'enzyme d'exposition ;
4. exposition du mannose-6-phosphate ;
5. liaison au récepteur M6P dans le réseau trans-golgien ;
6. livraison à un endosome ;
7. dissociation favorisée par le pH ;
8. recyclage du récepteur.

### 6.9 Lysosome végétal

La vacuole lytique végétale est fonctionnellement apparentée au lysosome. Ne pas la présenter comme strictement identique à un lysosome animal.

### 6.10 Échelles et temps

Les tailles relatives, distances, vitesses et nombres d'objets seront simplifiés. Toute scène montrant plusieurs échelles DOIT indiquer « représentation schématique - tailles et temps non respectés ».

---

## 7. Système visuel commun

### 7.1 Style général

Utiliser un style 2.5D ou 3D orthographique, propre et lisible.

Caractéristiques attendues :

- fond clair légèrement chaud ou gris très pâle ;
- membranes mates ;
- contours visibles ;
- lumière douce sans ambiance dramatique ;
- ombres légères uniquement pour séparer les plans ;
- profondeur de champ désactivée ;
- caméra fixe dans la majorité des plans ;
- labels courts ;
- légende stable ;
- zones libres pour le texte PowerPoint.

### 7.2 Code couleur proposé

La couleur ne doit jamais être le seul code.

| Élément | Couleur proposée | Code secondaire |
|---|---|---|
| Cytosol | beige-gris très clair | texture neutre uniforme |
| Milieu extracellulaire | bleu très pâle | label direct |
| Lumière des compartiments | même famille que le milieu extracellulaire | motif discret de points |
| Membrane | bleu-gris moyen | double contour |
| Réticulum endoplasmique | bleu pétrole | forme réticulaire |
| Golgi cis | cyan | label `cis` |
| Golgi médian | turquoise | label `médian` |
| Golgi trans/RTG | vert-bleu | label `trans/RTG` |
| Endosome précoce | jaune ocre | label + forme tubulo-vésiculaire |
| Endosome tardif | orange | label + corps intraluminaux |
| Lysosome | magenta sombre ou violet | pictogramme hydrolase + pH |
| Cargo soluble | blanc ou crème avec contour | forme ronde |
| Protéine transmembranaire | bleu foncé | orientation N/C visible |
| Signal d'adressage | accent rouge limité | symbole géométrique |
| Recyclage | bleu | flèche double ou boucle |
| Dégradation | violet | fragmentation contrôlée |
| Transport antérograde | vert | flèche pleine |
| Transport rétrograde | orange | flèche en tirets |

Tester la palette avec une simulation de deutéranopie et de protanopie.

### 7.3 Grammaire des flèches

| Forme | Signification unique |
|---|---|
| Flèche pleine droite | transport d'un compartiment vers un autre |
| Flèche en tirets | retour ou recyclage |
| Flèche courbe courte | bourgeonnement ou fusion locale |
| Flèche double | échange réversible lorsque le mécanisme le permet |
| Barre terminale | inhibition |
| Bordure pulsée une fois | sélection pédagogique, pas activation biologique |

### 7.4 Représentation du pH

Ne pas utiliser un glow.

Utiliser :

- une petite jauge `pH` ;
- un nombre approximatif ;
- une variation de teinte légère dans la lumière ;
- un symbole de pompe à protons lorsque nécessaire.

### 7.5 Texte à l'écran

- Maximum recommandé : 8 à 12 mots par label.
- Maximum recommandé : 3 labels simultanés dans une micro-animation.
- Utiliser le vocabulaire exact du cours.
- Développer un acronyme à sa première apparition.
- Afficher `N` et `C` uniquement lorsque la topologie est le message principal.

---

## 8. Architecture des livrables

Le projet doit produire une bibliothèque modulaire.

### 8.0 Contrat de modularité

Chaque asset maître DOIT :

- avoir un identifiant stable ;
- avoir une fonction pédagogique unique et explicite ;
- être utilisable seul ou dans une scène composée ;
- séparer la géométrie, les matériaux, les labels et l'animation ;
- exposer les paramètres utiles dans Blender ou Geometry Nodes ;
- proposer une version avec labels et une version sans labels ;
- proposer une image statique cohérente avec l'animation ;
- éviter les dépendances cachées à une caméra, une scène ou un fichier externe ;
- documenter les simplifications scientifiques ;
- indiquer les modules qui le réutilisent.

Les paramètres communs DEVRAIENT inclure, selon l'asset :

- niveau de détail ;
- visibilité des couches ;
- état fonctionnel ;
- couleur pédagogique ;
- densité d'objets ;
- nombre de cargos ;
- vitesse illustrative ;
- affichage des labels ;
- langue des labels ;
- format de cadrage ;
- fond opaque ou transparent.

### 8.0.1 Trois modes pédagogiques

Chaque module prioritaire DEVRAIT pouvoir produire trois variantes à partir des mêmes assets :

1. `COURS` : explication directe, labels et mécanisme complet ;
2. `ED_QUESTION` : certains labels ou certaines étapes sont masqués pour faire raisonner les étudiants ;
3. `ED_CORRECTION` : les réponses apparaissent progressivement avec une justification courte.

Une variante d'enseignement dirigé ne doit pas être une simple image amputée. Elle DOIT poser une tâche identifiable, par exemple ordonner des étapes, prédire une orientation, choisir une destination ou diagnostiquer une erreur.

### 8.1 Figures statiques prioritaires

1. carte générale du système endomembranaire ;
2. équivalence topologique ;
3. cycle générique de transport vésiculaire ;
4. spécificité Rab-SNARE ;
5. organisation du réticulum endoplasmique ;
6. translocation d'une protéine soluble ;
7. insertion d'une protéine transmembranaire ;
8. contrôle qualité du réticulum endoplasmique ;
9. organisation cis-médiane-trans du Golgi ;
10. flux antérograde et rétrograde ;
11. tri dans le réseau trans-golgien ;
12. endosome précoce comme station de tri ;
13. recyclage du récepteur LDL ;
14. maturation endosomale ;
15. formation d'un corps multivésiculaire ;
16. voies d'entrée vers le lysosome ;
17. autophagie ;
18. adressage M6P ;
19. fonctions spécialisées du lysosome ;
20. mécanismes généraux de surcharge lysosomale.

### 8.2 Micro-animations prioritaires

Produire des clips autonomes de 15 à 45 secondes. Chaque clip doit pouvoir être arrêté sur une image claire.

1. conservation de l'orientation membranaire ;
2. bourgeonnement, déshabillage, transport, arrimage et fusion ;
3. reconnaissance Rab-effecteur puis appariement SNARE ;
4. translocation co-traductionnelle dans le RE ;
5. insertion d'une protéine à une traversée ;
6. N-glycosylation dans le RE ;
7. contrôle qualité et ERAD ;
8. flux RE-ERGIC-Golgi et retour COPI ;
9. maturation d'une glycoprotéine dans le Golgi ;
10. sécrétion constitutive et régulée ;
11. recyclage LDL/LDLR ;
12. maturation endosomale Rab5 vers Rab7 ;
13. formation des vésicules intraluminales ;
14. libération d'exosomes ;
15. formation d'un autophagosome et d'un autolysosome ;
16. cycle du récepteur M6P.

### 8.3 Durée totale recommandée

Ne pas produire immédiatement un film unique de plus de 10 minutes.

Produire d'abord :

- 16 micro-animations ;
- 20 figures statiques ;
- une carte générale interactive dans Blender ;
- une compilation optionnelle de 8 à 12 minutes après validation des modules.

---

## 9. Storyboard scientifique détaillé

## Module 0 - Carte générale

### Objectif

Identifier les compartiments et les grandes directions du trafic.

### Message principal

Le système endomembranaire est un réseau de compartiments qui échangent des membranes et des cargos.

### Représentation

Vue orthographique d'une cellule simplifiée en coupe.

Afficher :

- enveloppe nucléaire ;
- RE rugueux et lisse ;
- ERGIC ;
- Golgi cis, médian et trans ;
- vésicules sécrétoires ;
- membrane plasmique ;
- endosome précoce ;
- endosome tardif ;
- lysosome.

### Animation

Révéler une route à la fois. Ne jamais faire circuler toutes les vésicules en même temps.

### Classe

`MODEL` pour les compartiments. `ILLUSTRATION` pour les flèches et transitions.

### Risques

- tailles non respectées ;
- distances non respectées ;
- impression d'un circuit fermé rigide ;
- confusion entre proximité graphique et interaction directe.

---

## Module 1 - Origine et compartimentation

### Objectif

Introduire l'intérêt fonctionnel de la compartimentation.

### Message principal

Une membrane interne permet de séparer des environnements physico-chimiques et de concentrer des fonctions.

### Plans

1. cellule ancestrale pédagogique ;
2. invagination membranaire ;
3. compartiment interne continu ;
4. comparaison avec l'endosymbiose mitochondriale.

### Mise en garde

Afficher `modèle évolutif simplifié`. Ne pas représenter une chronologie démontrée image par image.

---

## Module 2 - Équivalence topologique

### Objectif

Faire comprendre le concept le plus transversal du cours.

### Message principal

Le côté luminal d'une membrane reste luminal pendant le transport et devient extracellulaire après exocytose.

### Animation recommandée

1. placer une protéine transmembranaire dans une membrane donneuse ;
2. marquer le domaine cytosolique par un triangle et le domaine luminal par un cercle ;
3. faire bourgeonner une vésicule ;
4. transporter la vésicule ;
5. fusionner avec une membrane receveuse ;
6. montrer que les symboles n'ont pas changé de côté ;
7. fusionner ensuite avec la membrane plasmique ;
8. remplacer le label `luminal` par `extracellulaire`.

### Caméra

Vue orthographique fixe. Utiliser une coupe de membrane.

### Interdit

- rotation de la vésicule qui masque la topologie ;
- inversion graphique de la protéine ;
- caméra orbitale.

---

## Module 3 - Cycle générique de transport vésiculaire

### Objectif

Décomposer le transport en étapes fonctionnelles.

### Étapes

1. sélection du cargo ;
2. recrutement d'un manteau ;
3. courbure et bourgeonnement ;
4. scission ;
5. déshabillage ;
6. transport cytosolique ;
7. arrimage ;
8. fusion ;
9. recyclage des composants.

### Règle visuelle

Une étape active à la fois. Les étapes précédentes deviennent grisées, pas invisibles.

Suivre en parallèle trois éléments pendant le cycle :

- un cargo soluble dans la lumière ;
- une protéine transmembranaire avec son orientation ;
- une petite zone de membrane donneuse.

Si le cargo soluble porte un signal de tri luminal, montrer un récepteur transmembranaire ou un adaptateur qui transmet l'information au manteau cytosolique. Ne pas montrer un manteau qui lit directement un signal situé dans la lumière.

### Classification

`MODEL`. Les trajectoires et changements d'échelle sont `ILLUSTRATION`.

---

## Module 4 - Spécificité Rab-SNARE

### Objectif

Expliquer pourquoi une vésicule fusionne avec le bon compartiment.

### Message principal

Les Rab, leurs effecteurs et les SNARE apportent plusieurs niveaux de reconnaissance et de fusion.

### Séquence

1. Rab-GTP sur la vésicule ;
2. capture par un effecteur du compartiment cible ;
3. rapprochement des membranes ;
4. appariement des SNARE complémentaires ;
5. fusion des membranes ;
6. recyclage des composants.

### Simplification

Ne pas représenter une « clé unique ». Montrer une reconnaissance combinatoire simplifiée.

### Détail non requis

Ne pas afficher le nombre de membres des familles.

---

## Module 5 - Organisation du réticulum endoplasmique

### Objectif

Distinguer continuité, morphologie et fonctions du RE rugueux et du RE lisse.

### Représentation

Modèle procédural continu autour du noyau :

- citernes aplaties pour le RE rugueux ;
- tubules interconnectés pour le RE lisse ;
- continuité avec la membrane nucléaire externe ;
- ribosomes uniquement sur la face cytosolique du RE rugueux.

### Animation

Un morphing limité peut faire passer localement une zone tubulaire à une zone en citerne. Ne pas suggérer que tout RE lisse devient RE rugueux de façon synchrone.

### Risque

Ne pas représenter deux organites séparés et sans continuité.

---

## Module 6 - Translocation co-traductionnelle d'une protéine soluble

### Objectif

Suivre une protéine soluble depuis le cytosol jusqu'à la lumière du RE.

### Séquence

1. début de traduction sur un ribosome libre ;
2. apparition du peptide signal N-terminal ;
3. reconnaissance par la SRP ;
4. pause relative de la traduction ;
5. ciblage vers le récepteur de la SRP et le translocon ;
6. transfert du ribosome au translocon ;
7. reprise de la traduction ;
8. translocation dans la lumière ;
9. clivage du peptide signal ;
10. libération et repliement de la protéine.

### Vue

Coupe orthographique du RE. Éviter une représentation atomique.

### Labels minimaux

`cytosol`, `lumière du RE`, `peptide signal`, `SRP`, `translocon`.

---

## Module 7 - Topologie des protéines transmembranaires

### Objectif

Comparer les mécanismes des protéines à une ou plusieurs traversées.

### Variantes

Créer trois états commutables :

- peptide signal clivé + séquence stop-transfer ;
- signal-ancre interne non clivé ;
- protéine multipasse avec alternance start-transfer/stop-transfer.

### Paramètres

- nombre de segments transmembranaires ;
- orientation N-terminale ;
- peptide signal présent ou absent ;
- peptide signal clivé ou conservé ;
- labels N et C visibles ou masqués.

### Risque

Ne pas faire traverser une partie déjà synthétisée à travers la membrane sans passer par le translocon.

---

## Module 8 - Maturation et contrôle qualité dans le RE

### Objectif

Relier repliement, glycosylation, contrôle qualité et export.

### Sous-scènes

1. assemblage du précurseur oligosaccharidique lié au dolichol ;
2. bascule du précurseur vers la lumière du RE ;
3. transfert en bloc sur un motif Asn-X-Ser/Thr, avec X différent de Pro ;
4. formation de ponts disulfure ;
5. assistance par BiP, calnexine et calréticuline ;
6. ajout éventuel d'une ancre GPI après reconnaissance d'un signal hydrophobe C-terminal ;
7. export d'une protéine correctement repliée ;
8. rétention d'une protéine mal repliée pendant plusieurs cycles de contrôle ;
9. rétrotranslocation et dégradation par le protéasome, sous le label `ERAD` ;
10. activation d'une réponse au stress uniquement dans une extension avancée.

Le motif de N-glycosylation indique une possibilité. Il ne garantit pas que le site est glycosylé.

### Règle

Ne pas représenter une protéine mal repliée comme une masse qui tremble. Utiliser une forme ou un motif de contact incorrect clairement légendé.

---

## Module 9 - Synthèse des membranes

### Objectif

Expliquer pourquoi le RE est une « usine à membranes ».

### Contenu

- synthèse des phospholipides sur la face cytosolique ;
- équilibrage entre les feuillets par des scramblases ;
- transport vésiculaire vers le système endomembranaire ;
- transport non vésiculaire aux sites de contact ;
- transfert de lipides par des protéines porteuses entre membranes rapprochées ;
- synthèse de certains lipides spécialisés dans le RE lisse.

### Représentation

Vue locale d'une bicouche. La 3D n'est utile que pour montrer les deux feuillets.

Ajouter une vue de bilan très simple. Elle montre que la synthèse au RE alimente les membranes cellulaires et que les flux de retour évitent une croissance non contrôlée du compartiment receveur. Ne pas transformer ce bilan qualitatif en simulation quantitative.

---

## Module 10 - Architecture du Golgi

### Objectif

Présenter la polarité cis-médiane-trans et le réseau trans-golgien.

### Modèle

Empilement paramétrique de citernes légèrement courbes.

Afficher :

- réseau cis-golgien ;
- citernes cis ;
- citernes médianes ;
- citernes trans ;
- réseau trans-golgien ;
- vésicules et tubules associés.

### Paramètres Geometry Nodes

- nombre de citernes ;
- courbure ;
- espacement ;
- largeur ;
- fenestrations ;
- densité de tubules ;
- niveau de détail ;
- affichage des labels.

### Risque

Ne pas représenter le Golgi comme une pile rigide et immobile si l'animation traite du trafic.

---

## Module 11 - Flux RE-ERGIC-Golgi et retour

### Objectif

Distinguer transport antérograde et récupération rétrograde.

### Séquence

1. sortie du RE par COPII ;
2. regroupement en compartiment intermédiaire ERGIC ;
3. livraison au Golgi cis ;
4. progression du cargo vers le Golgi trans ;
5. récupération rétrograde par COPI ;
6. retour des protéines résidentes du RE ;
7. exemple KDEL pour une protéine soluble ;
8. liaison de la protéine KDEL à un récepteur transmembranaire dans le Golgi ;
9. lecture du signal cytosolique du récepteur par la machinerie COPI ;
10. recyclage des récepteurs et composants de trafic.

Faire comprendre que « rétention dans le RE » peut résulter d'une récupération répétée. Ne pas représenter toutes les protéines résidentes comme immobiles.

### Simplification

Le mécanisme exact de transport entre citernes ne doit pas être présenté comme définitivement unique.

---

## Module 12 - Maturation des glycoprotéines dans le Golgi

### Objectif

Montrer qu'une glycoprotéine traverse des environnements enzymatiques ordonnés.

### Animation

Utiliser une seule glycoprotéine témoin et une seule arborisation N-liée.

Montrer successivement :

- retrait de mannoses ;
- ajout de GlcNAc ;
- ajout de galactose ;
- ajout éventuel d'acide sialique et de fucose ;
- comparaison `riche en mannose` et `complexe`.

Prévoir une seconde figure simple qui compare :

- N-glycosylation commencée dans le RE puis maturée dans le Golgi ;
- O-glycosylation réalisée dans le Golgi ;
- sulfoconjugaison tardive dans le Golgi ;
- création du signal M6P pour les hydrolases lysosomales.

Le message principal est la compartimentation fonctionnelle et l'action séquentielle des enzymes. L'étudiant ne doit pas mémoriser la citerne exacte de chaque réaction dans cette version.

### Règle

Ne pas faire apparaître tous les monosaccharides en même temps. Afficher une étape et une enzyme-type par compartiment.

Une extension MAY montrer la formation de domaines membranaires enrichis en sphingolipides et cholestérol au Golgi trans. La montrer comme un mécanisme de tri parmi d'autres. Ne pas dessiner un « radeau » comme une plate-forme rigide, isolée et universelle.

---

## Module 13 - Tri au réseau trans-golgien

### Objectif

Comparer les destinations principales à partir d'un même point de tri.

### Destinations

- sécrétion constitutive ;
- sécrétion régulée ;
- membrane plasmique ;
- endosome puis lysosome ;
- retour vers le Golgi ou le RE.

### Géométrie comme principe de tri

Comparer une vésicule sphérique et un tubule fin avec une surface membranaire comparable.

- La vésicule favorise le transport d'un volume luminal important.
- Le tubule favorise le transport de membrane et de protéines membranaires avec peu de contenu luminal.

Présenter cette géométrie comme un principe qualitatif. Ne pas donner de rapport quantitatif sans modèle explicite.

### Sécrétion constitutive

Montrer un flux permanent sans stockage.

### Sécrétion régulée

Montrer :

1. concentration du cargo ;
2. formation d'un granule immature ;
3. retrait progressif de membrane et de cargos non retenus vers le réseau trans-golgien ;
4. condensation du cargo et maturation du granule ;
5. attente ;
6. signal de sécrétion ;
7. exocytose.

L'insuline peut servir d'exemple. Ne pas généraliser son mécanisme précis à tous les cargos.

---

## Module 14 - Endosome précoce, station de tri

### Objectif

Montrer plusieurs destins possibles après l'endocytose.

### Représentation

Un endosome tubulo-vésiculaire avec :

- domaine vacuolaire ;
- tubules de recyclage ;
- arrivée depuis la membrane plasmique ;
- arrivée depuis le réseau trans-golgien ;
- sortie vers la membrane ;
- retour vers le Golgi ;
- progression vers un compartiment tardif.

### Animation

Activer une route à la fois.

### Message oral à préserver

L'endosome est un carrefour entre endocytose et exocytose. Il trie, recycle, adresse et prépare certains cargos à la dégradation.

---

## Module 15 - Recyclage du récepteur LDL

### Objectif

Faire comprendre que le ligand et son récepteur ont des destins différents.

### Séquence

1. liaison LDL-LDLR à la membrane plasmique ;
2. concentration dans une structure recouverte de clathrine ;
3. endocytose ;
4. arrivée dans l'endosome précoce ;
5. dissociation favorisée par le pH ;
6. tri du LDLR dans un tubule de recyclage ;
7. retour du LDLR à la membrane ;
8. progression du LDL vers le lysosome ;
9. libération des produits de dégradation.

### Message oral à préserver

Le recyclage évite à la cellule de resynthétiser le récepteur après chaque cycle.

### Interdit

Ne pas qualifier la liaison LDL-LDLR d'« activation » si aucune activation de signal n'est le message.

---

## Module 16 - Maturation endosomale

### Objectif

Montrer une transformation progressive d'identité.

### Variables visuelles

- diminution du pH ;
- diminution des tubules de recyclage ;
- Rab5 vers Rab7 ;
- changement des phosphoinositides si le niveau le justifie ;
- acquisition de protéines lysosomales ;
- formation de vésicules intraluminales ;
- réduction du recyclage vers la membrane plasmique.

### Règle

Ne pas montrer un endosome qui change instantanément de couleur et de nom. Montrer un chevauchement temporel simplifié.

### Paramètres

- état de maturation de 0 à 1 ;
- pH affiché ;
- densité Rab5 ;
- densité Rab7 ;
- nombre de tubules ;
- nombre de vésicules intraluminales ;
- présence des hydrolases ;
- niveau de détail.

---

## Module 17 - Corps multivésiculaire et exosomes

### Objectif

Expliquer simultanément la topologie et les deux destins des vésicules intraluminales.

### Séquence A - Dégradation

1. sélectionner une protéine transmembranaire destinée à la dégradation ;
2. recruter un complexe ESCRT schématique ;
3. bourgeonner vers la lumière ;
4. former une vésicule intraluminale ;
5. livrer le compartiment à la voie lysosomale ;
6. montrer l'accès des hydrolases aux deux domaines de la protéine après dégradation de la membrane interne.

### Séquence B - Libération

1. conserver le corps multivésiculaire ;
2. fusionner sa membrane limitante avec la membrane plasmique ;
3. libérer les vésicules intraluminales ;
4. changer leur label en `exosomes` uniquement après libération.

### Risques

- ne pas faire croire que tous les corps multivésiculaires fusionnent avec la membrane plasmique ;
- ne pas faire croire que tous les exosomes ont une fonction thérapeutique ;
- ne pas représenter leur trajectoire vers une cellule distante comme déterministe.

---

## Module 18 - Lysosome dynamique

### Objectif

Remplacer l'image d'un « sac poubelle terminal » par celle d'un compartiment dynamique.

### Message principal

La dégradation commence avant le lysosome mature et se poursuit dans un continuum de compartiments acides.

### Séquence

1. endosome tardif avec hydrolyse partielle ;
2. fusion avec un lysosome ou formation d'un endolysosome ;
3. hydrolyse maximale ;
4. récupération de métabolites vers le cytosol ;
5. réutilisation de composants ;
6. formation éventuelle d'un corps résiduel.

### Indicateurs

- pH ;
- densité d'hydrolases actives ;
- quantité de substrat ;
- état `endosome tardif`, `endolysosome`, `lysosome`.

### Risque

Ne pas représenter une chaîne rigide d'organites stables. La scène est un `MODEL` d'un continuum dynamique.

---

## Module 19 - Voies vers la dégradation lysosomale

### Objectif

Comparer l'origine des substrats.

### Quatre panneaux synchronisés

1. endocytose ;
2. phagocytose ;
3. transport direct de certains substrats cytosoliques ;
4. autophagie.

### Règle

Utiliser le même lysosome final dans les quatre panneaux pour montrer la convergence, mais ne pas mélanger les mécanismes d'entrée.

---

## Module 20 - Autophagie

### Objectif

Expliquer le renouvellement de composants intracellulaires.

### Séquence

1. sélection d'un organite ou d'une région cytoplasmique ;
2. nucléation du phagophore ;
3. extension ;
4. fermeture de l'autophagosome à double membrane ;
5. fusion avec un lysosome ;
6. formation d'un autolysosome ;
7. dégradation du contenu et de la membrane interne ;
8. retour de métabolites vers le cytosol.

### Variante

Une variante peut montrer l'autophagie médiée par des chaperonnes. Elle doit rester distincte de la macroautophagie.

### Interdit

Ne pas animer une mitochondrie qui se dirige seule vers un lysosome. Le mouvement serait trompeur.

---

## Module 21 - Adressage des hydrolases par le M6P

### Objectif

Créer la séquence de référence du cours pour l'adressage lysosomal.

### Partie A - Création du signal

1. hydrolase soluble synthétisée dans le RE avec peptide signal ;
2. N-glycosylation riche en mannose ;
3. repliement de l'hydrolase ;
4. apparition d'un patch conformationnel ;
5. reconnaissance par la GlcNAc-1-phosphotransférase dans le Golgi cis ;
6. ajout du groupement précurseur ;
7. action de l'enzyme d'exposition ;
8. M6P visible sur l'arborisation.

### Partie B - Tri et livraison

1. liaison de l'hydrolase au récepteur M6P dans le RTG ;
2. recrutement d'adaptateurs et d'un manteau de clathrine sous forme simplifiée ;
3. transport vers un endosome ;
4. dissociation dans un environnement plus acide ;
5. progression de l'hydrolase vers la voie lysosomale ;
6. retour du récepteur M6P vers le RTG ;
7. récupération possible d'une hydrolase sécrétée par un récepteur de surface, dans une extension séparée.

### Message oral à préserver

Le M6P n'est pas le résultat d'une phosphorylation directe classique par une kinase. Le détail des nucléotides-sucres n'est pas prioritaire au niveau du cours.

### Risque

Ne pas placer le récepteur M6P dans la lumière comme une protéine soluble. Il est transmembranaire.

---

## Module 22 - Fonctions spécialisées du lysosome

### Objectif

Montrer qu'un compartiment lysosomal peut être adapté à une fonction cellulaire.

### Exemples indépendants

- ostéoclaste et résorption osseuse ;
- granule lytique d'un lymphocyte cytotoxique ;
- granule dense plaquettaire ;
- mélanosome ;
- corps lamellaire pulmonaire et surfactant ;
- vacuole lytique végétale ;
- acrosome, avec la prudence terminologique nécessaire.

### Règle

Ne pas réunir tous les exemples dans une même scène. Produire une mosaïque de figures statiques ou des fiches séparées.

---

## Module 23 - Pathologies lysosomales

### Objectif

Relier une catégorie de défaut à une conséquence cellulaire.

### Mécanismes à comparer

1. hydrolase absente ou inactive ;
2. transporteur lysosomal absent ou inactif ;
3. adressage M6P défectueux ;
4. acidification ou fusion perturbée ;
5. matériau internalisé non hydrolysable.

### Exemples possibles

- Tay-Sachs : hexosaminidase A et accumulation de GM2 ;
- cystinose : transport lysosomal de cystine ;
- mucolipidose II/III pour un défaut d'adressage M6P, après validation du niveau attendu ;
- perturbation de la maturation du phagosome par certains pathogènes ;
- silice ou amiante dans les macrophages ;
- cristaux d'urate et inflammation dans la goutte.

### Représentation recommandée

Utiliser un schéma causal en trois états :

```text
défaut défini
    ↓
substrat non traité ou compartiment non fonctionnel
    ↓
accumulation, dommage cellulaire ou inflammation
```

### Interdit

- explosion du lysosome sans mécanisme documenté ;
- couleur rouge utilisée seule pour signifier une maladie ;
- généralisation d'un modèle murin à l'humain sans label.

---

## 10. Assets Blender à construire

### 10.1 Assets procéduraux prioritaires

| Asset | Classe | Fonction |
|---|---|---|
| `GN_MEMBRANE_CUTAWAY` | MODEL | bicouche simplifiée en coupe |
| `GN_VESICLE_BUD_FUSE` | MODEL | bourgeonnement et fusion contrôlés |
| `GN_ER_NETWORK` | MODEL | réseau continu rugueux/lisse |
| `GN_GOLGI_STACK` | MODEL | empilement cis-médian-trans paramétrique |
| `GN_ENDOSOME_SORTING_HUB` | MODEL | domaine vacuolaire et tubules de tri |
| `GN_ENDOSOME_MATURATION` | MODEL | transition précoce vers tardif |
| `GN_MVB_ILV_FORMATION` | MODEL | vésicules intraluminales |
| `GN_LYSOSOME_GENERIC` | MODEL | compartiment acide et hydrolases schématiques |
| `GN_AUTOPHAGOSOME` | MODEL | phagophore et double membrane |
| `GN_PROTEIN_TM` | MODEL | protéines à une ou plusieurs traversées |
| `GN_GLYCAN_N_LINKED` | MODEL | arborisation N-liée simplifiée |
| `GN_CARGO_MARKER` | ILLUSTRATION | suivi d'un cargo sans glow |
| `GN_ANNOTATION_CALLOUT` | ILLUSTRATION | labels et traits de rappel |
| `GN_FLOW_ARROW` | ILLUSTRATION | flèches normalisées |

### 10.2 Paramètres de `GN_VESICLE_BUD_FUSE`

- `membrane_radius`
- `bud_radius`
- `bud_progress`
- `neck_radius`
- `scission_progress`
- `fusion_progress`
- `coat_visible`
- `coat_type`
- `cargo_count`
- `cargo_selection_ratio`
- `topology_markers_visible`
- `detail_level`

### 10.3 Paramètres de `GN_ER_NETWORK`

- `rough_fraction`
- `cisternae_spacing`
- `tubule_density`
- `ribosome_density`
- `nuclear_envelope_connection`
- `transition_zone_visible`
- `detail_level`

### 10.4 Paramètres de `GN_ENDOSOME_SORTING_HUB`

- `vacuolar_radius`
- `tubule_count`
- `tubule_length`
- `recycling_route_visible`
- `retrograde_route_visible`
- `degradation_route_visible`
- `luminal_vesicle_count`
- `pH_value`
- `Rab5_level`
- `Rab7_level`
- `detail_level`

### 10.5 Paramètres de `GN_GOLGI_STACK`

- `cisternae_count`
- `cisternae_width`
- `cisternae_curvature`
- `cisternae_spacing`
- `fenestration_density`
- `cis_network_density`
- `trans_network_density`
- `associated_vesicle_density`
- `show_compartment_labels`
- `detail_level`

---

## 11. Organisation Blender

### 11.1 Collections recommandées

```text
COLL_SEM_V1
├── COLL_GLOBAL_MAP
├── COLL_TOPOLOGY
├── COLL_VESICLE_TRAFFIC
├── COLL_ER
├── COLL_GOLGI
├── COLL_ENDOSOMES
├── COLL_LYSOSOMES
├── COLL_AUTOPHAGY
├── COLL_PATHOLOGY_EXAMPLES
├── COLL_ANNOTATIONS
├── COLL_CAMERAS
└── COLL_LIGHTS
```

### 11.2 Caméras

- `CAM_OVERVIEW_ORTHO_16x9`
- `CAM_MEMBRANE_CUTAWAY`
- `CAM_ER_TRANSLOCON`
- `CAM_GOLGI_ORTHO`
- `CAM_ENDOSOME_CUTAWAY`
- `CAM_LYSOSOME_CUTAWAY`

Les caméras orthographiques sont la valeur par défaut.

### 11.3 Lumières

- une lumière principale large ;
- une lumière de remplissage faible ;
- aucun contre-jour dramatique ;
- aucune lumière colorée qui change la signification des compartiments.

### 11.4 Matériaux

Créer une bibliothèque de matériaux mats et stables :

- `MAT_MEMBRANE_NEUTRAL`
- `MAT_LUMEN_PALE_BLUE`
- `MAT_CYTOSOL_WARM_GRAY`
- `MAT_ER_TEAL`
- `MAT_GOLGI_CIS`
- `MAT_GOLGI_MEDIAL`
- `MAT_GOLGI_TRANS`
- `MAT_ENDOSOME_EARLY`
- `MAT_ENDOSOME_LATE`
- `MAT_LYSOSOME`
- `MAT_CARGO_SOLUBLE`
- `MAT_PROTEIN_TM`
- `MAT_SIGNAL_ACCENT`

---

## 12. Règles d'animation

### 12.1 Temporalité

Les animations sont des `ILLUSTRATION` ou des `MODEL`. Elles ne sont pas des simulations quantitatives.

Afficher une mention dans les séquences concernées :

> Animation pédagogique. Temps et vitesses non représentés à l'échelle.

### 12.2 Mouvement

Un mouvement DOIT servir une fonction :

- montrer un transport ;
- montrer un changement de topologie ;
- montrer un changement de compartiment ;
- séparer deux destins ;
- suivre un ordre causal.

Ne pas ajouter :

- mouvement brownien décoratif ;
- oscillation permanente des membranes ;
- protéines qui flottent sans mécanisme ;
- rotation continue des organites ;
- caméra à trajectoire cinématique.

### 12.3 Fusion membranaire

La fusion peut être simplifiée. Elle doit toutefois conserver :

- la continuité des feuillets ;
- l'orientation des protéines ;
- la distinction cytosol/lumière ;
- la continuité du cargo luminal.

### 12.4 Dégradation

Ne pas utiliser une disparition instantanée.

Utiliser une séquence sobre :

1. fragmentation en unités identifiables ;
2. diminution du substrat ;
3. apparition de produits simples ;
4. transport des produits vers le cytosol si le message le nécessite.

---

## 13. Exports attendus

Pour chaque module validé :

1. un PNG 3840 x 2160 avec fond clair ;
2. un PNG transparent pour intégration PowerPoint ;
3. un SVG lorsque la représentation est compatible avec un export vectoriel ;
4. un MP4 H.264 1920 x 1080, 25 ou 30 fps ;
5. un WebM avec transparence lorsque pertinent ;
6. une image d'arrêt représentative ;
7. la scène `.blend` ou un fichier lié à une scène maître ;
8. un script reproductible si la scène est générée ;
9. un manifeste scientifique et technique ;
10. une note de validation.

Le SVG est prioritaire pour les schémas 2D, les contours, les flèches, les labels, les pictogrammes et les figures à aplats. Il DOIT contenir de vrais objets vectoriels éditables. Il NE DOIT PAS être un fichier SVG qui encapsule seulement une image matricielle.

Une scène 3D avec ombres, volumes ou matériaux complexes n'a pas toujours d'équivalent SVG fidèle. Dans ce cas, produire :

- le rendu PNG principal ;
- un SVG simplifié pour les contours, les flèches et les labels, lorsque cela conserve le message scientifique ;
- ou une note `SVG_NON_PERTINENT` dans le manifeste si la conversion dégrade le sens ou la lisibilité.

Pour les modules utilisables en enseignement dirigé, ajouter :

11. une version `ED_QUESTION` ;
12. une version `ED_CORRECTION` ;
13. un court fichier Markdown avec la consigne, la réponse attendue et les erreurs fréquentes.

Le texte peut être exporté séparément lorsque son ajout dans PowerPoint améliore la réutilisabilité.

---

## 14. Structure de fichiers cible

```text
projets/systeme-endomembranaire-v1/
├── systeme-endomembranaire-v1.md
├── sources/
│   └── SEM2026-27.pdf
├── catalog/
│   ├── asset-catalog.yaml
│   └── reuse-matrix.tsv
├── storyboard/
│   ├── module-00-carte-generale.md
│   ├── module-01-origine.md
│   └── ...
├── manifests/
│   ├── scene-manifest.yaml
│   └── source-manifest.tsv
├── scientific-notes/
│   ├── terminology.md
│   ├── validation-points.md
│   └── simplifications.md
├── blender/
│   ├── asset-library.blend
│   ├── scenes/
│   ├── assets/
│   └── node-groups/
├── scripts/
│   ├── build_scene.py
│   ├── build_assets.py
│   └── render_modules.py
├── review/
│   ├── scientific-review.md
│   ├── pedagogical-review.md
│   └── visual-review.md
└── renders/
    ├── cours/
    ├── ed-question/
    ├── ed-correction/
    └── svg/
```

Ne pas créer tous ces fichiers vides. Les créer uniquement lorsqu'ils deviennent nécessaires.

---

## 15. Contrôles scientifiques obligatoires

Avant validation, vérifier :

- [ ] la distinction cytosol/lumière/extracellulaire ;
- [ ] la conservation de l'orientation des protéines transmembranaires ;
- [ ] la continuité du RE avec la membrane nucléaire externe ;
- [ ] la localisation des ribosomes sur la face cytosolique ;
- [ ] l'ordre des étapes de la translocation ;
- [ ] l'absence de clivage arbitraire des segments transmembranaires ;
- [ ] la polarité cis-trans du Golgi ;
- [ ] la distinction COPII/COPI/clathrine ;
- [ ] la signification des flux antérograde et rétrograde ;
- [ ] la distinction sécrétion constitutive/régulée ;
- [ ] la fonction de tri de l'endosome précoce ;
- [ ] la progression Rab5/Rab7 si elle est montrée ;
- [ ] la différence vésicule intraluminale/exosome ;
- [ ] la double membrane de l'autophagosome ;
- [ ] le statut transmembranaire du récepteur M6P ;
- [ ] la création correcte du signal M6P ;
- [ ] la distinction lysosome animal/vacuole lytique végétale ;
- [ ] le contexte des exemples de transcytose ;
- [ ] l'absence d'échelle ou de temps implicite trompeur.

---

## 16. Contrôles pédagogiques obligatoires

- [ ] une idée principale par plan ;
- [ ] le message reste compréhensible sans commentaire oral ;
- [ ] les labels sont lisibles sur une diapositive ;
- [ ] la couleur n'est pas le seul code ;
- [ ] chaque mouvement a une fonction ;
- [ ] chaque transition d'échelle est signalée ;
- [ ] chaque terme nouveau est défini ;
- [ ] le nombre de cargos visibles reste limité ;
- [ ] les voies non actives sont grisées ou masquées ;
- [ ] les étudiants ont le temps de lire avant la transition ;
- [ ] une image d'arrêt résume correctement chaque animation ;
- [ ] le test de suppression a été appliqué.

---

## 17. Critères d'acceptation techniques

Un module est acceptable si :

1. il s'ouvre sans dépendance manquante ;
2. il fonctionne sur la machine cible Apple M2 avec 8 Go de mémoire ;
3. le viewport reste interactif en mode `TEACHING` ;
4. les noms d'objets et collections sont conformes ;
5. les paramètres essentiels sont exposés ;
6. la caméra finale est enregistrée ;
7. le rendu ne contient pas d'artefact ;
8. le résultat est lisible dans PowerPoint ;
9. les sources et simplifications sont documentées ;
10. le SVG, lorsqu'il est requis, reste éditable et ne contient pas seulement une image matricielle encapsulée ;
11. aucune scène ne suggère une simulation qui n'a pas été réalisée.

---

## 18. Ordre de production recommandé

### Phase 1 - Prototype visuel

Créer uniquement :

1. `GN_MEMBRANE_CUTAWAY` ;
2. `GN_VESICLE_BUD_FUSE` ;
3. `GN_PROTEIN_TM` ;
4. Module 2 - équivalence topologique ;
5. Module 3 - cycle vésiculaire.

Objectif : valider la palette, la topologie, les matériaux, les labels et le rythme.

### Phase 2 - Axe RE-Golgi

Créer :

1. Module 5 - RE ;
2. Module 6 - translocation ;
3. Module 7 - topologie transmembranaire ;
4. Module 10 - Golgi ;
5. Module 11 - flux RE-Golgi ;
6. Module 13 - tri au RTG.

### Phase 3 - Axe endosome-lysosome

Créer :

1. Module 14 - station de tri ;
2. Module 15 - LDL/LDLR ;
3. Module 16 - maturation ;
4. Module 17 - corps multivésiculaire ;
5. Module 18 - lysosome dynamique ;
6. Module 21 - M6P.

### Phase 4 - Extensions

Créer ensuite :

- autophagie ;
- fonctions spécialisées ;
- pathologies ;
- figures de synthèse ;
- compilation vidéo.

---

## 19. Première mission à exécuter par Astra

Lorsque ce fichier est donné à Astra, commencer par la mission suivante :

> Lire `AGENTS.md`, les règles scientifiques et visuelles du dépôt, puis lire ce brief en entier. Ne modifier aucun document général. Créer un storyboard détaillé pour le Module 2 « Équivalence topologique » et le Module 3 « Cycle générique de transport vésiculaire ». Proposer ensuite une architecture Blender, les collections, les objets, les paramètres Geometry Nodes, les matériaux, les caméras et les plans de rendu. Classer chaque élément en DATA, MODEL ou ILLUSTRATION. Signaler les simplifications et les risques d'interprétation. Ne construire la scène qu'après avoir vérifié que la topologie cytosol/lumière reste correcte à toutes les étapes. Produire d'abord une image fixe de validation, puis une micro-animation. Ne pas ajouter d'effet sans fonction pédagogique.

Construire ce prototype comme le premier noyau de la banque modulaire. La membrane, la vésicule, le cargo soluble, la protéine transmembranaire, le manteau, les flèches, les labels et les marqueurs topologiques DOIVENT rester des composants séparés et réutilisables. Prévoir les variantes `COURS`, `ED_QUESTION` et `ED_CORRECTION` sans dupliquer la géométrie maître.

### Résultat attendu de la première mission

- storyboard validable ;
- schéma des collections Blender ;
- liste des paramètres ;
- prototype visuel statique ;
- animation de 20 à 30 secondes ;
- manifeste provisoire ;
- audit de surcharge visuelle ;
- liste des points nécessitant une validation humaine.

---

## 20. Définition de terminé pour la version 1

La version 1 est terminée lorsque :

- la charte visuelle a été validée sur deux modules ;
- le catalogue des assets possède des identifiants stables ;
- la matrice de réutilisation relie chaque asset à ses modules et à ses usages ;
- la carte générale est disponible ;
- les modules principaux RE, Golgi, endosome et lysosome sont disponibles ;
- les assets principaux sont paramétriques ;
- chaque animation possède une image statique équivalente ;
- chaque module prioritaire peut être recomposé sans modifier l'asset maître ;
- les modules adaptés aux enseignements dirigés possèdent une version question et une version correction ;
- chaque scène possède un manifeste ;
- les audits scientifique, pédagogique et visuel sont terminés ;
- les exports ont été testés dans une présentation 16:9 ;
- les fichiers sources restent reproductibles ;
- le statut `VALIDATED` a été donné par une personne compétente.
