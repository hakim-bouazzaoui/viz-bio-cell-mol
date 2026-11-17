# Checklist de revue

## A. Objectif pédagogique

- [ ] Le public cible est défini.
- [ ] L'objectif d'apprentissage est formulé.
- [ ] Le message principal est identifiable sans commentaire oral supplémentaire.
- [ ] Chaque plan a une idée principale identifiable.
- [ ] Les détails non nécessaires ont été retirés.

## B. Exactitude scientifique

- [ ] Les entités biologiques sont correctement nommées.
- [ ] L'ordre causal/chronologique est correct.
- [ ] Les localisations cellulaires sont correctes.
- [ ] Les interactions importantes sont documentées.
- [ ] Les variants sont représentés au bon niveau ADN/ARN/protéine.
- [ ] Les effets attribués aux variants sont justifiés.
- [ ] Les structures expérimentales et prédites sont distinguées.
- [ ] Les limites scientifiques importantes sont indiquées.

## C. DATA / MODEL / ILLUSTRATION

- [ ] Les éléments DATA ont une source.
- [ ] Les MODEL ont des simplifications explicites.
- [ ] Les ILLUSTRATION ne ressemblent pas à des résultats de simulation non déclarés.
- [ ] Une transition de caméra n'est pas présentée comme un mouvement biologique.
- [ ] Les accélérations/ralentissements de temps sont signalés si nécessaire.

## D. Échelle

- [ ] Les changements d'échelle sont compréhensibles.
- [ ] Les objets non à l'échelle ne créent pas une fausse interprétation.
- [ ] Le passage cellule → molécule est explicitement pédagogique.

## E. Molecular Nodes

- [ ] Identifiant de structure enregistré.
- [ ] Source enregistrée.
- [ ] Structure expérimentale/prédite identifiée.
- [ ] Sélections de domaines/résidus vérifiées.
- [ ] Aucune modification atomique arbitraire présentée comme scientifique.
- [ ] Le niveau de représentation atomistique est justifié par l'objectif pédagogique.

## F. MCell / CellBlender

- [ ] Paramètres documentés.
- [ ] Unités vérifiées.
- [ ] Géométrie pertinente.
- [ ] Conditions initiales documentées.
- [ ] Réactions vérifiées.
- [ ] La graine est enregistrée si nécessaire.
- [ ] Les résultats sont présentés comme simulation.
- [ ] La visualisation post-simulation ne donne pas une dynamique plus régulière ou plus déterministe que les résultats réels.

## G. Blender

- [ ] Collections organisées.
- [ ] Préfixes DATA_/MODEL_/ILLUS_ utilisés.
- [ ] Caméra correcte.
- [ ] Matériaux lisibles.
- [ ] Éclairage n'altérant pas la lecture scientifique.
- [ ] Aucun objet parasite hors champ utile.
- [ ] Aucun chemin sensible intégré.

## H. Accessibilité pédagogique

- [ ] Texte lisible.
- [ ] Contraste suffisant.
- [ ] Les couleurs ne sont pas le seul moyen de distinguer les états.
- [ ] L'animation n'est pas trop rapide.
- [ ] Les plans laissent le temps de comprendre l'information.
- [ ] Les annotations n'obstruent pas les structures importantes.

## I. Discipline visuelle

- [ ] La 3D apporte une information utile ; sinon une vue 2D/orthographique a été préférée.
- [ ] Chaque mouvement de caméra a une fonction pédagogique identifiable.
- [ ] Chaque mouvement d'objet est DATA, MODEL ou ILLUSTRATION de manière explicite.
- [ ] Aucun mouvement décoratif ne ressemble à une dynamique biologique réelle.
- [ ] Glow, bloom, halos, particules ou émissions lumineuses ne sont utilisés que s'ils ont une signification définie.
- [ ] La profondeur de champ ne masque pas une information nécessaire.
- [ ] Les matériaux n'ajoutent pas de pseudo-réalisme ou de précision fictive.
- [ ] La couleur encode une information stable ou améliore clairement la hiérarchie visuelle.
- [ ] Aucun effet esthétique ne produit une conclusion scientifique non voulue.
- [ ] Le test de suppression a été appliqué : tout élément qui peut être retiré sans perte d'information ni de lisibilité a été supprimé ou justifié.

Voir `VISUAL_COMMUNICATION_STYLE.md`.

## I bis. Manimble / BioCartoon (lorsque utilisés)

- [ ] Le choix d'un deck Manimble plutôt que Blender est justifié par l'objectif 2D/séquentiel.
- [ ] Les sources Python, `order.txt`, `manim.cfg` et les assets nécessaires sont conservés.
- [ ] Les builds `self.next_slide()` et animations `self.play(...)` sont exacts, compréhensibles et proportionnés.
- [ ] Les icônes BioCartoon sont inspectées visuellement et ne sont pas assimilées à des preuves scientifiques.
- [ ] Chaque icône utilisée a un ID, auteur, collection, URL, licence, ligne de crédit et statut d'adaptation consignés.
- [ ] Les obligations CC BY / CC BY-SA ou équivalentes sont respectées pour le format de diffusion.
- [ ] Le rendu réel SVG ou PNG est contrôlé ; la présence d'un SVG éditable n'est pas supposée.
- [ ] L'original Manimble a été sauvegardé après édition de la copie de travail, puis diffé dans Git.
- [ ] Une animation destinée à un deck PPTX/Keynote/Google Slides a été exportée en MP4 et sa lecture testée.

- [ ] Pour tout asset acquis via `scifig assets biocartoon-acquire ID` : ID, crédit, licence, auteur, URL source, date, fichiers et SHA-256 présents dans le manifeste.
- [ ] Aucun asset BioCartoon n'a été validé uniquement par classement de recherche ; cohérence biologique vérifiée visuellement.
- [ ] Si un SVG est utilisé, la fidélité par rapport au PNG de référence est confirmée dans Manimble ; sinon fallback PNG.
- [ ] Les animations destinées aux slides sont livrées en MP4, le GIF est dérivé et facultatif ; fichiers Python/ressources conservés.
- [ ] L'agent signale l'absence de test local Manimble lorsque seul GitHub est accessible.
## J. Export

- [ ] Résolution vérifiée.
- [ ] Ratio vérifié.
- [ ] Fond transparent si requis.
- [ ] Codec/format correct.
- [ ] Aucun artefact de rendu.
- [ ] Test d'intégration PowerPoint si destination PowerPoint.
- [ ] Le rendu reste lisible à la taille réelle d'affichage.
- [ ] Fichier source et manifeste conservés.

## K. Validation finale

- [ ] Revue scientifique terminée.
- [ ] Revue pédagogique terminée.
- [ ] Revue visuelle terminée.
- [ ] Statut de la scène passé à `VALIDATED`.
