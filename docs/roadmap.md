# Roadmap

## Étape 1 — Cadrage (fait en partie)

- [x] Audit du site actuel
- [x] Proposition de charte orange et de logo
- [x] Maquette de la page d'accueil
- [ ] Validation du logo et des couleurs
- [ ] Choix de la plateforme (voir décisions)

## Étape 2 — Contenu

- [ ] Rédiger les pages listées dans `docs/seo.md`
- [ ] Photos réelles : équipe, interventions, locaux (avec accord des personnes)
- [ ] Témoignages réels et accord des clients cités
- [ ] Équipe à afficher, horaires, adresse courriel, mentions légales

## Étape 3 — Développement

- [ ] Déclinaison des pages de services à partir de la maquette
- [ ] Formulaire de contact branché et testé
- [ ] Assistant IA relié à un proxy (voir `docs/integration-ia.md`)
- [ ] Accessibilité : contrastes, navigation clavier, lecteurs d'écran

## Étape 4 — Mise en ligne

- [ ] Redirections 301 depuis l'ancien site
- [ ] Sitemap envoyé à Search Console
- [ ] Fiche Google Business Profile alignée
- [ ] Mesure PageSpeed avant/après

## Décisions à prendre

| Sujet | Options |
|---|---|
| Plateforme | Site statique (rapide, simple à sécuriser, contenu modifié via Git) ou WordPress à jour (édition plus facile pour l'équipe) |
| Hébergement | Garder OVH ou changer ; le site a eu un blocage OVH pour activité anormale en décembre 2026, à comprendre avant la migration |
| Formulaire | Service tiers, ou courriel via le serveur |
| Mesure d'audience | Outil sans cookies pour éviter le bandeau, ou Analytics avec consentement |
