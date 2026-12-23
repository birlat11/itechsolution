# itechsolution

Refonte complète de [itechsolutions.fr](https://itechsolutions.fr/) — ITECH SOLUTIONS (XEFI Castelnaudary), 5 rue Joliot Curie, 11150 Bram.

## Objectifs

1. Nouveau logo et identité visuelle, charte orange
2. Nouvelle interface (UX/UI) : lisible sur mobile, orientée prise de contact
3. Intégration de l'IA pour le service : assistant en ligne et offre de conseil IA
4. SEO local et technique : pages par service et par secteur, données structurées, vitesse

## Contenu du dépôt

| Chemin | Rôle |
|---|---|
| `index.html` | Maquette fonctionnelle de la page d'accueil (HTML/CSS/JS, sans build) |
| `assets/css/style.css` | Styles, variables de la charte orange |
| `assets/js/main.js` | Menu mobile et assistant IA (mode FAQ locale tant que le proxy n'existe pas) |
| `assets/img/logo.svg`, `favicon.svg` | Proposition de logo, à valider |
| `docs/audit-site-actuel.md` | Constat sur le site actuel |
| `docs/charte-graphique.md` | Couleurs, typographie, logo, composants |
| `docs/seo.md` | Plan SEO : structure des pages, balises, données structurées |
| `docs/integration-ia.md` | Architecture de l'assistant IA et règles RGPD |
| `docs/roadmap.md` | Étapes, décisions à prendre, contenus à fournir |

## Voir la maquette

```bash
python3 -m http.server 8000
# puis http://localhost:8000
```

## Points à valider avant mise en ligne

- Le logo est une première proposition, pas un logo définitif
- Équipe à afficher : le site actuel cite Fabrice Moll comme responsable technique, à confirmer
- Aucun témoignage n'est affiché : le site actuel n'a que du texte factice. À remplacer par de vrais avis clients
- Horaires d'ouverture, adresse courriel, mentions légales : à fournir

## Déploiement

Chaque push sur `main` publie le site sur GitHub Pages via `.github/workflows/deploy.yml`. Seuls `index.html`, `assets/`, `robots.txt` et `sitemap.xml` sont publiés, pas `docs/`.

Pour utiliser le domaine `itechsolutions.fr` : Settings > Pages > Custom domain, puis modifier les enregistrements DNS chez OVH comme indiqué par GitHub. À ne faire qu'au moment de la bascule, le site actuel reste en ligne d'ici là.
