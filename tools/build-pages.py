"""Génère les pages de services à partir de l'en-tête et du pied de page de index.html.
Usage : python3 tools/build-pages.py
Pour modifier le menu, l'en-tête ou le pied de page : changer index.html, puis relancer ce script.
"""
import re, os

home = open("index.html", encoding="utf-8").read()
header = re.search(r'<header class="site-header">.*?</header>', home, re.S).group(0)
footer = re.search(r'<footer>.*?</footer>', home, re.S).group(0)
widget = re.search(r'<button class="ai-fab".*?</div>\n\n  <script', home, re.S).group(0).replace("\n\n  <script", "")

def up(html):
    """Chemins relatifs pour une page située dans un sous-dossier."""
    html = html.replace('src="assets/', 'src="../assets/').replace('href="/"', 'href="../"')
    html = re.sub(r'href="#(?!")', 'href="../#', html)
    return html

PAGES = [
  dict(slug="maintenance-informatique", nav="Maintenance",
       title="Maintenance informatique à Bram et Castelnaudary | ITECH SOLUTIONS",
       desc="Contrat annuel de maintenance informatique dans l'Aude : matériel, réseau, système et logiciels, avec supervision à distance de votre parc.",
       h1="Maintenance informatique",
       lead="Un contrat annuel pour que votre parc informatique soit suivi, mis à jour et dépanné par la même équipe, basée à Bram.",
       blocks=[
        ("Ce que couvre le contrat", [
          ("Matériel", "Postes, serveurs, imprimantes, équipements réseau : suivi, dépannage et remplacement."),
          ("Réseau", "Wi-Fi, câblage, pare-feu : le réseau reste stable et documenté."),
          ("Système et logiciels", "Mises à jour, sécurité des postes, installation et configuration des logiciels."),
          ("Supervision à distance", "Votre parc est surveillé à distance : nous voyons les alertes avant qu'elles bloquent vos équipes."),
          ("Sauvegardes", "Vérification que vos sauvegardes tournent et que vos données se restaurent."),
          ("Un interlocuteur", "Une équipe locale qui connaît votre installation et répond vite.")]),
       ],
       steps=["Vous nous appelez ou vous remplissez le formulaire.", "Nous faisons le point sur votre parc : postes, serveurs, réseau, logiciels.", "Nous vous envoyons une proposition de contrat adaptée à votre taille.", "Nous suivons votre parc et intervenons en cas de panne."],
       who="TPE et PME, artisans, établissements médico-sociaux, collectivités locales."),
  dict(slug="cybersecurite", nav="Cybersécurité",
       title="Cybersécurité pour entreprises, EHPAD et collectivités dans l'Aude | ITECH SOLUTIONS",
       desc="Diagnostic de maturité, protection des postes et du réseau, sauvegardes, sensibilisation des équipes et exercice de crise cyber pour les entreprises, établissements de santé et collectivités de l'Aude.",
       h1="Cybersécurité",
       lead="Protéger vos postes, votre réseau et vos données, et préparer vos équipes à réagir le jour où une attaque arrive.",
       blocks=[
        ("Nos interventions", [
          ("Diagnostic de maturité", "État des lieux de votre sécurité : ce qui est en place, ce qui manque, par ordre de priorité."),
          ("Protection des postes et du réseau", "Antivirus, pare-feu, filtrage de la messagerie, mises à jour suivies."),
          ("Sauvegardes", "Sauvegardes externalisées et tests de restauration, pour ne pas découvrir le problème le jour de la panne."),
          ("Sensibilisation", "Les équipes sont le premier rempart : sessions courtes, adaptées au métier (soin, accueil, administration)."),
          ("Exercice de crise", "Simulation d'incident cyber avec votre direction et vos équipes, pour savoir qui fait quoi."),
          ("Accompagnement conformité", "Aide pour répondre aux exigences de vos financeurs et autorités de contrôle.")]),
       ],
       steps=["Un premier échange pour comprendre votre activité et vos contraintes.", "Un diagnostic de votre situation actuelle.", "Un plan d'actions classé par priorité et par budget.", "La mise en place, puis un suivi dans le temps."],
       who="Entreprises, EHPAD et établissements médico-sociaux, collectivités locales."),
  dict(slug="alarme-videosurveillance", nav="Alarme et vidéo",
       title="Alarme, vidéosurveillance et télésurveillance dans l'Aude | ITECH SOLUTIONS",
       desc="Installation d'alarmes intrusion et incendie, de vidéosurveillance et de télésurveillance pour professionnels dans l'Aude. Matériel Tecnoalarm et Ajax.",
       h1="Alarme, vidéosurveillance et télésurveillance",
       lead="Nous étudions vos locaux, installons le matériel et assurons le suivi : intrusion, incendie, caméras.",
       blocks=[
        ("Ce que nous installons", [
          ("Alarme intrusion", "Détection d'ouverture et de mouvement, avec le matériel Tecnoalarm ou Ajax."),
          ("Alarme incendie", "Détection de fumée et alerte, adaptées à vos locaux."),
          ("Vidéosurveillance", "Caméras et enregistreurs, consultables à distance. Nous travaillons notamment avec Axis et Hikvision."),
          ("Télésurveillance", "Un organisme assure la veille et déclenche l'intervention en cas d'alerte.")]),
       ],
       steps=["Visite de vos locaux et écoute de vos besoins.", "Proposition chiffrée avec le matériel adapté.", "Installation et réglages.", "Mise en service, formation des utilisateurs et suivi."],
       who="Entreprises, commerces, établissements recevant du public, collectivités."),
]

def card(t, p):
    return f'<article class="card"><h3>{t}</h3><p>{p}</p></article>'

for pg in PAGES:
    d = pg["slug"]; os.makedirs(d, exist_ok=True)
    blocks = "".join(
        f'<section><div class="container"><h2>{t}</h2><div class="grid grid-3">' + "".join(card(*c) for c in cs) + '</div></div></section>\n'
        for t, cs in pg["blocks"])
    steps = "".join(f"<li>{s}</li>" for s in pg["steps"])
    url = f"https://itechsolutions.fr/{d}/"
    ld = ('{"@context":"https://schema.org","@type":"Service","name":"%s","provider":{"@type":"LocalBusiness","name":"ITECH SOLUTIONS","telephone":"+33468792061",'
          '"address":{"@type":"PostalAddress","streetAddress":"5 rue Joliot Curie","postalCode":"11150","addressLocality":"Bram","addressCountry":"FR"}},"areaServed":"Aude","url":"%s"}') % (pg["h1"], url)
    html = f'''<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{pg["title"]}</title>
  <meta name="description" content="{pg["desc"]}">
  <meta name="robots" content="noindex, nofollow">
  <link rel="canonical" href="{url}">
  <link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml">
  <meta name="theme-color" content="#D4450C">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="fr_FR">
  <meta property="og:title" content="{pg["h1"]} | ITECH SOLUTIONS">
  <meta property="og:description" content="{pg["desc"]}">
  <meta property="og:url" content="{url}">
  <link rel="stylesheet" href="../assets/css/style.css">
  <script type="application/ld+json">{ld}</script>
</head>
<body>
  <a class="skip" href="#contenu">Aller au contenu</a>
  {up(header)}
  <main id="contenu">
    <section class="hero page-hero">
      <div class="container">
        <nav class="crumbs" aria-label="Fil d'Ariane"><a href="../">Accueil</a> &rsaquo; {pg["nav"]}</nav>
        <h1>{pg["h1"]}</h1>
        <p class="lead">{pg["lead"]}</p>
        <div class="hero-cta">
          <a class="btn btn-primary" href="../#contact">Demander un devis</a>
          <a class="btn btn-ghost" href="tel:+33468792061">04 68 79 20 61</a>
        </div>
      </div>
    </section>
    {blocks}
    <section class="alt">
      <div class="container grid grid-2">
        <div><h2>Comment ça se passe</h2><ol class="steps">{steps}</ol></div>
        <div class="card"><h3>Pour qui</h3><p>{pg["who"]}</p><p style="margin-top:16px"><a class="btn btn-primary" href="../#contact">Nous contacter</a></p></div>
      </div>
    </section>
  </main>
  {up(footer)}
  {up(widget)}
  <script src="../assets/js/main.js"></script>
</body>
</html>
'''
    open(f"{d}/index.html", "w", encoding="utf-8").write(html)
    print("ok", d)
