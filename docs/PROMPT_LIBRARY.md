# Bibliothèque initiale de prompts Astra / Codex

Ces prompts servent de modèles. Ils doivent être adaptés à la scène et au mécanisme.

## Principes

Un bon prompt contient :

1. objectif pédagogique ;
2. objets concernés ;
3. distinction DATA/MODEL/ILLUSTRATION ;
4. ce qui ne doit pas être modifié ;
5. opérations attendues ;
6. critères de validation ;
7. export attendu.

---

## 1. Inspection d'une scène

```text
Inspecte la scène Blender actuelle sans la modifier.

Donne :
- collections ;
- objets principaux ;
- caméras ;
- Geometry Node Groups ;
- objets Molecular Nodes ;
- dépendances externes visibles ;
- éléments qui ne respectent pas les préfixes DATA_/MODEL_/ILLUS_.

Ne supprime et ne renomme rien.
```

## 2. Création d'une scène pédagogique simple

```text
Objectif : expliquer l'organisation générale d'une cellule eucaryote à des étudiants débutants.

Crée une scène en coupe comprenant :
- membrane plasmique ;
- noyau ;
- deux mitochondries ;
- réticulum endoplasmique ;
- Golgi.

Tous ces éléments sont des MODEL.
Crée une caméra 16:9.
Laisse des zones libres pour les annotations.
N'ajoute aucune structure moléculaire inventée.
Organise les objets dans des collections explicites.
```

## 3. Structure protéique Molecular Nodes

```text
Objectif : montrer la structure d'une protéine à partir d'une donnée structurale.

Importe la structure indiquée dans le manifeste de scène avec Molecular Nodes.
Classe l'objet comme DATA.
Crée :
- une représentation cartoon globale ;
- une sélection distincte du domaine indiqué ;
- un objet ou matériau permettant de mettre en évidence le résidu indiqué.

Ne modifie pas les coordonnées atomiques.
Crée une caméra de vue générale et une caméra de gros plan.
```

## 4. Variant faux-sens

```text
Objectif : expliquer le passage d'un variant nucléotidique à une modification d'acide aminé.

Construis une séquence en quatre plans :
1. ADN et codon ;
2. nucléotide modifié ;
3. traduction en acide aminé ;
4. localisation du résidu dans la structure protéique disponible.

Les plans 1 à 3 sont MODEL/ILLUSTRATION.
La structure protéique est DATA.
Ne représente aucune déformation structurale du mutant sauf si une structure ou un modèle validé correspondant est fourni.
```

## 5. Frameshift

```text
Objectif : expliquer un décalage du cadre de lecture.

Créer un modèle pédagogique montrant :
- séquence codante initiale ;
- insertion ou délétion fournie ;
- nouveau découpage en codons ;
- apparition d'une nouvelle séquence traduite ;
- codon stop prématuré si celui-ci est défini dans le scénario.

Ne pas extrapoler la conséquence biologique au-delà des informations fournies.
```

## 6. Voie de signalisation

```text
Objectif : expliquer la séquence d'activation fournie dans le storyboard.

Construis les entités comme MODEL sauf les structures explicitement importées par Molecular Nodes.
Utilise des flèches ILLUS distinctes pour :
- liaison ;
- phosphorylation ;
- activation ;
- translocation.

Ne crée aucune interaction supplémentaire.
Anime les événements dans l'ordre exact du storyboard.
```

## 7. Reaction-diffusion avec MCell

```text
Objectif : simuler la diffusion et la liaison d'un ligand à un récepteur membranaire.

Avant toute simulation, prépare un résumé des paramètres :
- géométrie ;
- espèces ;
- coefficients de diffusion ;
- réactions ;
- constantes ;
- conditions initiales ;
- durée ;
- pas/itérations ;
- graine.

Ne lance pas la simulation si un paramètre scientifique nécessaire manque.
Une fois validés, configure CellBlender/MCell et conserve les paramètres dans le manifeste.
```

## 8. Transition multi-échelle

```text
Créer une transition pédagogique :
cellule → noyau → chromosome → chromatine → nucléosome → ADN.

Cette transition est ILLUSTRATION/MODEL.
Ne prétends pas conserver les échelles physiques entre les plans.
Utilise la caméra et les transitions pour rendre le changement de niveau explicite.
```

## 9. Variante PowerPoint

```text
À partir de la scène validée :
- ne modifie aucun objet DATA ;
- conserve la caméra scientifique principale ;
- crée une variante statique plus lisible sur une diapositive 16:9 ;
- fond transparent ;
- espace de texte sur le tiers droit ;
- pas de texte intégré si celui-ci doit être ajouté dans PowerPoint.

Exporter un PNG transparent haute résolution.
```

## 10. Audit scientifique avant rendu

```text
N'effectue aucun changement.

Inspecte la scène et liste :
- DATA sans source identifiable ;
- MODEL pouvant être confondus avec des données ;
- ILLUSTRATION pouvant être confondues avec une simulation ;
- incohérences d'échelle ;
- labels biologiques ambigus ;
- interactions non justifiées ;
- objets de structure prédite non identifiés comme tels ;
- noms d'objets non conformes.

Classe chaque point : BLOQUANT / À CORRIGER / COSMÉTIQUE.
```
