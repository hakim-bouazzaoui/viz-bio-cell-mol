# Démonstrateur Manimble — substitution illustrative

**Statut : exemple source non rendu localement, à tester dans Manimble.** Il vérifie les bases d'un deck Manim Slides, sans fichier tiers ni simulation.

## Ouvrir

1. Installer Manimble d'après [la procédure du projet](../../docs/MANIMBLE_BIOCARTOON_WORKFLOW.md).
2. Dans Manimble : **File → Open Deck or Project…**, choisir le dossier `deck/`.
3. Jouer les deux diapositives avec animations, puis modifier un texte sur le canvas ; inspecter son code Python.
4. Dans **Insert → BioCartoon Icons…**, choisir **une** illustration pertinente et vérifier son contenu et sa licence ; l'ajouter à la seconde diapositive si elle sert le message. Conserver les métadonnées selon le modèle `asset-provenance-template.yaml` ; **aucune icône n'est pré-téléchargée ni incluse dans Git**.
5. Exporter la seconde diapositive en MP4 ; tester son insertion dans un PowerPoint 16:9, puis enregistrer **Save to Original** et contrôler le diff Git.

Le texte du démonstrateur est une **illustration** d'une substitution d'une lettre dans une séquence ADN fictive, et non une séquence de patient ou un résultat biologique expérimental. Il ne revendique **aucune conséquence protéique ou pathogène**.

**Attention** : Manimble travaille dans une copie de deck ; sauvegarder vers l'original avant de committer. Les objets d'animation sont codés dans `slides.py`, et une exportation PPTX seule ne conserve pas leur mouvement.

## Acquisition CLI reproductible et multi-agent

La recherche d'une icône se fait uniquement par le moteur officiel, soit dans le panneau BioCartoon de Manimble, soit avec `biocartoon search "DNA" --icons`. Après sélection et contrôle scientifique/licence de l'ID, utiliser dans le venv du dépôt :

```bash
scifig assets biocartoon-acquire BA001505
# ou : vizbio assets biocartoon-acquire BA001505
```

Cette commande locale enregistre les fichiers et le manifeste SHA-256 sans effectuer de recherche. Intégrer ensuite le fichier dans le deck et vérifier son rendu effectif ; un SVG présent n'est pas automatiquement fidèle. **La commande ne garantit ni le rendu Manimble ni l'export MP4, qui exigent un test local.**
