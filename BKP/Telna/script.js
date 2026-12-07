const header = document.querySelector(".header");
const navToggle = document.querySelector(".nav-toggle");
const nav = document.querySelector(".nav");
const tripForm = document.querySelector("#trip-form");
const tripNote = document.querySelector("#trip-note");

navToggle.addEventListener("click", () => {
  const isExpanded = navToggle.getAttribute("aria-expanded") === "true";
  navToggle.setAttribute("aria-expanded", String(!isExpanded));
  navToggle.setAttribute("aria-label", isExpanded ? "Open menu" : "Close menu");
  nav.classList.toggle("open", !isExpanded);
});

nav.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    navToggle.setAttribute("aria-expanded", "false");
    navToggle.setAttribute("aria-label", "Open menu");
    nav.classList.remove("open");
  });
});

const updateHeader = () => header.classList.toggle("is-stuck", window.scrollY > 24);
window.addEventListener("scroll", updateHeader, { passive: true });
updateHeader();

const revealItems = document.querySelectorAll(".reveal");
if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver((entries, currentObserver) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible");
        currentObserver.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12 });
  revealItems.forEach((item) => observer.observe(item));
} else {
  revealItems.forEach((item) => item.classList.add("visible"));
}

tripForm.addEventListener("submit", (event) => {
  event.preventDefault();
  if (!tripForm.reportValidity()) return;

  const formData = new FormData(tripForm);
  const date = formData.get("when");
  const message = [
    "Hi Telna, I’m planning a Kenya adventure!",
    `I’m interested in: ${formData.get("interest")}`,
    date ? `I’m thinking about: ${date}` : "",
  ].filter(Boolean).join("\n");
  tripNote.textContent = "Opening WhatsApp with your trip idea…";
  window.open(`https://wa.me/254114137056?text=${encodeURIComponent(message)}`, "_blank", "noopener,noreferrer");
});

const bar = document.querySelector(".progress i");
const toTop = document.querySelector(".to-top");
const onScroll = () => {
  const max = document.documentElement.scrollHeight - window.innerHeight;
  bar.style.transform = `scaleX(${max > 0 ? Math.min(window.scrollY / max, 1) : 0})`;
  toTop.classList.toggle("is-shown", window.scrollY > 900);
};
window.addEventListener("scroll", onScroll, { passive: true });
onScroll();
toTop.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));

document.querySelector("#year").textContent = new Date().getFullYear();
