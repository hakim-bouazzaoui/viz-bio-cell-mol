# Rendu moléculaire : mol-blender prioritaire, schémas simples conservés

**Décision : 2026-11-20.** Références : [mol-blender](https://github.com/magnusbauer/mol_blender) et [galerie](https://500.kim/resources/slop). Le logiciel tiers est une dépendance **optionnelle**, exécutée à l'extérieur du dépôt. **Aucune installation, aucun rendu réel et aucune connexion MCP n'est implicite.**

## Quand utiliser quel moteur ?

| Situation | Route | Nature scientifique |
|---|---|---|
| Protéine, complexe, ADN ou ARN **avec coordonnées fiables** PDB/mmCIF | **mol-blender** via sa CLI officielle (PyMOL + Molecular Nodes + Blender) ; rendu de structure et presets | `DATA` si les coordonnées et sélections sont vérifiées ; statut expérimental ou prédit à indiquer |
| Composition 3D moléculaire libre avec éléments de scène, édition avancée ou contraintes non couvertes par les presets | Import Molecular Nodes directement dans Blender, ou Blender MCP après vérification | `DATA` pour coordonnées, `MODEL`/`ILLUSTRATION` pour les ajouts |
| Séquence ADN/ARN, codons, transcription, domaine abstrait, protéine générique, pictogramme, membrane, hélice pédagogique **sans coordonnées** | **Manimble / BioCartoon** en 2D ; composants Geometry Nodes et anciens générateurs Blender en 3D | `MODEL` ou `ILLUSTRATION` ; ne pas inventer de structure atomique |
| Trajectoire réelle de dynamique moléculaire, simulation de liaison, phénomène réaction-diffusion | Molecular Nodes / VMD pour trajectoire existante ; MCell ou simulation adaptée pour dynamique calculée | `DATA` avec méthode, unités et temps documentés |
| Figure quantitative / multipanneaux de manuscrit | Dépôt `scientific-figures` | Selon la source et les analyses |

**Règle pratique :** si une structure réelle adaptée existe et que l'objectif est son apparence ou son inspection, **commencer par mol-blender**. S'il faut seulement expliquer un concept (ex. double hélice symbolique, récepteur monodomaine, séquence codante), **garder l'ancienne voie simple**. Aucun basculement automatique vers une géométrie fictive en cas d'erreur d'import/rendu.

Les générateurs `projets/systeme-endomembranaire-v1/scripts/`, les assets `VALIDATED`, les scènes `.blend` et les Geometry Nodes existants **ne sont ni supprimés ni migrés**. Leur statut `MODEL` reste explicite. Manimble reste prioritaire pour la composition de cours/animations 2D : y importer le PNG ou la vidéo moléculaire rendue, et conserver séparément sa source/manifeste.

## Installer et vérifier (environnement séparé)

Consulter **les versions et instructions amont** avant installation : [README](https://github.com/magnusbauer/mol_blender), [AGENTS](https://github.com/magnusbauer/mol_blender/blob/main/AGENTS.md), [runtime](https://github.com/magnusbauer/mol_blender/blob/main/mol_blender/runtime.lock.json). À la révision examinée, l'outil verrouille **Blender 5.0.1, Molecular Nodes 4.5.10, Python 3.11** ; notre projet utilise Blender **5.1+**. **Ne pas installer les dépendances amont dans le Blender 5.1+ ni dans l'environnement Python de Manimble.**

Exemple, à exécuter *seulement sur une machine autorisée* :

```bash
git clone https://github.com/magnusbauer/mol_blender.git
cd mol_blender
uv sync --locked --extra mcp
source .venv/bin/activate
# Suivre AGENTS.md pour un PyMOL compatible et la configuration du runtime.
mol-blender setup --install-runtime --pymol-python /chemin/vers/pymol/python
mol-blender doctor
```

Sur Apple Silicon, le runtime dédié s'installe dans une zone utilisateur. Pour isoler encore davantage : `MOL_BLENDER_HOME="$PWD/.runtime"`. Le MacBook Air M2/8 Go sert d'abord aux structures modestes, `--rough`, petites résolutions et vues statiques. Le rendu GPU distant Slurm/Apptainer existe **dans le projet amont**, mais n'est pas configuré ici et ne doit jamais être déployé automatiquement.

Installer séparément **notre** CLI depuis la racine de `viz-bio-cell-mol` (`python -m pip install -e .` dans son venv). La commande `vizbio` ne remplace pas le binaire `mol-blender` :

```bash
vizbio molecules doctor --mol-blender-bin /chemin/vers/mol_blender/.venv/bin/mol-blender
mkdir -p renders/molecules
vizbio molecules render exemples/structure.cif -o renders/molecules/protein.png \
  --preset mint_sky_assembly --rough --save-blend \
  --mol-blender-bin /chemin/vers/mol_blender/.venv/bin/mol-blender
```

`exemples/structure.cif` désigne **un fichier réel préalablement obtenu** depuis RCSB PDB ou une autre source légitime ; cette commande n'en télécharge pas. `vizbio molecules render` est un **adaptateur très mince** : il valide les chemins, refuse l'écrasement, protège les sessions `.pse` par un consentement explicite (`--trusted-pse`), appelle `mol-blender render` sans shell et exige un PNG et un `NAME.render/manifest.json`. Il ne réimplémente ni PyMOL, ni Molecular Nodes, ni les presets, ni la géométrie. L'outil amont écrit son `resolved-style.json`, ses logs, les hashes et éventuellement `render.blend` dans `NAME.render/`. Pour un travail avancé, appeler directement sa CLI ou son MCP documenté.

**Animation optionnelle :** `vizbio molecules render structure.cif -o renders/molecules/rotate.png --animation rock --duration 2 --fps 12 --rock-angle 10` (et `--gif` si justifié). Les orbites caméra et transitions de présentation ne sont **pas** des trajectoires biologiques. Pour des recettes avancées (révélation de site, états moléculaires), suivre le mode Studio/PyMOL amont et vérifier l'origine de chaque état.

## Reproductibilité et contrôle scientifique

Avant de valider un rendu ou d'en faire un composant réutilisable :

1. Identifier la structure **exacte** (identifiant PDB/DOI, organisme, isoforme, chaîne, résolution, ligand, état biologique, date, fichier source et SHA-256). Distinguer structures expérimentales et modèles prédits ; exposer l'incertitude des prédictions.
2. Documenter la sélection chaînes/résidus, les modifications de préparation par PyMOL, la pose caméra, le preset/style résolu et la version réelle du runtime. Les presets de la galerie sont des **styles**, pas des orientations ou sélections scientifiques universelles.
3. Inspecter la correspondance entre le rendu et les coordonnées. Une IA génératrice peut retoucher **l'arrière-plan**, mais toute modification de la protéine ou de ses interactions requiert une nouvelle comparaison à la structure ; le rendu original doit être conservé.
4. Séparer l'objet moléculaire `DATA` de l'habillage `ILLUSTRATION` et de tout composant simplifié `MODEL`. Une annotation de variant n'autorise pas à créer une déformation ou une relation de liaison fictive.
5. Garder les outputs dans `renders/` (non committés par défaut). Enregistrer dans le manifeste du projet le chemin du `NAME.render/manifest.json`, la référence du fichier source, le statut de revue et les crédits/citations. Si un `.blend` devient un asset `VALIDATED`, suivre `assets/COMPOSANTS.md` et la revue scientifique habituelle.
6. Vérifier les licences : **code client MIT, scripts de rendu Blender GPL-3.0-or-later, dépendances tierces avec licences propres** (voir [THIRD_PARTY_NOTICES](https://github.com/magnusbauer/mol_blender/blob/main/THIRD_PARTY_NOTICES.md)). Ne pas copier le moteur dans ce dépôt ni présenter le runtime combiné comme MIT seul.
7. Ne traiter **aucune donnée patient identifiable** dans cette chaîne. N'ouvrir que des sessions PyMOL `.pse` de confiance : elles peuvent exécuter du code. Les fichiers de structure publiés et les commandes locales ne nécessitent pas de serveur distant.

## Vérifications automatisées et limites

- Les tests `tests/test_molecular_adapter.py` simulent uniquement la **CLI officielle** : routage des arguments, sécurité PSE, refus d'écrasement, gestion d'erreurs et vérification du manifeste. Ils sont **hors réseau**.
- Un test complet sur Mac doit appeler `mol-blender doctor`, rendre une vraie structure publique `.cif` en PNG, vérifier `NAME.render/manifest.json` et éventuellement ouvrir `render.blend`. Tester ensuite un montage réel dans Manimble. **Le succès de la CI n'établit pas la compatibilité native Blender/Molecular Nodes sur le Mac.**
- Ne jamais signaler « rendu réel validé » sur la seule base d'un faux exécutable en tests.
