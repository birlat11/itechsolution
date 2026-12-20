// Menu mobile
const toggle = document.querySelector('.menu-toggle');
const menu = document.querySelector('.nav ul');
if (toggle && menu) {
  toggle.addEventListener('click', () => {
    const open = menu.classList.toggle('open');
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Fermer le menu' : 'Ouvrir le menu');
  });
  menu.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
    menu.classList.remove('open');
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Ouvrir le menu');
  }));
}

// Assistant IA
// AI_ENDPOINT : URL du proxy serveur qui appelle l'API du modèle (jamais de clé dans le navigateur).
// Vide = mode réponses guidées (FAQ locale), utile tant que le proxy n'existe pas.
// Voir docs/integration-ia.md
const AI_ENDPOINT = '';

const fab = document.getElementById('ai-fab');
const panel = document.getElementById('ai-panel');
const log = document.getElementById('ai-log');
const form = document.getElementById('ai-form');
const input = document.getElementById('ai-input');

const FAQ = [
  { k: ['alarme', 'vidéo', 'video', 'caméra', 'camera', 'surveillance', 'intrusion', 'incendie'],
    a: "Nous installons des alarmes intrusion et incendie, de la vidéosurveillance et de la télésurveillance. Décrivez votre site (locaux, nombre d'accès) et nous vous proposons un devis." },
  { k: ['maintenance', 'contrat', 'infogérance', 'infogerance', 'parc', 'dépannage', 'depannage', 'panne'],
    a: "Nous prenons en charge votre parc informatique dans le cadre d'un contrat de maintenance (matériel, réseau, système, logiciels). Pour une panne en cours, appelez le 04 68 79 20 61." },
  { k: ['cyber', 'sécurité', 'securite', 'sauvegarde', 'antivirus', 'ransomware'],
    a: "Sauvegardes, protection des postes et du réseau, sensibilisation des équipes : nous pouvons commencer par un point rapide sur votre situation. Voulez-vous être rappelé ?" },
  { k: ['prix', 'tarif', 'devis', 'coût', 'cout'],
    a: "Les tarifs dépendent de la taille du parc et des besoins. Laissez-nous vos coordonnées via le formulaire de contact et nous vous envoyons un devis." },
  { k: ['horaire', 'ouvert', 'adresse', 'où', 'ou etes', 'contact', 'téléphone', 'telephone'],
    a: "ITECH SOLUTIONS, 5 rue Joliot Curie, 11150 Bram. Téléphone : 04 68 79 20 61." }
];

function add(text, who) {
  const d = document.createElement('div');
  d.className = 'msg ' + who;
  d.textContent = text;
  log.appendChild(d);
  log.scrollTop = log.scrollHeight;
  return d;
}

function localAnswer(q) {
  const s = q.toLowerCase();
  const hit = FAQ.find(f => f.k.some(w => s.includes(w)));
  return hit ? hit.a : "Je ne suis pas sûr de bien répondre. Appelez-nous au 04 68 79 20 61 ou utilisez le formulaire de contact, nous revenons vers vous rapidement.";
}

async function ask(q) {
  if (!AI_ENDPOINT) return localAnswer(q);
  const r = await fetch(AI_ENDPOINT, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message: q })
  });
  if (!r.ok) throw new Error('HTTP ' + r.status);
  const data = await r.json();
  return data.reply;
}

if (fab && panel) {
  fab.addEventListener('click', () => {
    const open = panel.classList.toggle('open');
    fab.setAttribute('aria-expanded', String(open));
    if (open && !log.children.length) {
      add("Bonjour, je suis l'assistant d'ITECH SOLUTIONS. Maintenance, cybersécurité, alarme ou vidéosurveillance : posez votre question.", 'bot');
    }
    if (open) input.focus();
  });
  form.addEventListener('submit', async e => {
    e.preventDefault();
    const q = input.value.trim();
    if (!q) return;
    add(q, 'user');
    input.value = '';
    const wait = add('…', 'bot');
    try {
      wait.textContent = await ask(q);
    } catch (err) {
      wait.textContent = "Le service est indisponible. Appelez-nous au 04 68 79 20 61.";
    }
  });
}
