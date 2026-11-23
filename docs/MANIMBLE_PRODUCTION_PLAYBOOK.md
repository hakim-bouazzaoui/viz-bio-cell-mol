# Guide opérationnel — Manimble prioritaire

**Source canonique des méthodes de production d'une animation ou de diapositives à partir du code.** Complète [`AGENT_WORKFLOW.md`](AGENT_WORKFLOW.md) et [`MANIMBLE_BIOCARTOON_WORKFLOW.md`](MANIMBLE_BIOCARTOON_WORKFLOW.md).

## 1. Choisir le moteur

Pour des cours de biologie, génétique, oncologie moléculaire et figures pédagogiques : commencer avec **Manimble/Manim Slides**. Construire les structures 3D uniquement si les relations spatiales ou des données réelles l'exigent. La réutilisation de dessins existants est préférée à leur reconstruction.

Le workflow fonctionne avec tout agent capable d'éditer les sources Python : ChatGPT, Claude, Codex, Hermes, etc. L'application Manimble n'est nécessaire que pour le canvas et l'export via son interface ; le deck demeure du code standard Manim Slides.

## 2. Dossier maître éditable

```text
cours-ou-figure/
  storyboard.md
  scientific_notes.md
  deck/
    common.py
    slides.py
    order.txt
    manim.cfg
    AGENTS.md                  # instructions portables du deck, si déplacé
    asset-name.png / .svg      # éléments réellement utilisés, ou chemins relatifs contrôlés
  assets/
    provenance.json           # ou manifeste BioCartoon local
  exports/
    animation.mp4             # dérivé, pas source de vérité
    preview.gif               # optionnel
```

La structure officielle du deck Manimble est décrite dans `docs/reference/deck-format.md` en amont. `order.txt` liste les noms des classes `Slide`. Chaque classe définit `construct`. `self.play(...)` anime, `self.next_slide()` sépare les étapes de présentation. Les éléments de la diapositive doivent être ajoutés **avant** leur dernière instruction `play`/`wait` pour apparaître dans le bon build.

### Exemple de séquence

```python
from manim import *
from manim_slides import Slide

class VariantSlide(Slide):
    def construct(self):
        title = Text("Substitution nucléotidique", font_size=42).move_to((0, 2.8, 0))
        sequence = Text("A C T G A", font_size=56).move_to((0, 0.5, 0))
        self.play(FadeIn(title), Write(sequence), run_time=0.8)
        self.next_slide()
        changed = Text("A C C G A", font_size=56).move_to((0, 0.5, 0))
        self.play(Transform(sequence, changed), run_time=0.8)
```

Conserver **une déclaration explicite par objet**, des arguments littéraux et des positions simples lorsque l'utilisateur doit déplacer ces éléments depuis le canvas. Les boucles et helpers complexes réduisent parfois l'éditabilité par l'interface ; ils restent appropriés pour les objets générés en masse ou purement programmatiques.

## 3. Trouver puis acquérir des illustrations existantes

1. **Chercher** avec `biocartoon search "mitochondria" --icons --limit 20` ou le panneau **Insert → BioCartoon Icons…**. Ne jamais réimplémenter le moteur de recherche, son classement ou les filtres.
2. **Vérifier** le résultat sélectionné : titre, auteur, collection, tags, description, plausibilité scientifique et licence.
3. **Acquérir** seulement l'ID retenu : `scifig assets biocartoon-acquire <ID>` ou `vizbio assets biocartoon-acquire <ID>` depuis le venv de ce dépôt.
4. La commande appelle `biocartoon get <ID> --json`, puis `biocartoon fetch <ID> --png --out ... --json` et, si disponible, `biocartoon fetch <ID> --svg --out ... --json`. **Ne jamais concaténer l'ID dans une chaîne shell**. Les métadonnées sont vérifiées ; les fichiers sont inspectés pour leur format et leur sécurité de base ; le manifeste enregistre auteur, crédit, licence, source, hash SHA-256, chemins et date.
5. La commande garde le **PNG de référence** et le SVG optionnel s'il existe et passe les contrôles de sécurité. En cas de SVG dangereux ou impossible à télécharger, elle conserve le PNG. **Un SVG acquis n'est pas encore garanti fidèle : seul le contrôle visuel/normaliseur de Manimble peut décider du rendu final utilisé** ; utiliser le PNG si nécessaire.
6. Pour les assets intégrés directement par le panneau Manimble, garder leur crédit ; le panneau appelle lui-même `biocartoon search` et `biocartoon fetch`, teste le rendu SVG via son moteur, et retombe sur le PNG. Ne pas réécrire cette intégration.
7. Les licences sont **individuelles** ; ne pas assimiler la licence BSD de la CLI à celles des images. Enregistrer l'attribution dans les supports diffusés lorsque requis.

Ne pas importer l'intégralité du catalogue pour une seule figure. Ne pas prendre un SVG source comme preuve d'exactitude scientifique.

### Insérer l'asset acquis dans Manim / Manimble

Une acquisition dans `.vizbio/assets/biocartoon/items/` ne déplace **pas automatiquement** l'image dans un deck. Pour rendre le projet Manimble autonome, copier **le fichier retenu** dans le dossier `deck/` (ou un asset local empaqueté avec le projet), en conservant son ID et le manifeste de provenance. Le plus simple reste d'utiliser directement le panneau BioCartoon de Manimble, qui réalise déjà insertion, contrôle visuel SVG et copie des fichiers.

Pour un PNG vérifié et présent à côté de `slides.py` :

```python
from pathlib import Path
from manim import *
from manim_slides import Slide

class CellStructure(Slide):
    def construct(self):
        icon_path = Path(__file__).resolve().parent / 'BA001505.png'
        icon = ImageMobject(str(icon_path)).set_height(2.5).move_to((2.8, 0, 0))
        caption = Text('Illustration : vérifier la signification et les crédits', font_size=26).move_to((0, -2.5, 0))
        self.play(FadeIn(icon), FadeIn(caption), run_time=0.8)
```

Pour un SVG **déjà contrôlé visuellement contre son PNG de référence**, remplacer `ImageMobject(str(icon_path))` par `SVGMobject(str(icon_path))` et adapter l'extension en `.svg`. Si Manimble détecte un rendu SVG discordant, rester en PNG plutôt que forcer le vectoriel.

Le nom `BA001505` ci-dessus est uniquement un **exemple d'identifiant de la documentation BioCartoon** : ne pas prétendre que l'image existe dans le deck tant qu'elle n'a pas été réellement acquise et copiée. Conserver les informations de crédit/licence dans le manifeste et le support distribué.

## 4. Modifier une diapositive avec n'importe quel agent

- Préparer un storyboard et découper l'explication en builds significatifs ; garder une idée centrale par étape.
- Écrire `common.py` (thème, couleurs), `slides.py` (objets explicites et animations), `order.txt` (ordre), `manim.cfg` (16:9, 720p/30 FPS en prévisualisation).
- Dans Manimble, travailler sur `MANIMBLE_DECK` et **sauvegarder vers l'original** avant Git. Un agent qui n'a pas l'application peut éditer le deck mais ne doit pas prétendre l'avoir rendu.
- Contrôler les simplifications, les sources et le caractère illustratif des mouvements (DATA/MODEL/ILLUSTRATION).

## 5. Export MP4 prioritaire, GIF si utile

**Manimble :** `File → Export To → Movie (.mp4, with animations)`. L'export accepte une sélection de slides, 720p à 4K, une durée de maintien du dernier frame par build et des FPS configurables. L'encodage vérifié dans le code amont utilise FFmpeg, H.264 (`libx264`), `yuv420p` et `faststart`, sans audio sauf export scénarisé avec narration.

**Paramètres conseillés (non benchmarkés localement)** : 720p/30 FPS pour le travail, 1080p/30 FPS pour les cours et PowerPoint, 4K seulement si utile. Les cycles courts et répétitifs peuvent aussi être exportés comme GIF **à partir du MP4** via `scripts/manimble/mp4_to_gif.py`; ce n'est pas un export natif Manimble documenté.

```bash
python3 scripts/manimble/mp4_to_gif.py animation.mp4 -o preview.gif --width 720 --fps 12
```

**PowerPoint** : importer le fichier MP4 comme vidéo. L'export PPTX de Manimble crée des slides avec images/texte, **sans reproduire les animations Manim comme objets PowerPoint natifs**. Conserver les sources Python et toute la provenance pour les futures modifications.

## 6. Validation

- [ ] Source Python analysable ; tous les noms du `order.txt` existent ;
- [ ] Assets réellement présents, hashes vérifiés, licence et crédit enregistrés ;
- [ ] Bonne représentation scientifique, transformations documentées, aucune animation trompeuse ;
- [ ] Canvas/animations dans Manimble testés sur machine équipée, ou déclarés **non testés** ;
- [ ] Export MP4 réellement relu ; GIF éventuellement vérifié ; insertion PowerPoint réelle contrôlée ;
- [ ] Sources `*.py`, manifests et assets conservés, rendus considérés comme dérivés.

**Ne jamais promettre un MP4, GIF ou SVG converti si l'agent n'a pas effectivement exécuté l'outil correspondant.**

---

## 7. Installation headless sur Mac Apple Silicon, parallélisation multi-agents (2 à 3 diapos max) et garde-fous anti-slop

Lorsque l'agent dispose d'un terminal local sur macOS Apple Silicon (`arm64`), il peut installer, rendre, contrôler et exporter un diaporama complet **sans ouvrir `Manimble.app`**.

### 7.1 Installation déterministe (`pycairo` / `xcb.h`, `cairosvg`, `pilcompat`)

Sur macOS Homebrew, `cairo-xcb.h` inclut `<xcb/xcb.h>` dans `/opt/homebrew/include` (absent de `cairo.pc`). Passer `CFLAGS="-I/opt/homebrew/include"`, `LDFLAGS="-L/opt/homebrew/lib"` et `DYLD_FALLBACK_LIBRARY_PATH="/opt/homebrew/lib:/usr/local/lib"`, puis activer `manimble.pilcompat.install()` avant tout import de `manim` (`Pillow>=13` avec `manim==0.21.0`) :

```bash
uv venv --python 3.12 .mb_venv
export PATH="$PWD/.mb_venv/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
export PKG_CONFIG_PATH="/opt/homebrew/lib/pkgconfig:/opt/homebrew/share/pkgconfig"
export CFLAGS="-I/opt/homebrew/include"
export LDFLAGS="-L/opt/homebrew/lib"
export DYLD_FALLBACK_LIBRARY_PATH="/opt/homebrew/lib:/usr/local/lib"

uv pip install --python .mb_venv/bin/python \
  "biocartoon>=1.0.0" "manim==0.21.0" "manim-slides==5.7.0" \
  Pillow python-pptx svgelements cairosvg matplotlib
```

Pour BioCartoon : lancer `biocartoon sync` une fois (sans pointer `BIOCARTOON_DB` vers un fichier inexistant), générer un PNG RGBA 768 px avec `cairosvg`, tester `manimble.svg_icon.prepare({"svg": ..., "png": ..., "out": ...})` (`IoU > 0.9, off < 0.03`), et **inspecter visuellement une planche-contact PNG** de tous les candidats avant de retenir les IDs dans `assets/biocartoon/CATALOG.md`.

### 7.2 Rendu rapide sans film, export PDF 16:9 et PPTX éditable headless

- **Rendu statique rapide (`< 1 s` par diapo)** : hors écriture vidéo (`write_to_movie=False`), `Slide.render()` échoue dans `manim_slides` (`Cannot merge an empty list of files!`). Appeler directement `manim.Scene.render(scene)` puis récupérer `scene.renderer.camera.get_image()`, et vérifier que tous les objets restent dans `[-config.frame_width/2, +config.frame_width/2] × [-config.frame_height/2, +config.frame_height/2]`.
- **Export natif sans interface graphique** :
  - PDF 16:9 haute définition : assembler les PNG 1920×1080 ordonnés avec Pillow à `resolution=144.0` (`960 × 540 pt`).
  - PowerPoint `.pptx` éditable : instancier `manimble.core.Manimble(deck=..., python=..., cache=...)` et appeler `manimble.export.build_pptx(app, out_pptx, builds=False, editable=True)`.

### 7.3 Parallélisation multi-agents (2 à 3 diapositives maximum par sous-agent)

1. Découper `deck/` en modules indépendants (`s01_intro.py`, `s02_synthese.py`, `s03_qcm01.py`, ...) ordonnés par `deck/order.txt`, à raison de **2 à 3 diapositives maximum par sous-agent**.
2. Verrouiller au préalable `deck/common.py`, le cahier des charges épuré (`SLIDE_SPEC.md`) et un test de rendu sur la diapositive la plus dense avant de lancer les sous-agents.
3. Copier `.engine/manimble` et `.mb_venv` directement dans le workspace partagé (avec `media_dir` dans `/tmp/`) afin que tous les sous-agents rendent et inspectent visuellement leurs PNG dans le sandbox standard sans erreur de permission ni conflit de fichiers.

### 7.4 Règles strictes Anti-LLM et Anti-Slop (bloquantes par analyse AST)

Bloquer automatiquement avant rendu toute chaîne de caractères contenant :
- tirets cadratins (`—`) ou demi-cadratins (`–`), points médians décoratifs (`·`), barres (`|`) ou flèches ASCII (`->`, `=>`) ;
- références internes de travail sur les diapositives projetées (`[Poly ...]`, `[Oral ...]`) ;
- sur-titres de section ou bandeaux méta (`CORRECTION OFFICIELLE`, `SYNTHÈSE OFFICIELLE`, `CHECKLIST`, `À vous (45 s)`, `Durée conseillée`, `Format séance`) ;
- formules de coaching génériques (`À retenir`, `Piège`, `Astuce`, `Méthode`).

Sur le plan visuel : fond blanc pur `#FFFFFF`, aucune mosaïque de cartes grises ni boîtes pastel rouges/vertes, tableaux **booktabs** sobres, captures officielles de cours conservées intactes sur les diapositives de réponse et schémas vectoriels Manim + BioCartoon réservés aux diapositives d'explication et de synthèse.
