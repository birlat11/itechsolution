# itechsolution

Refonte complète de [itechsolutions.fr](https://itechsolutions.fr/) — ITECH SOLUTIONS, 5 rue Joliot Curie, 11150 Bram.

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
| `maintenance-informatique/`, `cybersecurite/`, `alarme-videosurveillance/` | Pages de services, générées par `tools/build-pages.py` |
| `tools/go-live.py` | Retire `noindex` le jour de la bascule du domaine |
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

Chaque push sur `main` publie le site sur GitHub Pages via `.github/workflows/deploy.yml`. Sont publiés : `index.html`, les dossiers de pages, `assets/`, `robots.txt` et `sitemap.xml`, pas `docs/`.

Tant que le domaine n'est pas basculé, toutes les pages portent `noindex, nofollow` pour que Google n'indexe pas l'adresse de test. Le jour de la bascule : `python3 tools/go-live.py`, puis push. Si vous ajoutez une page, ajoutez son dossier dans `deploy.yml` et dans `sitemap.xml`.

Pour utiliser le domaine `itechsolutions.fr` : Settings > Pages > Custom domain, puis modifier les enregistrements DNS chez OVH comme indiqué par GitHub. À ne faire qu'au moment de la bascule, le site actuel reste en ligne d'ici là.
