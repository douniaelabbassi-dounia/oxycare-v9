/* OxyCare – version 9 – script commun
   Réglages à adapter : numéro WhatsApp et destination du formulaire. */
const CONFIG = {
  whatsapp: "212677447844", // format international, sans + ni zéro initial
  // Formulaire indépendant de WhatsApp : les demandes arrivent par e-mail.
  // Lors du premier envoi, FormSubmit envoie un e-mail d'activation à cette adresse : il faut cliquer sur le lien.
  // À remplacer par l'adresse professionnelle (ex. contact@oxycare.ma) dès qu'elle existe.
  formEndpoint: "https://formsubmit.co/ajax/oxygeneexcellenceassistance@gmail.com",
};

const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];

/* ---------- Mesure : événements WhatsApp, appel, formulaire ----------
   Les événements sont poussés dans window.dataLayer. Aucun outil de mesure n'est chargé :
   le site ne dépose aucun cookie. Brancher l'outil choisi (Google Tag Manager, Plausible…)
   et le bandeau de consentement adapté au moment de la mise en production. */
window.dataLayer = window.dataLayer || [];
const track = (event, data = {}) => window.dataLayer.push({ event, page: location.pathname, ...data });

/* ---------- Liens WhatsApp pré-remplis ---------- */
const pageMessage = document.body.dataset.wa || "Bonjour OxyCare, je souhaite des informations.";
const waLink = text => `https://wa.me/${CONFIG.whatsapp}?text=${encodeURIComponent(text || pageMessage)}`;
$$("[data-wa]").forEach(a => {
  a.href = waLink(a.dataset.wa);
  a.target = "_blank";
  a.rel = "noopener";
});
document.addEventListener("click", e => {
  const a = e.target.closest("a");
  if (!a) return;
  if (a.href.startsWith("https://wa.me/")) track("whatsapp_click", { label: a.dataset.track || a.textContent.trim() });
  else if (a.href.startsWith("tel:")) track("call_click", { label: a.dataset.track || a.textContent.trim() });
  else if (a.href.startsWith("mailto:")) track("email_click");
});

/* ---------- Menu ---------- */
const burger = $("#burger"), nav = $("#nav");
const setMenu = open => {
  nav.classList.toggle("is-open", open);
  burger.setAttribute("aria-expanded", open);
  burger.setAttribute("aria-label", open ? "Fermer le menu" : "Ouvrir le menu");
};
burger.addEventListener("click", () => setMenu(!nav.classList.contains("is-open")));

$$(".nav__group").forEach(group => {
  const toggle = $(".nav__toggle", group);
  const set = open => { group.classList.toggle("is-open", open); toggle.setAttribute("aria-expanded", open); };
  toggle.addEventListener("click", () => set(!group.classList.contains("is-open")));
  document.addEventListener("click", e => { if (!group.contains(e.target)) set(false); });
  group.addEventListener("focusout", e => { if (!group.contains(e.relatedTarget)) set(false); });
});
document.addEventListener("keydown", e => {
  if (e.key !== "Escape") return;
  setMenu(false);
  $$(".nav__group").forEach(g => { g.classList.remove("is-open"); $(".nav__toggle", g).setAttribute("aria-expanded", "false"); });
});

/* ---------- Ombre de l'en-tête ---------- */
const header = $("#header");
const onScroll = () => header.classList.toggle("is-scrolled", window.scrollY > 40);
onScroll();
window.addEventListener("scroll", onScroll, { passive: true });

/* ---------- Formulaire de contact (envoi par e-mail) ---------- */
const form = $("#contactForm");
if (form) {
  const err = $("#formError"), ok = $("#formOk"), fail = $("#formFail"), btn = $("button[type=submit]", form);
  const demande = new URLSearchParams(location.search).get("service");
  if (demande && [...form.service.options].some(o => o.value === demande)) form.service.value = demande;

  form.addEventListener("submit", async e => {
    e.preventDefault();
    [err, ok, fail].forEach(m => m.classList.remove("is-visible"));
    const valid = form.nom.value.trim() && form.telephone.value.replace(/\D/g, "").length >= 9 && form.service.value && form.consentement.checked;
    if (!valid) { err.classList.add("is-visible"); err.focus(); return; }
    if (form._honey.value) return; // robot

    btn.disabled = true; btn.textContent = "Envoi en cours…";
    try {
      const res = await fetch(CONFIG.formEndpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify({
          _subject: `Nouvelle demande OxyCare : ${form.service.value}`,
          _template: "table",
          Nom: form.nom.value.trim(),
          Téléphone: form.telephone.value.trim(),
          "E-mail": form.email.value.trim() || "(non renseigné)",
          Service: form.service.value,
          Secteur: form.secteur.value || "(non renseigné)",
          Message: form.message.value.trim() || "(vide)",
          Page: location.pathname,
        }),
      });
      if (!res.ok) throw new Error(res.status);
      track("form_submit", { service: form.service.value });
      form.reset();
      ok.classList.add("is-visible"); ok.focus();
    } catch {
      fail.classList.add("is-visible"); fail.focus();
      track("form_error");
    } finally {
      btn.disabled = false; btn.textContent = "Envoyer ma demande";
    }
  });
}

$$("[data-year]").forEach(el => { el.textContent = new Date().getFullYear(); });
