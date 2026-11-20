# Règles de visualisation scientifique

## 1. Principe

Une visualisation pédagogique peut simplifier, mais elle ne doit pas modifier le sens scientifique du mécanisme.

Le niveau de détail dépend du public. La nature des faits ne dépend pas du public.

La qualité visuelle ne se mesure pas au réalisme, au nombre d'effets ou à la complexité de la scène. Une représentation plus simple est préférable lorsqu'elle transmet plus clairement l'information.

Voir aussi `VISUAL_COMMUNICATION_STYLE.md`.

## 2. Catégories

### DATA

Représentation liée à une donnée scientifique.

Exemples :

- coordonnées atomiques PDB/mmCIF ;
- structure AlphaFold ;
- trajectoire MD ;
- séquence de référence ;
- résultat MCell.

Exigences :

- source identifiable ;
- identifiant conservé ;
- statut expérimental/prédit explicite ;
- transformations géométriques documentées si elles changent la lecture.

### MODEL

Représentation pédagogique simplifiée.

Exemples :

- chromosome condensé ;
- bicouche lipidique simplifiée ;
- noyau ;
- organite ;
- fibre de chromatine ;
- ribosome stylisé.

Exigences :

- cohérence biologique ;
- simplification assumée ;
- pas de précision visuelle fictive.

### ILLUSTRATION

Élément de narration.

Exemples :

- flèches ;
- halos ;
- trajectoires guidées ;
- changement de couleur ;
- séparation artificielle des objets pour les rendre lisibles ;
- transition entre échelles.

Exigence principale :

- ne jamais laisser entendre qu'il s'agit d'une mesure ou d'une simulation.

## 3. Échelles

Les transitions entre niveaux doivent être explicites.

Exemple :

```text
cellule → noyau → chromosome → chromatine → nucléosome → ADN → nucléotide
```

Ne pas conserver implicitement les tailles relatives d'un plan à l'autre si elles rendent le contenu illisible.

Lorsque plusieurs objets de tailles incompatibles sont montrés ensemble, utiliser une mention pédagogique ou une convention graphique indiquant que l'échelle n'est pas respectée.

## 4. Structures moléculaires

Pour un rendu à partir de coordonnées fiables de protéine/ADN/ARN/complexe, **mol-blender est la première voie de rendu à évaluer** (PyMOL + Molecular Nodes dans son runtime séparé). Voir [MOLECULAR_RENDERING.md](MOLECULAR_RENDERING.md). Les coordonnées, sélections de chaînes/résidus, états biologiques et ligands sont soumis aux mêmes contrôles que dans Molecular Nodes direct. Pour un schéma de séquence, double hélice illustrative ou protéine générique, les anciennes voies Manimble/Geometry Nodes restent préférables : une jolie forme atomique générée sans fichier structural serait trompeuse. Un preset visuel n'est pas une preuve structurale ; une animation caméra n'est pas une dynamique moléculaire.


Ordre de préférence :

1. structure expérimentale adaptée au mécanisme étudié ;
2. structure expérimentale d'un homologue pertinent si justifié ;
3. structure prédite correctement identifiée ;
4. modèle pédagogique lorsque la structure réelle n'est pas nécessaire.

Pour AlphaFold ou autre prédiction :

- montrer le statut « predicted » dans les métadonnées ou la légende ;
- tenir compte de la confiance ;
- ne pas présenter les régions de faible confiance comme des conformations établies.

Le niveau de détail doit être choisi selon l'objectif pédagogique :

- cartoon/ribbon pour l'architecture globale ;
- surface pour les interfaces ou poches lorsque nécessaire ;
- atomistique pour les interactions locales ;
- ne pas afficher tous les atomes uniquement pour donner une impression de précision.

## 5. Mutations et variants

Séparer les niveaux :

```text
ADN : c.
ARN : r.
protéine : p.
```

Avant création :

- confirmer transcript/référence si la précision nomenclaturale est nécessaire ;
- confirmer position du résidu ;
- confirmer domaine ;
- confirmer mécanisme allégué ;
- confirmer conséquence fonctionnelle.

Une substitution d'acide aminé n'implique pas automatiquement une modification visible de la structure globale.

Représentations acceptables selon les données :

- mise en évidence du résidu ;
- environnement local ;
- contacts atomiques ;
- domaine concerné ;
- comparaison de structures réellement disponibles ;
- illustration séparée d'un mécanisme fonctionnel documenté.

Ne pas suggérer une conséquence non démontrée par une vibration, une cassure, une explosion, une déformation, un halo ou un changement de forme arbitraire.

## 6. ADN, chromatine et chromosomes

Une représentation pédagogique de la chromatine ne doit pas être présentée comme une reconstruction physique exacte sauf si elle dérive réellement de données adaptées.

La « fibre de 30 nm » ne doit pas être utilisée comme représentation universelle de la chromatine sans contexte.

Préférer des formulations et visuels compatibles avec l'organisation dynamique et hétérogène de la chromatine.

## 7. Membranes

Une membrane peut être :

- modèle continu simplifié ;
- bicouche lipidique stylisée ;
- représentation moléculaire détaillée.

Ne pas mélanger les niveaux sans signaler le changement d'échelle.

Ne pas ajouter de mouvement lipidique arbitraire uniquement pour rendre la membrane « vivante ».

## 8. Signalisation

Une flèche signifie uniquement ce qui est défini dans le storyboard.

Distinguer autant que nécessaire :

- liaison ;
- activation ;
- phosphorylation ;
- translocation ;
- transcription ;
- inhibition ;
- dégradation ;
- association ;
- causalité indirecte.

Éviter les diagrammes donnant une causalité directe lorsqu'une relation est en réalité intermédiaire ou contextuelle.

Un glow ou un halo ne doit pas être le code générique d'« activation » s'il peut être remplacé par un état, un symbole ou un label plus précis.

## 9. MCell

Une animation MCell doit être identifiable comme une simulation.

Les paramètres scientifiques déterminent la dynamique ; la dynamique ne doit pas être choisie uniquement pour son aspect visuel.

Si une vitesse est accélérée ou ralentie pour l'enseignement, l'indiquer.

Ne pas lisser ou modifier la dynamique simulée de façon à la rendre plus régulière, dirigée ou déterministe qu'elle ne l'est réellement sans le signaler comme traitement illustratif.

## 10. Couleurs

Les couleurs servent à distinguer des catégories, états ou niveaux.

Créer progressivement une charte stable, mais ne pas donner une signification biologique implicite à une couleur sans légende.

Une couleur de variant ne signifie pas automatiquement « pathogène ».

Ne pas multiplier les couleurs sans fonction informative ou hiérarchique.

## 11. Texte et annotations

Priorités :

1. lisible ;
2. court ;
3. placé hors des zones structurelles importantes ;
4. cohérent avec le vocabulaire du cours.

Les annotations scientifiques doivent rester vérifiables.

Préférer un label explicite à une métaphore visuelle ambiguë.

## 12. Réalisme, mouvement et effets

Le photoréalisme peut donner une impression de précision qui dépasse les données disponibles. Il ne constitue donc pas un objectif scientifique.

### Mouvement

Tout mouvement doit être interprétable comme :

- DATA : dérivé d'une donnée ;
- MODEL : comportement simplifié explicitement modélisé ;
- ILLUSTRATION : mouvement narratif.

Ne pas ajouter de mouvement aléatoire aux protéines, organites, membranes ou acides nucléiques uniquement pour éviter une scène statique.

### Caméra

Un mouvement de caméra doit :

- révéler une relation spatiale ;
- effectuer un changement d'échelle ;
- montrer une structure cachée ;
- suivre une séquence causale ;
- orienter l'attention.

Sinon, préférer une caméra fixe.

### Effets

Glow, bloom, halos, particules, lens flares, profondeur de champ et émissions lumineuses ne sont pas interdits. Ils doivent avoir une fonction explicite et ne pas produire une interprétation biologique non voulue.

### 3D

Ne pas utiliser la 3D par principe. Une vue 2D ou orthographique est préférable si elle transmet mieux l'information.

## 13. Validation avant diffusion

Toute production destinée à l'enseignement doit passer par :

- contrôle des faits ;
- contrôle des simplifications ;
- contrôle de la distinction DATA/MODEL/ILLUSTRATION ;
- contrôle des sources ;
- contrôle des échelles ;
- contrôle des annotations ;
- contrôle de la surcharge visuelle ;
- contrôle du rendu.

Voir `REVIEW_CHECKLIST.md`.
