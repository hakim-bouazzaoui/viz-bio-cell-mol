# Profil matériel — MacBook Air M2 / 8 Go

**Machine initiale :** MacBook Air, Apple M2, 8 Go de mémoire unifiée.

## Conclusion

La machine est suffisante pour démarrer et produire la majorité des supports pédagogiques visés, à condition de privilégier des scènes raisonnables et de ne pas traiter le MacBook Air comme une station de rendu.

## Ce qui doit fonctionner confortablement

- Blender 5.1+ et modélisation standard ;
- Geometry Nodes de complexité modérée ;
- Molecular Nodes sur des protéines/complexes raisonnables ;
- représentations cartoon, ribbon, surface et sélections de domaines/résidus ;
- figures 16:9 et PNG transparents ;
- animations pédagogiques en EEVEE ;
- petites simulations MCell ;
- pilotage Blender via MCP et Codex/Astra.

## Ce qui peut devenir limitant

- grosses trajectoires MD chargées entièrement en mémoire ;
- très grandes assemblées atomistiques ;
- plusieurs structures complexes affichées atome par atome ;
- volumétrie et textures très haute résolution ;
- longues animations Cycles ;
- simulations ou Geometry Nodes générant des millions d'instances réelles ;
- Blender + Codex + navigateur + autres applications lourdes ouverts simultanément.

## Stratégie par défaut

### Rendu

- **EEVEE par défaut**.
- **Cycles à la demande**, surtout pour des images statiques ou des plans courts.
- Pour une animation longue : rendre en séquence PNG/EXR plutôt que directement en MP4, puis encoder ensuite.

### Molecular Nodes

Pour les grosses structures :

1. commencer en cartoon/ribbon ;
2. masquer les chaînes non pertinentes ;
3. ne passer en ball-and-stick/atomistique que sur une sélection locale ;
4. éviter les surfaces trop denses si elles n'apportent rien pédagogiquement ;
5. ne charger une trajectoire MD que si elle est réellement nécessaire.

### Geometry Nodes

- utiliser l'instancing plutôt que dupliquer de la géométrie réelle ;
- éviter `Realize Instances` tant qu'il n'est pas nécessaire ;
- exposer un paramètre `detail_level` dans les assets complexes ;
- prévoir un mode `preview` et un mode `final`.

### CellBlender / MCell

Commencer par de petites géométries et populations. Une simulation scientifiquement utile peut être calculée séparément du rendu final ; Blender n'a pas besoin de tout afficher simultanément.

## Mémoire unifiée : point critique

Les 8 Go sont partagés entre macOS, le CPU et le GPU. Une scène qui paraît acceptable en nombre d'objets peut donc provoquer du swap lorsque Blender, Molecular Nodes et d'autres applications utilisent la mémoire en même temps.

Signes à surveiller :

- interface Blender qui devient nettement moins réactive ;
- swap important dans Moniteur d'activité ;
- rendu qui ralentit fortement après plusieurs minutes ;
- fermeture forcée d'applications pour manque de mémoire.

Dans ce cas, réduire d'abord la géométrie et les données chargées avant de réduire la qualité pédagogique.

## Politique du projet

Les assets doivent rester utilisables sur cette machine lorsque c'est raisonnable. Chaque composant complexe devrait à terme proposer :

- un mode `PREVIEW_LOW`;
- un mode `TEACHING`;
- un mode `FINAL_HIGH`.

Le rendu lourd pourra être déporté plus tard sur une machine plus puissante sans changer le storyboard ni les sources scientifiques.
