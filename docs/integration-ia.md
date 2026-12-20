# Intégration de l'IA

## Deux volets

1. **Assistant en ligne** sur le site : répond aux questions sur les services, qualifie la demande, propose un rappel
2. **Offre « conseil en IA »** : page dédiée présentant l'accompagnement (cadrage des usages, choix des outils, protection des données, formation)

## Assistant en ligne

Fait aujourd'hui : interface dans `index.html` et `assets/js/main.js`, avec réponses guidées par mots-clés (FAQ locale) quand `AI_ENDPOINT` est vide.

À faire pour passer à un vrai modèle :

```
Navigateur ──► proxy serveur (fonction serverless) ──► API du modèle
                  │ clé API côté serveur uniquement
                  │ limitation de débit par IP
                  │ prompt système + base de connaissances (services, coordonnées)
                  └ journalisation minimale, sans données personnelles
```

- La clé API ne doit jamais être dans le code du navigateur
- Le prompt système limite le périmètre : services d'ITECH SOLUTIONS, aucun prix inventé, renvoi vers le téléphone pour les urgences
- Base de connaissances : pages de services et FAQ validées, mises à jour à chaque évolution de l'offre
- Passage à un humain : bouton « être rappelé » qui envoie nom, téléphone et besoin par courriel

## RGPD

- Mention visible : l'interlocuteur est un assistant automatique
- Ne pas demander ni conserver de données sensibles ; avertissement déjà affiché sous la zone de saisie
- Politique de confidentialité à rédiger : finalité, durée de conservation, sous-traitant (fournisseur du modèle), lieu de traitement
- Vérifier les conditions du fournisseur retenu sur la conservation des échanges et leur usage pour l'entraînement
- Registre de traitements à mettre à jour

## Cohérence avec l'offre

ITECH SOLUTIONS conseille ses clients sur l'IA : l'assistant du site doit montrer les bonnes pratiques (périmètre limité, transparence, données protégées).

## Décisions à prendre

- Fournisseur du modèle et hébergement du proxy
- Budget mensuel maximal d'appels
- Qui relit les conversations et à quelle fréquence
