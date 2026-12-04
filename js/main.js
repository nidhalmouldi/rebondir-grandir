/* =========================================================
   CONFIGURATION — à personnaliser
   ========================================================= */
// Lien de prise de rendez-vous (Calendly, Cal.com, Google Agenda "pages de réservation"…).
// Exemple : "https://calendly.com/rebondir-grandir/appel-decouverte-10min"
// Laisser vide pour afficher le bloc de repli (téléphone / e-mail).
const BOOKING_URL = "";

/* =========================================================
   Messages du « voyant d'énergie »
   ========================================================= */
const ENERGY = {
  green: "🟢 Super ! Vous avez encore de l'énergie. C'est le bon moment pour repérer ce qui vous ressource… et le préserver.",
  orange: "🟠 Vous commencez à être sur la réserve. Votre voyant essaie peut-être de vous dire quelque chose : et si on en parlait ? <a href=\"#rdv\">Réserver un appel découverte</a>",
  red: "🔴 Vous êtes à plat. Il est temps de prendre soin de vous, sans culpabiliser. Je peux vous aider à refaire le plein : <a href=\"#rdv\">réservons 10 minutes pour en parler</a>."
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

  // Prise de rendez-vous
  const booking = document.getElementById("booking");
  if (!booking) { /* page sans bloc RDV */ }
  else if (BOOKING_URL) {
    const iframe = document.createElement("iframe");
    iframe.src = BOOKING_URL;
    iframe.title = "Réserver un appel découverte";
    iframe.loading = "lazy";
    booking.appendChild(iframe);
  } else {
    booking.innerHTML = `
      <div class="booking-fallback">
        <h3>Appel découverte · 10 min · offert</h3>
        <p>La réservation en ligne arrive bientôt. En attendant, appelez-moi ou écrivez-moi : je vous réponds rapidement pour fixer un créneau.</p>
        <a href="tel:+33659014911" class="btn btn--pink">Appeler maintenant</a>
        <p style="margin-top:14px"><a href="mailto:grandjeanclotilde@gmail.com?subject=Appel%20d%C3%A9couverte">ou par e-mail</a></p>
      </div>`;
  }

  // Animations d'apparition
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add("is-visible"); io.unobserve(e.target); }
    });
  }, { threshold: 0.12 });
  document.querySelectorAll(".reveal").forEach(el => io.observe(el));
});
