#!/usr/bin/env python3
"""Génère les pages du site OxyCare (version 9).

Usage : python3 _outils/build.py   (depuis le dossier du site)

Toutes les informations à fournir par OxyCare apparaissent avec la classe .tbc
(« à confirmer ») ou dans un encadré .todo (« À fournir par OxyCare »).
Rien n'est inventé : prix, avis, noms, horaires, protocoles restent à compléter.
"""
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "/oxycare-v9/"                                   # chemin sur GitHub Pages
SITE = "https://douniaelabbassi-dounia.github.io/oxycare-v9/"
DESCRIPTOR = "Senior Concierge & Family Logistics, Rabat"
PHONE_DISPLAY, PHONE_TEL = "06 77 44 78 44", "+212677447844"
WA_DISPLAY = "+212 677-447844"
EMAIL = "contact.oxycare@gmail.com"
FACEBOOK = "https://www.facebook.com/people/OxyCare/61593705745015/"
INSTAGRAM = "https://www.instagram.com/oxycare03/"
TIKTOK = "https://www.tiktok.com/@oxycare3"
TODAY = date.today().isoformat()

TBC = '<span class="tbc">à confirmer</span>'


def todo(title, body):
    return f'<div class="todo" role="note"><strong>À fournir par OxyCare · {title}</strong>{body}</div>'


def u(path=""):
    return BASE + path


# ---------------------------------------------------------------- navigation
SERVICES = [
    ("seniors-rabat/", "Accompagnement des seniors"),
    ("mre-parents/", "Parents seuls au Maroc (MRE)"),
    ("marhaba-bkoum/", "Pack Marhaba Bkoum"),
    ("demarches-administratives/", "Démarches administratives"),
    ("gestion-automobile/", "Gestion automobile"),
]
MAIN = [("tarifs/", "Tarifs"), ("temoignages/", "Témoignages"), ("a-propos/", "À propos"), ("blog/", "Blog"), ("contact/", "Contact")]


def cur(slug, path):
    return ' aria-current="page"' if slug == path else ""


def header(slug):
    in_services = any(slug == p for p, _ in SERVICES)
    sub = "".join(f'<a href="{u(p)}"{cur(slug, p)}>{t}</a>' for p, t in SERVICES)
    main = "".join(f'<a href="{u(p)}"{cur(slug, p)}>{t}</a>' for p, t in MAIN)
    return f"""<a class="skip" href="#contenu">Aller au contenu</a>
<div class="topbar">
  <div class="wrap topbar__in">
    <span>Horaires : {TBC}</span>
    <span class="topbar__links">
      <a href="tel:{PHONE_TEL}" data-track="topbar">{PHONE_DISPLAY}</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
    </span>
  </div>
</div>
<header class="header" id="header">
  <div class="wrap header__in">
    <a href="{u()}" class="brand" aria-label="OxyCare, accueil">
      <img src="{u('assets/img/oxycare-mark.svg')}" alt="" width="42" height="42">
      <span><span class="brand__name">OxyCare</span><span class="brand__desc">{DESCRIPTOR}</span></span>
    </a>
    <nav class="nav" id="nav" aria-label="Navigation principale">
      <div class="nav__group">
        <button class="nav__toggle{' is-current' if in_services else ''}" type="button" aria-expanded="false" aria-controls="menu-services">Services</button>
        <div class="nav__menu" id="menu-services">{sub}</div>
      </div>
      {main}
      <a class="btn btn--wa btn--sm" data-wa data-track="header">Écrire sur WhatsApp</a>
    </nav>
    <button class="burger" id="burger" type="button" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  </div>
</header>"""


def footer():
    srv = "".join(f'<a href="{u(p)}">{t}</a>' for p, t in SERVICES)
    return f"""<footer class="footer">
  <div class="wrap footer__grid">
    <div>
      <span class="footer__brand"><img src="{u('assets/img/oxycare-mark.svg')}" alt="" width="40" height="40">OxyCare</span>
      <p>{DESCRIPTOR}.<br>Votre confiance, notre exigence.</p>
      <p lang="ar" dir="rtl">ديما حدّاك ديما معاك</p>
    </div>
    <div>
      <h2>Services</h2>
      {srv}
    </div>
    <div>
      <h2>OxyCare</h2>
      <a href="{u('tarifs/')}">Tarifs</a>
      <a href="{u('temoignages/')}">Témoignages</a>
      <a href="{u('a-propos/')}">À propos</a>
      <a href="{u('blog/')}">Blog</a>
      <a href="{u('contact/')}">Contact</a>
    </div>
    <div>
      <h2>Contact</h2>
      <a href="tel:{PHONE_TEL}" data-track="footer">{PHONE_DISPLAY}</a>
      <a data-wa data-track="footer">WhatsApp {WA_DISPLAY}</a>
      <a href="mailto:{EMAIL}" class="break">{EMAIL}</a>
      <span>Zone : Rabat (basés à Agdal)</span>
      <span>Horaires : {TBC}</span>
      <span class="footer__social"><a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a> · <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a> · <a href="{TIKTOK}" target="_blank" rel="noopener">TikTok</a></span>
    </div>
  </div>
  <div class="wrap footer__bottom">
    <span>© <span data-year>{date.today().year}</span> OxyCare, anciennement Oxygène Excellence Assistance</span>
    <nav aria-label="Informations légales">
      <a href="{u('mentions-legales/')}">Mentions légales</a>
      <a href="{u('confidentialite/')}">Confidentialité</a>
    </nav>
  </div>
</footer>
<div class="mbar" aria-label="Contact rapide">
  <a class="btn btn--wa" data-wa data-track="barre-mobile">WhatsApp</a>
  <a class="btn btn--primary" href="tel:{PHONE_TEL}" data-track="barre-mobile">Appeler</a>
</div>"""


def jsonld():
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": SITE + "#organisation",
                "name": "OxyCare",
                "alternateName": "Oxygène Excellence Assistance",
                "description": DESCRIPTOR,
                "slogan": "Votre confiance, notre exigence.",
                "url": SITE,
                "logo": SITE + "assets/img/favicon.png",
                "telephone": PHONE_TEL,
                "email": EMAIL,
                "areaServed": {"@type": "City", "name": "Rabat"},
                "sameAs": [FACEBOOK, INSTAGRAM, TIKTOK],
            },
            {"@type": "WebSite", "@id": SITE + "#site", "name": "OxyCare", "url": SITE, "inLanguage": "fr", "publisher": {"@id": SITE + "#organisation"}},
        ],
    }
    return f'<script type="application/ld+json">{json.dumps(graph, ensure_ascii=False)}</script>'


def page(slug, title, desc, body, wa, image="og-cover.jpg", noindex=False, ld=False):
    url = SITE + slug
    robots = '<meta name="robots" content="noindex, follow">\n' if noindex else ""
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{url}">
<meta name="theme-color" content="#3C1E5D">
<link rel="icon" href="{u('assets/img/oxycare-mark.svg')}" type="image/svg+xml">
<link rel="icon" href="{u('assets/img/favicon.png')}" type="image/png">
<link rel="apple-touch-icon" href="{u('assets/img/favicon.png')}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_MA">
<meta property="og:site_name" content="OxyCare">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/img/{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{u('assets/fonts/PlusJakartaSans-latin.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{u('css/style.css')}">
{jsonld() if ld else ''}
</head>
<body data-wa="{wa}">
{header(slug)}
<main id="contenu">
{body}
</main>
{footer()}
<script src="{u('js/app.js')}"></script>
</body>
</html>
"""


# ---------------------------------------------------------------- blocs communs
def crumbs(label):
    return f'<nav class="crumbs" aria-label="Fil d’Ariane"><a href="{u()}">Accueil</a> / <span aria-current="page">{label}</span></nav>'


def page_hero(label, kicker, h1, lead, img, alt, actions):
    return f"""<section class="hero hero--page">
  <div class="wrap">
    {crumbs(label)}
    <div class="hero__grid">
      <div>
        <p class="kicker">{kicker}</p>
        <h1>{h1}</h1>
        <p class="lead">{lead}</p>
        <div class="hero__actions">{actions}</div>
      </div>
      <div class="hero__media"><img src="{u('assets/img/' + img)}" alt="{alt}" width="1000" height="750" fetchpriority="high"></div>
    </div>
  </div>
</section>"""


def wa_btn(msg, label="Écrire sur WhatsApp", cls="btn btn--wa"):
    return f'<a class="{cls}" data-wa="{msg}">{label}</a>'


def cta(title, text, msg):
    return f"""<section class="section section--tight">
  <div class="wrap cta">
    <div><p class="kicker" style="color:var(--ice)">Prochaine étape</p><h2>{title}</h2><p>{text}</p></div>
    <div class="cta__actions">{wa_btn(msg, cls="btn btn--light")}<a class="btn btn--outline" href="tel:{PHONE_TEL}" style="background:transparent;color:#fff;border-color:rgba(255,255,255,.6)">Appeler le {PHONE_DISPLAY}</a></div>
  </div>
</section>"""


ZONES = f"""<div class="zones">
  <div class="zones__col">
    <h3>Zones principales {TBC}</h3>
    <ul><li>Rabat Centre &amp; Quartier Hassan</li><li>Agdal</li><li>Souissi</li><li>Hay Riad</li></ul>
  </div>
  <div class="zones__col zones__col--req">
    <h3>Sur demande {TBC}</h3>
    <ul><li>Harhoura</li><li>Témara</li><li>Salé</li></ul>
  </div>
</div>"""

PRICE_TODO = todo("prix", "<p>Indiquer ici le prix ou la fourchette de prix de ce service, et ce qui est inclus. "
                  "Le plan du site demande un prix visible sur chaque page de service.</p>")


def form_block(heading_tag="h2", heading="Envoyer une demande"):
    opts = ["Accompagnement des seniors", "Parents seuls au Maroc (MRE)", "Pack Marhaba Bkoum", "Démarches administratives", "Gestion automobile", "Autre demande"]
    options = "".join(f"<option>{o}</option>" for o in opts)
    zones = ["Rabat Centre / Hassan", "Agdal", "Souissi", "Hay Riad", "Harhoura", "Témara", "Salé", "Autre secteur"]
    zopts = "".join(f"<option>{z}</option>" for z in zones)
    return f"""<form class="form" id="contactForm" action="https://formsubmit.co/{EMAIL}" method="POST" novalidate aria-labelledby="form-title">
  <{heading_tag} id="form-title" style="font-size:1.25rem;margin:0">{heading}</{heading_tag}>
  <p class="form__note" style="margin-top:-8px">Pour les personnes qui n’utilisent pas WhatsApp. Votre demande nous parvient par e-mail.</p>
  <div class="form__row">
    <label>Nom complet *<input name="nom" autocomplete="name" required></label>
    <label>Téléphone *<input name="telephone" type="tel" autocomplete="tel" inputmode="tel" required placeholder="+212 6 00 00 00 00"></label>
  </div>
  <div class="form__row">
    <label>E-mail <span class="hint">(facultatif)</span><input name="email" type="email" autocomplete="email"></label>
    <label>Secteur <span class="hint">(facultatif)</span><select name="secteur"><option value="">Choisir</option>{zopts}</select></label>
  </div>
  <label>Service concerné *<select name="service" required><option value="">Choisir un service</option>{options}</select></label>
  <label>Votre demande en quelques mots
    <textarea name="message" rows="4" aria-describedby="health-note"></textarea>
  </label>
  <p class="form__health" id="health-note">Merci de ne pas indiquer d’informations de santé (maladie, traitement, dossier médical). Si c’est utile, nous en parlerons lors d’un échange privé.</p>
  <label class="form__consent"><input type="checkbox" name="consentement" required> <span>J’accepte qu’OxyCare utilise ces informations pour me recontacter au sujet de ma demande. <a href="{u('confidentialite/')}">Politique de confidentialité</a></span></label>
  <input class="form__hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
  <button class="btn btn--primary btn--full" type="submit">Envoyer ma demande</button>
  <p class="form__msg form__msg--err" id="formError" tabindex="-1" role="alert">Merci d’indiquer votre nom, un numéro valide, le service concerné et de cocher la case d’accord.</p>
  <p class="form__msg form__msg--ok" id="formOk" tabindex="-1" role="status">Merci, votre demande a bien été envoyée. Nous vous recontactons dans les meilleurs délais.</p>
  <p class="form__msg form__msg--err" id="formFail" tabindex="-1" role="alert">L’envoi n’a pas fonctionné. Appelez-nous au <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> ou écrivez-nous sur <a data-wa>WhatsApp</a>.</p>
</form>"""


def contact_section(title="Parlons de votre situation", intro="Le plus simple : un message WhatsApp. Vous pouvez aussi nous appeler ou utiliser le formulaire."):
    return f"""<section class="section" id="contact">
  <div class="wrap contact">
    <div>
      <p class="kicker">Contact</p>
      <h2>{title}</h2>
      <p>{intro}</p>
      <p>{wa_btn("")}</p>
      <dl>
        <div><dt>WhatsApp</dt><dd><a data-wa>{WA_DISPLAY}</a></dd></div>
        <div><dt>Téléphone</dt><dd><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></dd></div>
        <div><dt>E-mail</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
        <div><dt>Réseaux</dt><dd><a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a> · <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a> · <a href="{TIKTOK}" target="_blank" rel="noopener">TikTok</a></dd></div>
        <div><dt>Zone</dt><dd>Rabat, basés à Agdal. Déplacement à domicile.</dd></div>
        <div><dt>Horaires</dt><dd>{TBC}</dd></div>
        <div><dt>Premier retour</dt><dd>Sous 2 heures pendant les horaires d’ouverture {TBC}</dd></div>
      </dl>
    </div>
    {form_block()}
  </div>
</section>"""


def faq(items, title="Questions fréquentes", sub="Avant de nous confier une mission", alt=True):
    det = "".join(f"<details><summary>{q}</summary><div>{a}</div></details>" for q, a in items)
    return f"""<section class="section{' section--alt' if alt else ''}" id="faq">
  <div class="wrap faq">
    <div class="section__head">
      <p class="kicker">{title}</p>
      <h2>{sub}</h2>
      <p>Vous ne trouvez pas votre réponse ? <a class="link" data-wa="Bonjour OxyCare, j’ai une question.">Posez-la sur WhatsApp</a></p>
    </div>
    <div class="faq__list">{det}</div>
  </div>
</section>"""


def process(steps):
    lis = "".join(f'<li><span class="step">0{i}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(steps, 1))
    return f'<ol class="process">{lis}</ol>'


STEPS = [
    ("Vous nous écrivez", "Sur WhatsApp, par téléphone ou via le formulaire, en quelques mots."),
    ("Nous vous répondons", f"Premier retour et proposition sous 2 heures {TBC}, avec le déroulé et le prix."),
    ("Nous intervenons", "Un intervenant OxyCare prend la mission en charge, du début à la fin."),
    ("Vous recevez un compte-rendu", "Sur WhatsApp : ce qui a été fait, avec photos si utile, et la suite."),
]

# ---------------------------------------------------------------- pages
pages = {}

# ---- Accueil
home_services = [
    ("seniors-rabat/", "seniors.webp", "Une accompagnatrice OxyCare marche avec une dame âgée", "01", "Accompagnement des seniors",
     ["Rendez-vous médicaux, analyses et pharmacie", "Courses et marché, à leur rythme", "Compte-rendu à la famille après chaque sortie"],
     "Bonjour OxyCare, je souhaite des informations sur l’accompagnement d’un parent à Rabat."),
    ("demarches-administratives/", "demarches.webp", "Une conseillère OxyCare traite un dossier administratif", "02", "Démarches administratives",
     ["Dossiers CNSS et AMO : constitution, dépôt et suivi", "Moukataâ : légalisations, certificats, attestations", "Suivi de chaque dossier jusqu’au bout"],
     "Bonjour OxyCare, j’ai besoin d’aide pour une démarche administrative (CNSS, AMO, Moukataâ)."),
    ("gestion-automobile/", "auto.webp", "Un membre de l’équipe OxyCare contrôle un véhicule", "03", "Gestion automobile",
     ["Visite technique", "Vidange et entretien", "Renouvellement de l’assurance"],
     "Bonjour OxyCare, je souhaite confier l’entretien de mon véhicule."),
    ("marhaba-bkoum/", "marhaba.webp", "L’équipe OxyCare accueille une famille MRE", "04", "Pack Marhaba Bkoum (MRE)",
     ["Démarches préparées avant votre arrivée", "Voiture, papiers et quotidien de vos parents", "Compte-rendu le jour même"],
     "Bonjour OxyCare, le pack Marhaba Bkoum m’intéresse."),
]
svc_html = ""
for p, img, alt, num, t, items, msg in home_services:
    lis = "".join(f"<li>{i}</li>" for i in items)
    svc_html += f"""<article class="service">
  <img src="{u('assets/img/' + img)}" alt="{alt}" width="1000" height="750" loading="lazy">
  <div class="service__body">
    <p class="service__num">{num}</p>
    <h3>{t}</h3>
    <ul>{lis}</ul>
    <div class="service__links"><a class="link" href="{u(p)}">En savoir plus<span class="sr-only"> : {t}</span></a><a class="link" data-wa="{msg}">WhatsApp<span class="sr-only"> : {t}</span></a></div>
  </div>
</article>"""

home_faq = [
    ("Dans quelles zones intervenez-vous ?", f"<p>À Rabat : Rabat Centre et Quartier Hassan, Agdal, Souissi et Hay Riad. Harhoura, Témara et Salé sur demande. {TBC}</p>"),
    ("Comment demander une intervention ?", "<p>Écrivez-nous sur WhatsApp, appelez-nous ou utilisez le formulaire. Nous échangeons avec vous pour comprendre le besoin, puis nous vous envoyons une proposition.</p>"),
    ("Que faites-vous, et que ne faites-vous pas ?", "<p>Nous accompagnons, nous organisons et nous faisons les démarches. Nous ne réalisons aucun soin médical ou infirmier et nous ne prenons pas de décision à la place de la personne accompagnée ou de sa famille.</p>"),
    ("Comment suivre une intervention à distance ?", "<p>Après chaque intervention, vous recevez un compte-rendu WhatsApp : ce qui a été fait, avec photos si c’est utile et que la personne accompagnée est d’accord, et la prochaine étape.</p>"),
    ("Que se passe-t-il en cas d’imprévu ?", f"<p>Un protocole d’incident décrit qui prévenir et comment. <a class=\"link\" href=\"{u('a-propos/#protocoles')}\">Voir nos protocoles</a> {TBC}</p>"),
    ("Combien cela coûte-t-il ?", f"<p>Les prix sont indiqués sur la page <a class=\"link\" href=\"{u('tarifs/')}\">Tarifs</a>. {TBC}</p>"),
    ("Comment payer ?", f"<p>Moyens de paiement acceptés : {TBC}</p>"),
    ("Quels sont vos horaires et vos langues ?", f"<p>Horaires : {TBC}. Langues parlées : {TBC}</p>"),
]

home_body = f"""<section class="hero">
  <div class="wrap hero__grid">
    <div>
      <p class="kicker">{DESCRIPTOR}</p>
      <h1>Vos parents accompagnés, vos démarches gérées, des nouvelles en temps réel.</h1>
      <p class="lead">OxyCare accompagne les seniors à Rabat, prend en charge les formalités CNSS, AMO et Moukataâ et s’occupe de votre voiture. Un interlocuteur unique et un compte-rendu WhatsApp après chaque intervention.</p>
      <div class="hero__actions">
        {wa_btn("Bonjour OxyCare, je souhaite des informations.", "Écrire sur WhatsApp")}
        <a href="{u('tarifs/')}" class="btn btn--outline">Voir les tarifs</a>
      </div>
      <ul class="checks">
        <li>Compte-rendu après chaque intervention</li>
        <li>Accompagnement non médical</li>
        <li>Équipe basée à Agdal, Rabat</li>
      </ul>
    </div>
    <div class="hero__media">
      <img src="{u('assets/img/hero.webp')}" alt="Une conseillère OxyCare présente un dossier à une dame âgée, dans son salon" width="1400" height="933" fetchpriority="high">
      <div class="hero__badge"><strong>Votre confiance,<br>notre exigence.</strong><span lang="ar" dir="rtl">ديما حدّاك ديما معاك</span></div>
    </div>
  </div>
</section>

<section class="band" aria-label="Nos services en bref">
  <div class="wrap band__grid">
    <a href="{u('seniors-rabat/')}"><strong>Seniors</strong><span>Rendez-vous, courses, sorties</span></a>
    <a href="{u('demarches-administratives/')}"><strong>Formalités</strong><span>CNSS · AMO · Moukataâ</span></a>
    <a href="{u('gestion-automobile/')}"><strong>Automobile</strong><span>Visite technique, entretien, assurance</span></a>
    <a href="{u('marhaba-bkoum/')}"><strong>MRE</strong><span>Pack Marhaba Bkoum</span></a>
  </div>
</section>

<section class="section" id="services">
  <div class="wrap">
    <div class="section__head">
      <p class="kicker">Nos services</p>
      <h2>Quatre pôles, un seul interlocuteur</h2>
      <p>Chaque mission est cadrée avant de commencer : ce qui sera fait, quand, et à quel prix.</p>
    </div>
    <div class="services">{svc_html}</div>
  </div>
</section>

<section class="section section--alt" id="methode">
  <div class="wrap">
    <div class="section__head section__head--center">
      <p class="kicker">Notre méthode</p>
      <h2>Un processus clair, en quatre étapes</h2>
    </div>
    {process(STEPS)}
  </div>
</section>

<section class="section" id="pour-qui">
  <div class="wrap split">
    <div class="split__media"><img src="{u('assets/img/famille.webp')}" alt="Une dame âgée, son fils et une conseillère OxyCare autour d’un thé" width="1000" height="750" loading="lazy"></div>
    <div>
      <p class="kicker">Pour qui</p>
      <h2>Des solutions adaptées à chaque situation</h2>
      <div class="audience">
        <div><h3><a href="{u('mre-parents/')}" class="link">Familles vivant à l’étranger</a></h3><p>Un relais de confiance sur place pour vos parents, avec un suivi transparent à distance.</p></div>
        <div><h3><a href="{u('seniors-rabat/')}" class="link">Seniors et leurs proches</a></h3><p>Une aide qui préserve l’autonomie et respecte les choix de la personne accompagnée.</p></div>
        <div><h3><a href="{u('demarches-administratives/')}" class="link">Professionnels et actifs</a></h3><p>Déléguez les formalités et l’entretien de la voiture, gardez votre temps pour l’essentiel.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="section section--alt" id="preuves">
  <div class="wrap">
    <div class="section__head">
      <p class="kicker">Pourquoi nous faire confiance</p>
      <h2>Des preuves, pas seulement des promesses</h2>
    </div>
    <div class="proof">
      <a href="{u('temoignages/')}"><h3>Avis de familles</h3><p>Uniquement des avis réels, publiés avec l’accord écrit des familles.</p><span class="tbc">en cours de collecte</span></a>
      <a href="{u('a-propos/#equipe')}"><h3>Une équipe nommée</h3><p>Les personnes qui interviennent chez vos proches, avec leur prénom et leur rôle.</p><span class="more">Rencontrer l’équipe</span></a>
      <a href="{u('a-propos/#protocoles')}"><h3>Protocoles écrits</h3><p>Protocole d’incident et politique de réclamation, accessibles à tous.</p><span class="more">Lire nos protocoles</span></a>
    </div>
  </div>
</section>

<section class="section" id="zones">
  <div class="wrap">
    <div class="section__head">
      <p class="kicker">Zones desservies</p>
      <h2>Basés à Agdal, au service de Rabat</h2>
      <p>Vous habitez ailleurs ? <a class="link" data-wa="Bonjour OxyCare, intervenez-vous dans mon secteur ?">Vérifions votre secteur sur WhatsApp</a></p>
    </div>
    {ZONES}
  </div>
</section>

<section class="section section--tight">
  <div class="wrap promo">
    <img src="{u('assets/img/marhaba.webp')}" alt="L’équipe OxyCare accueille une famille MRE avec ses valises" width="1000" height="750" loading="lazy">
    <div class="promo__body">
      <p class="kicker">Offre saisonnière · MRE</p>
      <h2>Marhaba Bkoum : vos vacances, sans la liste de choses à faire</h2>
      <p>Démarches, voiture et quotidien de vos parents préparés avant votre arrivée au Maroc.</p>
      <div class="hero__actions" style="margin-bottom:0"><a class="btn btn--light" href="{u('marhaba-bkoum/')}">Découvrir le pack</a></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head">
      <p class="kicker">Tarifs</p>
      <h2>Des prix affichés, sans surprise</h2>
      <p>Tâche à la carte, forfait mensuel ou pack Marhaba Bkoum : le détail de ce qui est inclus est sur la page Tarifs.</p>
    </div>
    <div class="prices">
      <div class="price"><h3>À la carte</h3><p class="price__amount">{TBC}</p><p>Une tâche précise : un rendez-vous, une démarche, une visite technique.</p></div>
      <div class="price price--main"><h3>Forfait mensuel</h3><p class="price__amount">{TBC}</p><p>Un accompagnement régulier d’un parent, avec un suivi continu.</p></div>
      <div class="price"><h3>Pack Marhaba Bkoum</h3><p class="price__amount">{TBC}</p><p>Pour les MRE, pendant le séjour d’été.</p></div>
    </div>
    <p style="margin-top:22px"><a class="btn btn--outline" href="{u('tarifs/')}">Voir tous les tarifs</a></p>
  </div>
</section>

{faq(home_faq)}
{contact_section()}"""

pages[""] = page("", f"OxyCare | {DESCRIPTOR}",
                 "OxyCare à Rabat : accompagnement des seniors, démarches CNSS, AMO et Moukataâ, gestion automobile et pack Marhaba Bkoum pour les MRE.",
                 home_body, "Bonjour OxyCare, je souhaite des informations.", ld=True)

# ---- Seniors
msg = "Bonjour OxyCare, je souhaite des informations sur l’accompagnement d’un parent à Rabat."
body = page_hero("Accompagnement des seniors", "Seniors · Rabat", "Accompagnement des seniors à Rabat",
                 "Une présence fiable et respectueuse pour vos parents : rendez-vous médicaux, courses, sorties. Nous accompagnons, nous ne remplaçons pas.",
                 "seniors.webp", "Une accompagnatrice OxyCare marche bras dessus bras dessous avec une dame âgée",
                 wa_btn(msg) + f'<a class="btn btn--outline" href="{u("tarifs/")}">Voir les tarifs</a>') + f"""
<section class="section">
  <div class="wrap">
    <div class="section__head"><p class="kicker">Sorties typiques</p><h2>Ce que nous faisons avec vos parents</h2></div>
    <div class="cards cards--4">
      <div class="card"><h3>Rendez-vous médicaux</h3><p>Accompagnement chez le médecin, aux analyses et à la pharmacie, avec un compte-rendu pour la famille.</p></div>
      <div class="card"><h3>Le marché, à leur rythme</h3><p>Courses et marché ensemble, sans se presser, selon leurs habitudes.</p></div>
      <div class="card"><h3>Trajets accompagnés</h3><p>De la porte du domicile jusqu’au rendez-vous, puis le retour.</p></div>
      <div class="card"><h3>Démarches du quotidien</h3><p>Papiers, banque, administration : nous les faisons avec eux, ou pour eux s’ils le souhaitent.</p></div>
    </div>
  </div>
</section>
<section class="section section--alt">
  <div class="wrap">
    <div class="section__head"><p class="kicker">Notre périmètre</p><h2>Un accompagnement non médical</h2></div>
    <div class="dodont">
      <div class="do"><h3>Ce que nous faisons</h3><ul><li>Accompagner et rassurer, au rythme de la personne</li><li>Organiser les rendez-vous, les trajets et les démarches</li><li>Informer la famille après chaque intervention</li><li>Respecter les choix et la dignité de chacun</li></ul></div>
      <div class="dont"><h3>Ce que nous ne faisons pas</h3><ul><li>Aucun soin médical ni infirmier</li><li>Aucune décision à la place de la personne ou de sa famille</li><li>Aucune intervention sans l’accord de la personne accompagnée</li></ul></div>
    </div>
    <p style="margin-top:18px;font-size:.9rem">Périmètre à faire valider par un professionnel du droit {TBC}</p>
  </div>
</section>
<section class="section">
  <div class="wrap cards cards--2">
    <div><p class="kicker">Sécurité</p><h2>Protocole d’accompagnement</h2><p>Ce que fait l’intervenant en cas de malaise, de chute ou d’imprévu, et qui est prévenu.</p>
      {todo("protocole de sécurité", "<p>Résumé du protocole d’incident : personnes à prévenir, délais, numéros d’urgence, consignes. Le texte complet figure sur la page À propos.</p>")}</div>
    <div><p class="kicker">Prix</p><h2>Combien ça coûte</h2>{PRICE_TODO}<p style="margin-top:14px"><a class="link" href="{u('tarifs/')}">Tous les tarifs</a></p></div>
  </div>
</section>
<section class="section section--alt">
  <div class="wrap narrow">
    <p class="kicker">Témoignage</p><h2>Ils nous ont confié un parent</h2>
    {todo("témoignage", "<p>Un avis réel d’une famille accompagnée, avec son accord écrit (prénom, initiale, ville).</p>")}
  </div>
</section>
{cta("Parlons de l’accompagnement de votre parent", "Dites-nous qui accompagner, pour quoi et à quelle fréquence.", msg)}"""
pages["seniors-rabat/"] = page("seniors-rabat/", f"Accompagnement des seniors à Rabat | OxyCare",
                               "Accompagnement non médical des seniors à Rabat : rendez-vous médicaux, courses, marché, trajets. Compte-rendu WhatsApp à la famille après chaque sortie.",
                               body, msg, image="og-cover.jpg")

# ---- MRE parents
msg = "Bonjour OxyCare, mes parents vivent à Rabat et je suis à l’étranger. Je souhaite des informations."
body = page_hero("Parents seuls au Maroc", "Familles à l’étranger", "Vos parents à Rabat, vous à l’étranger : nous faisons le lien",
                 "OxyCare est votre relais sur place : rendez-vous, papiers, courses. Et des nouvelles sur WhatsApp après chaque intervention.",
                 "famille.webp", "Une dame âgée, son fils et une conseillère OxyCare autour d’un thé",
                 wa_btn(msg)) + f"""
<section class="section">
  <div class="wrap">
    <div class="section__head"><p class="kicker">Vos inquiétudes</p><h2>Ce qui vous inquiète, nous le prenons en charge</h2></div>
    <div class="cards">
      <div class="card card--accent"><h3>« Qui l’accompagne chez le médecin ? »</h3><p>Nous l’accompagnons à ses rendez-vous et vous envoyons un compte-rendu juste après.</p></div>
      <div class="card card--accent"><h3>« Et ses papiers ? »</h3><p>Moukataâ, CNSS, AMO : nous gérons les démarches et vous tenons informé de l’avancement.</p></div>
      <div class="card card--accent"><h3>« A-t-il ce qu’il lui faut ? »</h3><p>Courses, marché, pharmacie : son quotidien est assuré, à son rythme.</p></div>
    </div>
  </div>
</section>
<section class="section section--alt">
  <div class="wrap split">
    <div>
      <p class="kicker">Comptes-rendus</p><h2>Comment fonctionnent les nouvelles en temps réel</h2>
      <p>À la fin de chaque intervention, vous recevez un message WhatsApp : ce qui a été fait, ce qu’il faut retenir et la prochaine étape. Avec des photos lorsque c’est utile et que votre parent est d’accord.</p>
      <p>Un seul numéro, une seule conversation : vous savez toujours à qui parler.</p>
    </div>
    <div class="chat" aria-label="Exemple de compte-rendu WhatsApp">
      <p class="chat__head">Exemple de compte-rendu</p>
      <p>Bonjour, votre maman a bien été accompagnée à son rendez-vous de 10 h.</p>
      <p>Le médecin a renouvelé l’ordonnance. Les médicaments ont été récupérés à la pharmacie.</p>
      <p>Elle est rentrée à la maison. Prochain rendez-vous dans un mois, nous vous le rappellerons.</p>
      <p class="me">Merci, ça me rassure.</p>
      <small>Exemple fictif, pour montrer le format. À remplacer par un compte-rendu réel anonymisé {TBC}</small>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section__head"><p class="kicker">Formules</p><h2>Ponctuel ou régulier</h2></div>
    <div class="prices" style="grid-template-columns:1fr 1fr">
      <div class="price"><h3>À la carte</h3><p class="price__amount">{TBC}</p><p>Une intervention précise : un rendez-vous, une démarche, des courses.</p></div>
      <div class="price price--main"><h3>Forfait mensuel</h3><p class="price__amount">{TBC}</p><p>Un accompagnement régulier de votre parent, avec un suivi continu et des comptes-rendus.</p></div>
    </div>
    {todo("détail des formules", "<p>Ce qui est inclus dans chaque formule (nombre d’interventions, durée, déplacements) et le prix.</p>")}
  </div>
</section>
{cta("Parlons de vos parents", "Dites-nous où ils vivent à Rabat et ce dont ils ont besoin.", msg)}"""
pages["mre-parents/"] = page("mre-parents/", "Parents seuls au Maroc : un relais à Rabat pour les MRE | OxyCare",
                             "Vos parents vivent seuls à Rabat ? OxyCare les accompagne et vous envoie un compte-rendu WhatsApp après chaque intervention, où que vous soyez.",
                             body, msg)

# ---- Marhaba Bkoum
msg = "Bonjour OxyCare, le pack Marhaba Bkoum m’intéresse. Voici mes dates de séjour :"
body = page_hero("Pack Marhaba Bkoum", "Offre de l’été · MRE", "Marhaba Bkoum : profitez de vos vacances, on s’occupe du reste",
                 "Chaque été, vous rentrez avec une longue liste de choses à faire et peu de temps. Le pack regroupe vos démarches, votre voiture et le quotidien de vos parents.",
                 "marhaba.webp", "L’équipe OxyCare accueille une famille MRE avec ses valises",
                 wa_btn(msg, "Réserver sur WhatsApp")) + f"""
<section class="section">
  <div class="wrap">
    <div class="section__head"><p class="kicker">Ce qui est inclus</p><h2>Tout ce qui mange vos vacances</h2></div>
    <div class="cards cards--4">
      <div class="card"><h3>Administratif</h3><p>Moukataâ, documents officiels, CNSS, AMO : préparés si possible avant votre arrivée.</p></div>
      <div class="card"><h3>Vos proches</h3><p>Accompagnement de vos parents à leurs rendez-vous, avec compte-rendu.</p></div>
      <div class="card"><h3>Voiture</h3><p>Visite technique, entretien, renouvellement de l’assurance.</p></div>
      <div class="card"><h3>Conciergerie</h3><p>Courses et petites livraisons pour votre foyer pendant le séjour.</p></div>
    </div>
    <p style="margin-top:16px;font-size:.9rem">Contenu exact du pack {TBC}</p>
  </div>
</section>
<section class="section section--alt">
  <div class="wrap">
    <div class="section__head section__head--center"><p class="kicker">Réservation</p><h2>Comment réserver le pack</h2></div>
    {process([("Vos dates", "Écrivez-nous dès que vos dates de séjour sont connues."), ("Votre liste", "Vous nous envoyez vos démarches ; nous vous disons quels documents préparer."), ("La proposition", f"Vous recevez le détail et le prix {TBC}."), ("Sur place", "Nous avançons pendant votre séjour, avec un compte-rendu le jour même.")])}
  </div>
</section>
<section class="section">
  <div class="wrap cards">
    <div><h2>Calendrier</h2>{todo("calendrier", "<p>Période de la saison (dates d’ouverture des réservations, dates d’intervention).</p>")}</div>
    <div><h2>Prix</h2>{todo("prix du pack", "<p>Prix ou fourchette du pack et ce qui est inclus.</p>")}</div>
    <div><h2>Places limitées</h2>{todo("capacité", "<p>Nombre de familles accompagnées par été, pour garantir la qualité du service.</p>")}</div>
  </div>
</section>
{cta("Réservez votre été", "Envoyez-nous vos dates et votre liste de choses à faire.", msg)}"""
pages["marhaba-bkoum/"] = page("marhaba-bkoum/", "Pack Marhaba Bkoum pour les MRE à Rabat | OxyCare",
                               "Pack Marhaba Bkoum : démarches, voiture et accompagnement de vos parents à Rabat préparés avant votre arrivée au Maroc. Pour les Marocains du monde.",
                               body, msg)

# ---- Démarches
msg = "Bonjour OxyCare, j’ai besoin d’aide pour une démarche administrative (CNSS, AMO, Moukataâ)."
body = page_hero("Démarches administratives", "Formalités · Rabat", "Démarches administratives à Rabat, sans files d’attente",
                 "Moukataâ, CNSS, AMO, état civil : nous préparons, déposons et suivons vos dossiers, et vous informons à chaque étape.",
                 "demarches.webp", "Une conseillère OxyCare prépare un dossier avec une cliente",
                 wa_btn(msg)) + f"""
<section class="section">
  <div class="wrap">
    <div class="section__head"><p class="kicker">Formalités prises en charge</p><h2>Ce que nous gérons pour vous</h2><p>Liste à confirmer service par service {TBC}</p></div>
    <div class="cards cards--4">
      <div class="card"><h3>Moukataâ</h3><p>Légalisations, certificats, attestations : dépôt, retrait et suivi.</p></div>
      <div class="card"><h3>CNSS</h3><p>Préparation, dépôt et suivi de vos dossiers.</p></div>
      <div class="card"><h3>AMO</h3><p>Dossiers de prise en charge et de remboursement.</p></div>
      <div class="card"><h3>État civil</h3><p>Demandes d’actes et de documents officiels.</p></div>
    </div>
  </div>
</section>
<section class="section section--alt">
  <div class="wrap cards">
    <div class="card"><h3>Ce que vous nous fournissez</h3><ul><li>Les documents demandés par l’administration : nous vous envoyons la liste exacte</li><li>Une procuration lorsque la démarche l’exige</li><li>Vos coordonnées pour le suivi</li></ul></div>
    <div class="card"><h3>Délais</h3><p>Ils dépendent de chaque administration. Nous vous donnons une estimation avant de commencer, puis nous vous informons à chaque étape.</p></div>
    <div class="card"><h3>Prix</h3>{PRICE_TODO}</div>
  </div>
</section>
<section class="section">
  <div class="wrap narrow">
    {todo("sources officielles", "<p>Pour chaque procédure décrite sur le site : la source officielle (site de l’administration) et la date de vérification.</p>")}
  </div>
</section>
{cta("Une démarche à confier ?", "Dites-nous laquelle : nous vous envoyons la liste des documents et une proposition.", msg)}"""
pages["demarches-administratives/"] = page("demarches-administratives/", "Démarches administratives à Rabat : CNSS, AMO, Moukataâ | OxyCare",
                                           "OxyCare prend en charge vos démarches à Rabat : légalisations et certificats en Moukataâ, dossiers CNSS et AMO, état civil. Suivi à chaque étape.",
                                           body, msg)

# ---- Automobile
msg = "Bonjour OxyCare, je souhaite confier l’entretien de mon véhicule."
body = page_hero("Gestion automobile", "Automobile · Rabat", "Gestion automobile à Rabat : votre voiture entre de bonnes mains",
                 "Visite technique, vidange, entretien et renouvellement de l’assurance : nous prenons votre véhicule en charge jusqu’à la remise des clés.",
                 "auto.webp", "Un membre de l’équipe OxyCare vérifie une voiture sur sa tablette",
                 wa_btn(msg)) + f"""
<section class="section">
  <div class="wrap">
    <div class="section__head"><p class="kicker">Ce que nous gérons</p><h2>L’entretien sans perdre une journée</h2><p>Liste à confirmer {TBC}</p></div>
    <div class="cards">
      <div class="card"><h3>Visite technique</h3><p>Nous passons la visite technique à votre place.</p></div>
      <div class="card"><h3>Vidange et entretien</h3><p>Entretien mécanique chez un garagiste de confiance.</p></div>
      <div class="card"><h3>Assurance</h3><p>Renouvellement de votre assurance automobile.</p></div>
    </div>
  </div>
</section>
<section class="section section--alt">
  <div class="wrap">
    <div class="section__head section__head--center"><p class="kicker">Déroulement</p><h2>Comment ça se passe</h2></div>
    {process([("Votre demande", "Vous nous dites ce qu’il faut faire et quand le véhicule est disponible."), ("La proposition", f"Vous recevez le détail et le prix {TBC}."), ("La prise en charge", "Nous récupérons le véhicule et nous occupons de tout."), ("La remise des clés", "Nous vous rendons le véhicule, avec un compte-rendu WhatsApp.")])}
  </div>
</section>
<section class="section">
  <div class="wrap narrow"><h2>Prix</h2>{PRICE_TODO}</div>
</section>
{cta("Votre voiture a besoin d’attention ?", "Dites-nous quoi faire et quand.", msg)}"""
pages["gestion-automobile/"] = page("gestion-automobile/", "Gestion automobile à Rabat : visite technique, vidange, assurance | OxyCare",
                                    "Visite technique, vidange, entretien et renouvellement d’assurance à Rabat : OxyCare prend votre voiture en charge et vous envoie un compte-rendu.",
                                    body, msg)

# ---- Tarifs
msg = "Bonjour OxyCare, je souhaite connaître vos tarifs."
rows = "".join(f"<tr><td>{t}</td><td>{TBC}</td></tr>" for t in ["Accompagnement à un rendez-vous médical", "Courses ou marché accompagné", "Démarche en Moukataâ", "Dossier CNSS ou AMO", "Visite technique", "Vidange et entretien"])
body = f"""<section class="hero hero--page">
  <div class="wrap narrow">
    {crumbs("Tarifs")}
    <p class="kicker">Tarifs</p>
    <h1>Nos tarifs</h1>
    <p class="lead">Trois façons de travailler avec nous. Les prix ci-dessous seront publiés dès leur validation par OxyCare.</p>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="prices">
      <div class="price"><p class="kicker">Une tâche précise</p><h2 style="font-size:1.35rem">À la carte</h2><p class="price__amount">{TBC}</p><ul><li>Un rendez-vous accompagné</li><li>Une démarche administrative</li><li>Une visite technique ou une vidange</li><li>Des courses ou une livraison</li></ul>{wa_btn("Bonjour OxyCare, je souhaite un tarif pour une tâche à la carte.", "Demander ce tarif")}</div>
      <div class="price price--main"><p class="kicker">Accompagnement régulier</p><h2 style="font-size:1.35rem">Forfait mensuel</h2><p class="price__amount">{TBC}</p><ul><li>Accompagnement régulier d’un parent</li><li>Suivi des rendez-vous et des démarches</li><li>Comptes-rendus WhatsApp après chaque intervention</li><li>Un interlocuteur dédié</li></ul>{wa_btn("Bonjour OxyCare, le forfait mensuel m’intéresse.", "Demander ce tarif")}</div>
      <div class="price"><p class="kicker">Offre de l’été · MRE</p><h2 style="font-size:1.35rem">Pack Marhaba Bkoum</h2><p class="price__amount">{TBC}</p><ul><li>Démarches administratives</li><li>Logistique automobile</li><li>Accompagnement de vos proches</li><li>Conciergerie pendant le séjour</li></ul><a class="btn btn--wa" href="{u('marhaba-bkoum/')}">Voir le pack</a></div>
    </div>
  </div>
</section>
<section class="section section--alt">
  <div class="wrap cards cards--2">
    <div>
      <h2>Prix à la carte</h2>
      <table style="width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden">
        <thead><tr><th style="text-align:left;padding:12px 16px;background:var(--imperial);color:#fff">Prestation</th><th style="text-align:left;padding:12px 16px;background:var(--imperial);color:#fff">Prix</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    <div>
      <h2>Bon à savoir</h2>
      <div class="card" style="margin-bottom:14px"><h3>De quoi dépend le prix ?</h3><p>Du service demandé, de sa durée, de sa fréquence et du lieu d’intervention.</p></div>
      <div class="card" style="margin-bottom:14px"><h3>Déplacements</h3><p>Frais de déplacement hors zones principales {TBC}</p></div>
      <div class="card"><h3>Paiement</h3><p>Moyens de paiement acceptés {TBC}</p></div>
    </div>
  </div>
</section>
{cta("Une question sur nos prix ?", "Décrivez votre besoin, nous vous répondons avec un prix précis.", msg)}"""
body = body.replace("<td>", '<td style="padding:12px 16px;border-top:1px solid var(--line)">')
pages["tarifs/"] = page("tarifs/", "Tarifs : à la carte, forfait mensuel, pack Marhaba Bkoum | OxyCare",
                        "Les tarifs OxyCare à Rabat : tâches à la carte, forfait mensuel d’accompagnement des seniors et pack Marhaba Bkoum pour les MRE.",
                        body, msg)

# ---- Témoignages
msg = "Bonjour OxyCare, je souhaite laisser un avis sur votre service."
body = f"""<section class="hero hero--page">
  <div class="wrap narrow">
    {crumbs("Témoignages")}
    <p class="kicker">Témoignages</p>
    <h1>Ce que disent les familles</h1>
    <p class="lead">Nous publions uniquement des avis réels, avec l’accord écrit des personnes concernées. Aucun avis n’est inventé ni rémunéré.</p>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="cards">
      {todo("avis 1", "<p>Texte de l’avis, prénom et initiale, situation (ex. « Fille d’une bénéficiaire, Paris »), date. Accord écrit conservé.</p>")}
      {todo("avis 2", "<p>Idem.</p>")}
      {todo("avis 3", "<p>Idem. Le plan prévoit au moins 5 avis avant le lancement public.</p>")}
    </div>
  </div>
</section>
<section class="section section--alt">
  <div class="wrap cards cards--2">
    <div><h2>En vidéo</h2>{todo("vidéos", "<p>Courtes vidéos de témoignage, avec accord écrit.</p>")}</div>
    <div><h2>Avis Google</h2>{todo("fiche Google", "<p>Lien ou module vers les avis de la fiche Google Business « OxyCare », une fois la fiche vérifiée.</p>")}</div>
  </div>
</section>
<section class="section">
  <div class="wrap narrow">
    <h2>Vous êtes client ?</h2>
    <p>Votre avis aide d’autres familles à nous faire confiance. Envoyez-le-nous sur WhatsApp ou laissez-le sur notre <a class="link" href="{FACEBOOK}" target="_blank" rel="noopener">page Facebook</a>.</p>
    <p>{wa_btn(msg, "Laisser un avis sur WhatsApp")}</p>
  </div>
</section>"""
pages["temoignages/"] = page("temoignages/", "Témoignages et avis de familles | OxyCare Rabat",
                             "Avis réels de familles accompagnées par OxyCare à Rabat, publiés avec leur accord écrit.",
                             body, msg)

# ---- À propos
msg = "Bonjour OxyCare, j’ai une question sur votre équipe."
team = "".join(todo(f"membre {i}", "<p>Photo réelle, prénom, rôle et une phrase de présentation. Accord écrit pour la photo.</p>") for i in range(1, 5))
body = f"""<section class="hero hero--page">
  <div class="wrap">
    {crumbs("À propos")}
    <div class="hero__grid">
      <div>
        <p class="kicker">À propos d’OxyCare</p>
        <h1>Une assistance de proximité pour les familles de Rabat</h1>
        <p class="lead">OxyCare est le nouveau nom d’Oxygène Excellence Assistance : même équipe, mêmes services, même engagement. Votre confiance, notre exigence.</p>
      </div>
      <div class="hero__media"><img src="{u('assets/img/equipe.webp')}" alt="L’équipe OxyCare en uniforme dans une rue de Rabat" width="1400" height="933" fetchpriority="high"></div>
    </div>
  </div>
</section>
<section class="section" style="padding-top:24px">
  <div class="wrap cards cards--2">
    <div class="card card--accent"><p class="kicker">Notre mission</p><h2 style="font-size:1.4rem">Vous simplifier la vie, avec humanité</h2><p>Libérer votre quotidien des contraintes administratives et logistiques, tout en offrant à vos proches une présence fiable, attentive et respectueuse.</p></div>
    <div class="card card--accent"><p class="kicker">Notre vision</p><h2 style="font-size:1.4rem">Une référence locale pour les familles</h2><p>Construire à Rabat un service d’assistance de proximité reconnu pour sa rigueur, sa confiance et la qualité de chaque relation humaine.</p></div>
  </div>
</section>
<section class="section section--alt">
  <div class="wrap">
    <div class="section__head"><p class="kicker">Nos valeurs</p><h2>Confiance, rigueur, humanité</h2></div>
    <div class="cards">
      <div class="card"><h3>Confiance</h3><p>Un compte-rendu WhatsApp après chaque intervention et des protocoles écrits.</p></div>
      <div class="card"><h3>Rigueur</h3><p>Des listes de contrôle, des dossiers suivis et une équipe formée, en uniforme.</p></div>
      <div class="card"><h3>Humanité</h3><p>Le respect de la dignité et du rythme de chacun. Nous accompagnons, nous ne remplaçons pas.</p></div>
    </div>
  </div>
</section>
<section class="section" id="equipe">
  <div class="wrap">
    <div class="section__head"><p class="kicker">L’équipe</p><h2>Les personnes qui interviennent chez vous</h2></div>
    <div class="cards cards--4">{team}</div>
    <div style="margin-top:22px">{todo("formation", "<p>Formation suivie par l’équipe (accueil des seniors, premiers secours…), seulement si elle est réelle.</p>")}</div>
  </div>
</section>
<section class="section section--alt" id="protocoles">
  <div class="wrap">
    <div class="section__head"><p class="kicker">Protocoles</p><h2>Ce qui se passe si quelque chose ne va pas</h2></div>
    <div class="cards">
      <div><h3>Protocole d’incident</h3>{todo("protocole d’incident", "<p>Conduite à tenir en cas de malaise, chute, accident ou imprévu ; personnes prévenues et délais.</p>")}</div>
      <div><h3>Politique de réclamation</h3>{todo("réclamations", "<p>Comment faire une réclamation, à qui, délai de réponse, suite donnée.</p>")}</div>
      <div><h3>Assurance</h3>{todo("assurance", "<p>Mention de l’assurance responsabilité civile professionnelle, uniquement si elle existe.</p>")}</div>
    </div>
  </div>
</section>
<section class="section" id="zones">
  <div class="wrap">
    <div class="section__head"><p class="kicker">Zones d’intervention</p><h2>Basés à Agdal, au service de Rabat</h2></div>
    {ZONES}
    <div class="card" style="margin-top:22px"><h3>Un nouveau nom</h3><p>Vous nous connaissiez sous le nom Oxygène Excellence Assistance. Nous devenons OxyCare, avec la même équipe et les mêmes services. Notre numéro WhatsApp reste le même. Retrouvez-nous sur <a class=\"link\" href=\"{FACEBOOK}\" target=\"_blank\" rel=\"noopener\">Facebook</a>, <a class=\"link\" href=\"{INSTAGRAM}\" target=\"_blank\" rel=\"noopener\">Instagram</a> et <a class=\"link\" href=\"{TIKTOK}\" target=\"_blank\" rel=\"noopener\">TikTok</a>.</p></div>
  </div>
</section>
{cta("Faisons connaissance", "Une question sur notre équipe ou notre façon de travailler ?", msg)}"""
pages["a-propos/"] = page("a-propos/", "À propos : l’équipe, nos valeurs et nos protocoles | OxyCare",
                          "OxyCare, anciennement Oxygène Excellence Assistance : une équipe basée à Agdal, des valeurs de confiance, rigueur et humanité, et des protocoles écrits.",
                          body, msg)

# ---- Blog
msg = "Bonjour OxyCare, j’ai une question sur une démarche."
guides = [
    ("Légalisation de signature en Moukataâ : comment ça marche", "demarches-administratives/"),
    ("Préparer la visite technique de sa voiture", "gestion-automobile/"),
    ("Dossier de remboursement AMO : les étapes", "demarches-administratives/"),
    ("MRE : la liste des démarches à préparer avant l’été", "marhaba-bkoum/"),
]
cards = "".join(f'<article class="card"><p class="kicker">Guide · en préparation</p><h2 style="font-size:1.15rem">{t}</h2><p>Publié avec la source officielle et la date de vérification.</p><a class="link" href="{u(p)}">Service lié</a></article>' for t, p in guides)
body = f"""<section class="hero hero--page">
  <div class="wrap narrow">
    {crumbs("Blog")}
    <p class="kicker">Blog</p>
    <h1>Guides pratiques</h1>
    <p class="lead">Des réponses claires aux questions que se posent les familles, avec les sources officielles et la date de vérification de chaque information.</p>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="cards cards--2">{cards}</div>
    <div style="margin-top:22px">{todo("articles", "<p>Rédaction des 4 à 6 premiers guides, avec source officielle, auteur et date de vérification. Prévu après le lancement dans le plan du site.</p>")}</div>
  </div>
</section>
{cta("Une question sur une démarche ?", "Posez-la nous directement.", msg)}"""
pages["blog/"] = page("blog/", "Blog : guides pratiques pour les démarches à Rabat | OxyCare",
                      "Guides pratiques d’OxyCare : démarches en Moukataâ, AMO, visite technique, préparation de l’été pour les MRE. Avec sources officielles.",
                      body, msg)

# ---- Contact
body = f"""<section class="hero hero--page" style="padding-bottom:0">
  <div class="wrap narrow">
    {crumbs("Contact")}
    <p class="kicker">Contact</p>
    <h1>Contacter OxyCare</h1>
    <p class="lead">WhatsApp reste le moyen le plus rapide. Le formulaire est là pour ceux qui ne l’utilisent pas.</p>
  </div>
</section>
{contact_section("Écrivez-nous, appelez-nous", "Un message suffit : nous revenons vers vous pour comprendre votre besoin.")}
<section class="section section--alt">
  <div class="wrap"><div class="section__head"><p class="kicker">Zones desservies</p><h2>Où intervenons-nous ?</h2></div>{ZONES}</div>
</section>"""
pages["contact/"] = page("contact/", "Contact : WhatsApp, téléphone et formulaire | OxyCare Rabat",
                         "Contactez OxyCare à Rabat par WhatsApp au +212 677-447844, par téléphone ou via le formulaire. Zones desservies et horaires.",
                         body, "Bonjour OxyCare, je souhaite des informations.")

# ---- Mentions légales (projet)
body = f"""<section class="section">
  <div class="wrap narrow prose">
    {crumbs("Mentions légales")}
    <h1>Mentions légales</h1>
    {todo("validation juridique", "<p>Projet de texte à compléter et à faire valider par un professionnel du droit avant la mise en ligne publique.</p>")}
    <h2>Éditeur du site</h2>
    <p>OxyCare (anciennement Oxygène Excellence Assistance), Rabat, Maroc.</p>
    <p>Raison sociale, forme juridique, siège social, RC, ICE, directeur de la publication : {TBC}</p>
    <p>Contact : <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p>
    <h2>Hébergement</h2>
    <p>Prototype hébergé par GitHub Pages (GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis). L’hébergeur définitif sera indiqué à la mise en production {TBC}</p>
    <h2>Photographies</h2>
    <p>Les photographies actuelles sont des visuels d’illustration provisoires. Elles seront remplacées par des photos réelles de l’équipe, prises avec l’accord écrit des personnes photographiées.</p>
    <h2>Propriété intellectuelle</h2>
    <p>Les textes, le logo et la charte graphique d’OxyCare ne peuvent pas être reproduits sans autorisation.</p>
  </div>
</section>"""
pages["mentions-legales/"] = page("mentions-legales/", "Mentions légales | OxyCare", "Mentions légales du site OxyCare, Rabat.", body,
                                  "Bonjour OxyCare, j’ai une question.", noindex=True)

# ---- Confidentialité (projet)
body = f"""<section class="section">
  <div class="wrap narrow prose">
    {crumbs("Confidentialité")}
    <h1>Politique de confidentialité</h1>
    {todo("validation juridique", "<p>Projet à faire valider par un professionnel, au regard de la loi marocaine 09-08 (CNDP) et, pour les visiteurs européens, du RGPD.</p>")}
    <h2>Données collectées</h2>
    <p>Par le formulaire de contact : nom, téléphone, e-mail (facultatif), service concerné, secteur (facultatif) et votre message. Nous ne demandons aucune information de santé sur le site.</p>
    <h2>Utilisation</h2>
    <p>Ces informations servent uniquement à vous recontacter au sujet de votre demande. Elles ne sont ni vendues ni cédées.</p>
    <h2>Destinataires</h2>
    <p>Les demandes du formulaire nous sont transmises par e-mail via le service FormSubmit (formsubmit.co). Les messages WhatsApp passent par WhatsApp (Meta).</p>
    <h2>Durée de conservation</h2>
    <p>{TBC}</p>
    <h2>Cookies et mesure d’audience</h2>
    <p>Le site ne dépose actuellement aucun cookie et n’utilise aucun outil de mesure d’audience. Si un outil est ajouté, un bandeau de consentement sera mis en place.</p>
    <h2>Vos droits</h2>
    <p>Vous pouvez demander l’accès, la rectification ou la suppression de vos données en écrivant à <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    <p>Responsable du traitement et déclaration CNDP : {TBC}</p>
  </div>
</section>"""
pages["confidentialite/"] = page("confidentialite/", "Politique de confidentialité | OxyCare", "Comment OxyCare utilise les informations envoyées par le formulaire de contact.", body,
                                 "Bonjour OxyCare, j’ai une question sur mes données.", noindex=True)

# ---- 404
body = f"""<section class="section">
  <div class="wrap narrow">
    <p class="kicker">Erreur 404</p>
    <h1>Cette page n’existe pas</h1>
    <p class="lead">Le lien est peut-être ancien ou incomplet.</p>
    <div class="hero__actions"><a class="btn btn--primary" href="{u()}">Retour à l’accueil</a>{wa_btn("Bonjour OxyCare, je cherche une information sur votre site.")}</div>
  </div>
</section>"""
page404 = page("404.html", "Page introuvable | OxyCare", "Cette page n’existe pas.", body, "Bonjour OxyCare.", noindex=True)

# ---------------------------------------------------------------- écriture
for slug, html in pages.items():
    out = ROOT / slug / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
(ROOT / "404.html").write_text(page404.replace(f'<link rel="canonical" href="{SITE}404.html">\n', ""), encoding="utf-8")

indexable = [s for s in pages if s not in ("mentions-legales/", "confidentialite/")]
urls = "".join(f"  <url><loc>{SITE}{s}</loc><lastmod>{TODAY}</lastmod></url>\n" for s in indexable)
(ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
print(f"{len(pages)} pages + 404 générées, sitemap : {len(indexable)} URL")
