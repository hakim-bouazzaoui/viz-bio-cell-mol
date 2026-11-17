# Manimble + BioCartoon — animations scientifiques et diapositives

**Analyse initiale : 2026-11-17.** **État : références et code amont examinés ; intégration documentaire et exemple source disponibles ; installation, rendu et performance sur le Mac M2/8 Go NON testés dans ce dépôt.**

## 1. Décision et limites

**Manimble est le moteur par défaut pour toute nouvelle présentation, animation pédagogique ou figure explicative 2D**, avec code Python conservé comme source canonique, et **BioCartoon comme source d'illustrations à vérifier une par une**. Les deux sont complémentaires : Manimble inclut déjà un navigateur BioCartoon via le CLI.

- **Manimble / Manim / Manim Slides** : diapositives Python éditables, animations `self.play(...)`, étapes `self.next_slide()`, présentation et exports.
- **BioCartoon** : moteur de recherche d'illustrations, métadonnées, licences, SVG/PNG, bibliothèque web/desktop, CLI et MCP.
- **Blender / Molecular Nodes / MCell** : toujours privilégiés lorsque la 3D, une structure moléculaire, une trajectoire ou une simulation réelle est nécessaire. Un PNG ou MP4 produit par Blender peut être inséré dans une diapositive Manimble ; il ne devient pas un modèle 3D éditable.
- **scientific-figures** : reste la voie du projet pour les figures quantitatives de publication. Manimble peut afficher leurs exports et les expliquer, pas refaire silencieusement les analyses.

**Ne pas** réécrire le workflow Blender ni prétendre qu'un pictogramme de BioCartoon est une donnée biologique expérimentale. **Ne pas** prendre la présence d'une icône dans le catalogue comme preuve de sa précision scientifique.

## 2. Architecture réelle de Manimble

Sources étudiées : [README](https://github.com/pachterlab/Manimble), [architecture](https://github.com/pachterlab/Manimble/blob/main/docs/developers/architecture.md), [format des decks](https://github.com/pachterlab/Manimble/blob/main/docs/reference/deck-format.md), [agent](https://github.com/pachterlab/Manimble/blob/main/docs/ai/agents.md), [limitations](https://github.com/pachterlab/Manimble/blob/main/docs/reference/limitations.md).

1. **Application macOS** : Swift/AppKit et canvas Metal avec navigateur de diapositives, inspecteur, éditeur de code et terminal intégré.
2. **Moteur Python** `engine/manimble/` : communication par JSON lines sur stdin/stdout (`rpc.py`) ; `worker.py` exécute Manim ; `core.py` gère dépendances, cache et mises à jour ; `srcedit.py` analyse l'AST Python et écrit des correctifs ciblés.
3. **Source d'un slide** : classe Python dérivée de `Slide` de Manim Slides, avec `construct(self)`, `self.add`, `self.play`, `self.next_slide`. Un `order.txt` fixe l'ordre. `manim.cfg` fixe résolution, cadence et fond.
4. **Modification visuelle** : l'app réécrit le Python puis vérifie par rendu ; objets calculés, boucles, certains tableaux et textes complexes restent partiellement éditables uniquement dans le code.
5. **Animation** : pas de timeline graphique d'animation ; écrire `self.play(...)` dans le panneau source ou via l'agent. Le simple ajout d'un objet n'est **pas** une animation.
6. **Copie de travail** : l'app travaille dans `~/Library/Application Support/Manimble/work`. Le terminal reçoit `MANIMBLE_DECK` (copie) et `MANIMBLE_ORIGINAL_DECK` (original). **Save to Original** copie les changements vers les sources originales. Lancer Git sur les sources originales **après** enregistrement, jamais modifier simultanément original et copie. Les `AGENTS.md`/instructions que l'app injecte dans la copie sont temporaires ; rappeler les règles du présent dépôt à l'agent.
7. **Partage** : projet dossier Python/ressources ou archive `.manimble`. Un paquetage peut manquer un fichier lu seulement par une branche de code jamais exécutée : rendre toutes les diapositives, puis vérifier le paquetage avec `manimbler --check`.

Version GitHub examinée : release **v0.4.7** du 2026-11-16 (vérifier les [releases](https://github.com/pachterlab/Manimble/releases) à l'installation). Sur `main` lors de l'examen, `engine/requirements.txt` épingle notamment `manim==0.21.0`, `manim-slides==5.7.0`, `biocartoon==0.4.3`. **Ne pas déduire ces versions de l'installation effective** : les relever après installation, et tester avant toute mise à jour non contrôlée.

## 3. Comment fonctionne BioCartoon

Sources : [catalogue/CLI/MCP](https://github.com/josephrich98/biocartoon), [éditeur](https://github.com/josephrich98/biocartoon-app), [NOTICE](https://github.com/josephrich98/biocartoon/blob/main/NOTICE.md), [source MCP](https://github.com/josephrich98/biocartoon/blob/main/catalog/src/mcp.rs), [site](https://biocartoon.com/).

- Catalogue d'environ **16 000 assets** à la date de lecture, agrégés depuis BioCartoon, Bioicons, Health Icons, NIAID NIH BioArt Source, OpenMoji, Reactome, SciDraw et Servier Medical Art. **Le total évolue** et varie légèrement entre les README/site.
- Catalogue SQLite téléchargeable, avec FTS, identifiant pérenne, titre, description, tags, auteur, collection, URL amont, URL image, `license`, `credit`, `svg_key`, `png_key`, checksum, variantes.
- **CLI Rust distribué sur PyPI** (`pip install biocartoon`, ou installateur `pipx`/`uv tool`) : recherche, inspection, téléchargement individuel, synchronisation, SQL en lecture seule ; `bulk-download` possible mais **non requis et déconseillé ici**.
- **MCP** : `biocartoon mcp`, outils `search_assets`, `get_asset`, `asset_variants`, `asset_image`, `browse_assets`, `list_sources`, `list_categories`, `sql_query`, `db_schema`, `list_templates`, `template_image`. **Aucun MCP local connecté ou installé par cette documentation.**
- **Éditeur web/desktop** distinct de la bibliothèque/CLI : composition de figures, fichier de projet `.biocartoon`. Code de l'éditeur sous **AGPLv3+**, code catalogue/CLI sous **BSD-2-Clause**. Réutiliser simplement des fichiers exportés n'impose pas la licence AGPL au présent dépôt, mais copier/modifier/distribuer le code de l'éditeur doit en respecter les termes.
- **Recherche non probante** : la recherche propose des correspondances proches, pas des représentations scientifiquement validées ; inspecter `asset_image`/l'aperçu et la notice avant intégration.

### Accès direct depuis Manimble

Dans Manimble : **Insert → BioCartoon Icons…** (installer le CLI depuis le panneau si nécessaire), rechercher par sujet, filtrer par collection/catégorie/licence, inspecter le crédit et insérer l'icône. Manimble copie l'asset dans le dossier du deck et conserve des informations de provenance dans ses métadonnées.

Examen du code `apps/macos/Sources/Manimble/BioCartoon.swift` et `engine/manimble/svg_icon.py` :

- Manimble récupère d'abord une image PNG et **essaie le SVG** lorsqu'il est disponible.
- Il normalise certains chemins SVG et compare leur rendu Manim à l'image de référence ; il conserve le **SVG** seulement si la conversion est fidèle, **sinon le PNG**.
- Textes SVG, dégradés, masques, filtres et certaines formes ne peuvent pas être fidèlement traduits en objets Manim : ne jamais promettre un SVG intégralement éditable. Vérifier le rendu final à taille réelle.
- Les assets peuvent être réutilisés hors connexion après première récupération, mais les nouveaux téléchargements et la synchronisation du catalogue nécessitent un accès réseau.

### CLI : recherche et provenance

```bash
# Si besoin, installer l'outil séparément ; n'est pas requis si Manimble l'a déjà installé
pipx install biocartoon
biocartoon --version
biocartoon --sources
biocartoon search "mitochondria" --icons --limit 10
biocartoon search "ribosome" --icons --file-type svg --limit 10
biocartoon search "nucleus" --icons --license CC0-1.0 --license PD --limit 10

# Remplacer ID_VERIFIE par un identifiant réellement sélectionné :
biocartoon get ID_VERIFIE
biocartoon get ID_VERIFIE --json
biocartoon fetch ID_VERIFIE --out assets/
# 'fetch' récupère le SVG s'il existe, sinon le PNG
```

Le CLI est optionnel quand le panneau BioCartoon de Manimble suffit. **Ne pas télécharger des images automatiquement sur un simple score de recherche** et ne jamais publier d'assets du projet dans la bibliothèque BioCartoon sans décision explicite.

### Acquisition automatisée par ID sélectionné (dans ce dépôt seulement)

Après une recherche via le panneau Manimble ou `biocartoon search`, récupérer **uniquement l'icône retenue** avec le CLI **local de `viz-bio-cell-mol`**, sans développer un second index :

```bash
# Installer la commande locale dans son propre venv : ne pas écraser le scifig de scientific-figures
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .
# Installer séparément la CLI officielle BioCartoon si elle n'est pas déjà présente
biocartoon search 'ribosome' --icons --limit 15
scifig assets biocartoon-acquire BA001505
# Alias pour éviter toute collision entre projets :
vizbio assets biocartoon-acquire BA001505
```

La commande exécute **`biocartoon get ID --json`** puis **`biocartoon fetch ID --png/--svg --out ... --json`** en arguments contrôlés (sans shell). Le PNG de référence est conservé. Le SVG n'est acquis que s'il est publié et passe les contrôles XML élémentaires ; en cas d'erreur/risque, l'acquisition automatique se rabat sur le PNG. **L'équivalence visuelle SVG/PNG est exclusivement contrôlée par Manimble**, pas par cette commande.

Sorties : `.vizbio/assets/biocartoon/items/<ID>/...` et **`.vizbio/assets/biocartoon/manifest.json`**. Le manifeste associe ID, titre, collection, auteur, URL, crédit, licence, date, fichier/format et SHA-256, avec un statut `svg_fidelity` explicite et une revue scientifique en attente. Un changement d'octets existants est refusé sans `--force`. La commande ne recherche pas les icônes, ne les classe pas, ne les téléverse pas et n'installe pas de dépendance.

Les téléchargements individuels sont ignorés par Git par défaut, tandis que le manifeste peut être versionné pour consigner les identifiants et les SHA-256. Pour une présentation portable, inclure explicitement les images utilisées dans le deck/package Manimble conformément à leurs licences.

**Formats animés :** export **MP4** depuis Manimble. Pour une courte boucle ou un aperçu GIF :

```bash
python3 scripts/manimble/mp4_to_gif.py animation.mp4 -o preview.gif --width 720 --fps 12
```

Pour un rendu GIF fidèle, vérifier lisibilité, cadence et taille. Le GIF dérive du MP4, pas du code source. Voir [`MANIMBLE_PRODUCTION_PLAYBOOK.md`](MANIMBLE_PRODUCTION_PLAYBOOK.md) et [`AGENT_WORKFLOW.md`](AGENT_WORKFLOW.md).

---
## 4. Licences et crédit scientifique — contrôle par icône

**La licence du catalogue/éditeur n'est pas celle des images.** Chaque illustration conserve la licence de sa collection ou de son auteur :

- BioCartoon propre et Health Icons : fréquemment **CC0** ; NIH NIAID BioArt : vérifier le statut par item (souvent domaine public) ;
- Reactome, Servier, nombreuses SciDraw/Bioicons : **CC BY**, attribution explicite obligatoire ;
- OpenMoji et certaines Bioicons : **CC BY-SA**, attribution et obligations de partage à l'identique pour les adaptations ;
- autres variations : voir précisément le champ `license` et `license_url` de l'asset.

Pour chaque icône effectivement utilisée : conserver **ID, nom, auteur, collection, licence exacte, `credit`, `source_url`, date d'accès, fichier/diapositive, adaptations, rôle DATA/MODEL/ILLUSTRATION**. Les licences exigeant une attribution doivent être respectées dans les supports distribués (ex. diapositive crédits, notes ou notices selon l'usage). En contexte de publication, vérifier aussi les conditions de la revue et les obligations liées aux modifications.

Distinguer :
- **DATA** : courbe/structure/donnée scientifique traçable, pas l'icône qui la représente ;
- **MODEL** : organite, protéine ou mécanisme stylisé dont la morphologie est vérifiée ;
- **ILLUSTRATION** : flèche, transition, déplacement ou exemple narratif, non simulation.

Un pictogramme « protéine mutée », un rayon lumineux ou un déplacement ne prouvent aucun effet mécanistique.

## 5. Routage recommandé par tâche

| Besoin | Outil prioritaire | Sortie |
|---|---|---|
| Expliquer une substitution, épissage, CNV, voie de signalisation, flux d'analyse | **Manimble + BioCartoon** (ou SVG vérifié) | MP4 + deck Python ; PNG/PDF |
| Figure biologique statique, composition visuelle | **BioCartoon** / SVG | SVG/PNG/PDF selon éditeur et nécessité |
| Réutiliser une vue d'organite issue d'un asset validé | **Blender → PNG/MP4 → Manimble** | composant sans texte puis annotation sur slide |
| Structure PDB, interfaces et changements de point de vue | **Blender + Molecular Nodes** | PNG/MP4, puis Manimble si utile |
| Diffusion/reaction-diffusion quantitativement simulée | **MCell/CellBlender** et contrôles | séquence ou vidéo scientifique |
| Analyse graphique quantitative destinée à publication | **scientific-figures** | figure source + export, éventuellement animée ensuite |

Enchaînement minimal :

```text
Question scientifique + sources vérifiées
  -> storyboard (une idée principale par build)
  -> choix 2D / 3D / simulation
  -> assets validés + provenance/licences BioCartoon si utilisés
  -> deck Python (Manim + Manim Slides) édité dans Manimble
  -> contrôle scientifique et visuel
  -> MP4 pour animation dans PowerPoint/Keynote/Google Slides
  -> projet Python + manifeste + crédits conservés
```

## 6. Installation et utilisation sur MacBook Air M2 / 8 Go

**Manimble nécessite macOS 13+ et prend en charge Apple Silicon nativement.** Approche la moins intrusive :

1. Télécharger le DMG signé depuis les [releases officielles](https://github.com/pachterlab/Manimble/releases/latest) puis installer dans Applications.
2. Au premier lancement, laisser l'app **proposer** l'environnement Python/Manim et TinyTeX s'ils manquent. Cela installe des composants dans la Library de l'utilisateur ; ne pas lancer par défaut les scripts de compilation système.
3. Ouvrir un deck de test, par exemple [`examples/manimble_biocartoon/deck/`](../examples/manimble_biocartoon/deck), à **720p, 30 FPS**, et enregistrer les versions effectivement utilisées.
4. Tester l'insertion d'une icône BioCartoon et un `self.play(...)`, puis exporter la diapositive animée en MP4.
5. Insérer la vidéo dans un PowerPoint 16:9 et vérifier la lecture. Garder les sources du deck séparément du fichier PPTX.

Conseils M2/8 Go : scènes 2D simples ; quelques icônes plutôt que des centaines de chemins SVG ; textures légères ; rendu 720p pour itération, 1080p pour livraison ; éviter Blender + Manimble + navigateur lourd simultanément si la mémoire sature ; exporter la vidéo une fois validée. **Performance réelle non benchmarkée sur cette machine.**

Utilisation par Codex/Claude depuis le terminal de Manimble : **View → Show Terminal**, lancer l'agent désiré dans la *copie de travail*, demander de changer une seule slide à la fois, vérifier le rendu, puis **File → Save to Original**. Ne pas lancer un second rendu concurrent depuis l'agent lorsque Manimble fait déjà le rendu.

## 7. Export : limites importantes

- **Export PowerPoint** : texte brut éventuellement éditable ; formules, figures, tables et formes peuvent être rasterisées. **Les animations Manim ne deviennent pas des animations natives PPTX** ; les builds peuvent être exportés comme diapositives distinctes, mais leur mouvement est perdu.
- **Animation dans PowerPoint/Keynote/Google Slides** : **Exporter en MP4**, puis insérer la vidéo.
- **PDF** : captures par build ou diapositive finale ; pas de mouvement.
- **MP4** : résolution de 720p à 4K ; audio absent sauf script/narration choisi ; chaque build peut tenir sa dernière image un temps défini.
- **Python** : conserver les fichiers sources, assets et manifests pour l'édition future.
- **PNG/SVG** : ne pas supposer qu'une icône importée en SVG restera vectorielle ; contrôler chaque cas. Un MP4 standard ne fournit pas la transparence PNG.

Sources : [export](https://github.com/pachterlab/Manimble/blob/main/docs/sharing/export.md), [limitations](https://github.com/pachterlab/Manimble/blob/main/docs/reference/limitations.md).

## 8. Tests d'acceptation à faire **localement** avant validation

- [ ] macOS 13+, Manimble version effective, Python, Manim, Manim Slides, BioCartoon CLI et FFmpeg constatés ; mémoire/temps de rendu mesurés sur M2/8 Go.
- [ ] Deck fourni ouvert dans Manimble, animation affichée sans erreur, aller-retour édition canvas ↔ source contrôlé.
- [ ] Un asset BioCartoon inséré, identifiant et licence enregistrés, fidélité SVG/PNG et présence des crédits vérifiées.
- [ ] Export MP4 1080p/30 FPS lisible et lecture **effective** dans PowerPoint/Keynote ; différences PPTX vs vidéo constatées.
- [ ] Save to Original, `git diff`, packaging `.manimble` et `manimbler --check` réussis.
- [ ] Contrôle orthographe, contrastes, taille des légendes, fidélité mécanistique, simplifications, attribution et durée de chaque build.

**Statut au 2026-11-17 : audit documentaire/code terminé ; test applicatif et revue scientifique d'un exemple final encore à faire.** Aucune dépendance installée et aucun contenu tiers importé par cette intégration.
