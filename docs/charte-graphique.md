# Charte graphique — orange

## Couleurs

| Rôle | Nom | Hex |
|---|---|---|
| Principale | Orange iTech | `#D4450C` |
| Survol, états actifs | Orange brûlé | `#A8340A` |
| Fonds légers | Orange pâle | `#FFEDE0` |
| Texte, pied de page | Anthracite | `#16181D` |
| Texte secondaire | Gris | `#4A4F5A` |
| Fond alterné | Gris clair | `#F7F7F8` |
| Bordures | Gris trait | `#E5E7EB` |

Contraste calculé : blanc sur `#D4450C` = 4,5:1 (AA, limite basse), blanc sur `#A8340A` = 6,6:1. Sur fond sombre `#16181D` : `#FF6A1A` = 6,2:1.
Règle d'usage : l'orange sert aux actions (boutons, liens, bandeau de valeurs). Les grands aplats orange restent rares.

## Typographie

- Titres et texte : Inter (repli : police système). Logo : Poppins
- Titres en gras, interlettrage légèrement resserré
- Texte courant 16 px minimum, interligne 1,6

## Logo

Un bouclier orange (sécurité) contenant un « i » dont les branches forment un circuit (informatique), suivi du mot « iTech » en anthracite et de « SOLUTIONS » en orange, en capitales espacées. Police : Poppins.

Fichiers : `assets/img/logo.svg` (fond clair), `logo-dark.svg` (fond sombre), `favicon.svg` (bouclier seul). Le texte est converti en tracés : le rendu est identique partout. Pour modifier le logo : `python3 tools/build-logo.py`.
À faire : image de partage réseaux sociaux 1200 × 630 (`og-image.png`), version monochrome.

## Composants

- Boutons : plein orange (action principale), contour orange (secondaire), arrondis complets
- Cartes : fond blanc, bordure grise, rayon 14 px, ombre légère au survol
- Bandeau de valeurs : Accueil, Rapidité, Proximité (valeurs de XEFI Castelnaudary)
- Icônes : à choisir dans un seul jeu, trait uniforme

## Ton rédactionnel

Phrases courtes, concrètes, sans jargon. On dit ce que l'on fait et pour qui.

## Variante bordeaux

Si l'orange ne convient pas : principale `#7B1E3A` (blanc dessus = 10:1), hover `#5C1228`, fond léger `#F6E8EC`. Il suffit de changer les trois variables `--brand*` de `assets/css/style.css` et les couleurs de `tools/build-logo.py`.
