/* =========================================================
   CONFIGURATION — à personnaliser
   ========================================================= */
// Calendrier Calendly, affiché dans une fenêtre par-dessus le site.
const BOOKING_URL = "https://calendly.com/grandjeanclotilde-15min-decouverte/30min";

/* =========================================================
   Messages du « voyant d'énergie »
   ========================================================= */
const ENERGY = {
  green: "🟢 Super ! Vous avez encore de l'énergie. C'est le bon moment pour repérer ce qui vous ressource… et le préserver.",
  orange: "🟠 Vous commencez à être sur la réserve. Votre voyant essaie peut-être de vous dire quelque chose : et si on en parlait ? <a href=\"#rdv\">Réserver un appel découverte</a>",
  red: "🔴 Vous êtes à plat. Il est temps de prendre soin de vous, sans culpabiliser. Je peux vous aider à refaire le plein : <a href=\"#rdv\">réservons 15 minutes pour en parler</a>."
};

/* ========================================================= */
document.addEventListener("DOMContentLoaded", () => {
  // Année du footer
  const y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();

  // Menu mobile
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.getElementById("nav");
  if (toggle) toggle.addEventListener("click", () => {
    const open = nav.classList.toggle("is-open");
    toggle.setAttribute("aria-expanded", open);
  });
  if (nav) nav.querySelectorAll("a").forEach(a => a.addEventListener("click", () => {
    nav.classList.remove("is-open");
    toggle.setAttribute("aria-expanded", "false");
  }));

  // Voyant d'énergie
  const result = document.querySelector(".energy__result");
  document.querySelectorAll(".energy__btn").forEach(b => {
    b.addEventListener("click", () => {
      document.querySelectorAll(".energy__btn").forEach(x => x.classList.remove("is-active"));
      b.classList.add("is-active");
      result.innerHTML = ENERGY[b.dataset.level];
    });
  });

  // Prise de rendez-vous : les boutons pointant vers #rdv ouvrent Calendly sans quitter le site.
  // Le calendrier n'est chargé qu'au premier clic (rapidité + pas de cookies tiers avant).
  let bookingModal;
  function openBooking() {
    if (!bookingModal) {
      const src = new URL(BOOKING_URL);
      src.searchParams.set("embed_domain", location.hostname || "localhost");
      src.searchParams.set("embed_type", "Inline");
      src.searchParams.set("primary_color", "e0457b");
      src.searchParams.set("hide_event_type_details", "1"); // affiche directement les créneaux
      bookingModal = document.createElement("dialog");
      bookingModal.className = "booking";
      bookingModal.setAttribute("aria-label", "Prendre rendez-vous");
      bookingModal.innerHTML = `
        <div class="booking__bar">
          <strong>Appel découverte · 15 min · offert</strong>
          <button type="button" class="booking__close" aria-label="Fermer">×</button>
        </div>
        <div class="booking__frame">
          <p>Chargement du calendrier…</p>
          <iframe title="Calendrier de réservation de l'appel découverte"></iframe>
        </div>
        <p class="booking__help">Le calendrier ne s'affiche pas ? Appelez-moi au <a href="tel:+33659014911">06 59 01 49 11</a></p>`;
      const frame = bookingModal.querySelector("iframe");
      frame.addEventListener("load", () => bookingModal.querySelector(".booking__frame p").remove(), { once: true });
      frame.src = src;
      bookingModal.querySelector(".booking__close").addEventListener("click", () => bookingModal.close());
      bookingModal.addEventListener("click", e => { if (e.target === bookingModal) bookingModal.close(); });
      bookingModal.addEventListener("close", () => document.documentElement.classList.remove("is-booking"));
      document.body.appendChild(bookingModal);
    }
    document.documentElement.classList.add("is-booking");
    bookingModal.showModal();
  }
  document.addEventListener("click", e => {
    const link = e.target.closest('a.btn[href$="#rdv"], .energy__result a[href$="#rdv"], a[data-booking]');
    if (!link || e.ctrlKey || e.metaKey || e.shiftKey) return;
    e.preventDefault();
    openBooking();
  });

  // Animations d'apparition
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add("is-visible"); io.unobserve(e.target); }
    });
  }, { threshold: 0.12 });
  document.querySelectorAll(".reveal").forEach(el => io.observe(el));
});
