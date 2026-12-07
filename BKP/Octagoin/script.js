const header = document.querySelector(".site-header");
const menuToggle = document.querySelector(".menu-toggle");
const navigation = document.querySelector(".navigation");
const bookingForm = document.querySelector("#booking-form");
const checkIn = document.querySelector("#check-in");
const checkOut = document.querySelector("#check-out");
const bookingNote = document.querySelector("#booking-note");

const today = new Date();
const localDate = new Date(today.getTime() - today.getTimezoneOffset() * 60000)
  .toISOString()
  .slice(0, 10);
checkIn.min = localDate;
checkOut.min = localDate;

checkIn.addEventListener("change", () => {
  checkOut.min = checkIn.value || localDate;
  if (checkOut.value && checkOut.value <= checkIn.value) {
    checkOut.value = "";
  }
});

menuToggle.addEventListener("click", () => {
  const isExpanded = menuToggle.getAttribute("aria-expanded") === "true";
  menuToggle.setAttribute("aria-expanded", String(!isExpanded));
  navigation.classList.toggle("is-open", !isExpanded);
});

navigation.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    menuToggle.setAttribute("aria-expanded", "false");
    navigation.classList.remove("is-open");
  });
});

const updateHeader = () => {
  header.classList.toggle("is-scrolled", window.scrollY > 24);
};
window.addEventListener("scroll", updateHeader, { passive: true });
updateHeader();

const revealItems = document.querySelectorAll(".reveal");
if ("IntersectionObserver" in window) {
  const revealObserver = new IntersectionObserver(
    (entries, observer) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12 },
  );
  revealItems.forEach((item) => revealObserver.observe(item));
} else {
  revealItems.forEach((item) => item.classList.add("is-visible"));
}

document.querySelectorAll("[data-room]").forEach((roomLink) => {
  roomLink.addEventListener("click", () => {
    const roomSelect = bookingForm.elements.room;
    roomSelect.value = roomLink.dataset.room;
  });
});

bookingForm.addEventListener("submit", (event) => {
  event.preventDefault();
  if (!bookingForm.reportValidity()) return;

  const formData = new FormData(bookingForm);
  const checkInDate = formData.get("checkin");
  const checkOutDate = formData.get("checkout");
  if (checkOutDate <= checkInDate) {
    checkOut.setCustomValidity("Check-out must be after check-in.");
    checkOut.reportValidity();
    checkOut.addEventListener("input", () => checkOut.setCustomValidity(""), { once: true });
    return;
  }

  const message = [
    "Hello Octagon Lodge, I’d like to enquire about a stay.",
    `Check in: ${checkInDate}`,
    `Check out: ${checkOutDate}`,
    `Room: ${formData.get("room")}`,
  ].join("\n");
  bookingNote.textContent = "Opening WhatsApp with your enquiry…";
  window.open(`https://wa.me/255765473564?text=${encodeURIComponent(message)}`, "_blank", "noopener,noreferrer");
});

const progressBar = document.querySelector(".progress i");
const toTop = document.querySelector(".to-top");
const onScroll = () => {
  const max = document.documentElement.scrollHeight - window.innerHeight;
  progressBar.style.transform = `scaleX(${max > 0 ? Math.min(window.scrollY / max, 1) : 0})`;
  toTop.classList.toggle("is-shown", window.scrollY > 900);
};
window.addEventListener("scroll", onScroll, { passive: true });
onScroll();
toTop.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));

const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
if ("IntersectionObserver" in window && !reduceMotion) {
  const countObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      const el = entry.target;
      const end = Number(el.dataset.count);
      const suffix = el.dataset.suffix || "";
      const start = performance.now();
      const tick = (now) => {
        const t = Math.min((now - start) / 1400, 1);
        el.textContent = Math.round(end * (1 - Math.pow(1 - t, 3))) + suffix;
        if (t < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
      observer.unobserve(el);
    });
  }, { threshold: 0.6 });
  document.querySelectorAll("[data-count]").forEach((el) => countObserver.observe(el));
}

const lightbox = document.querySelector("#lightbox");
const galleryItems = [...document.querySelectorAll(".gallery-item")];
const lbImg = lightbox.querySelector("img");
const lbCap = lightbox.querySelector("figcaption");
let lbIndex = 0;
let lbOpener = null;
const showPhoto = (i) => {
  lbIndex = (i + galleryItems.length) % galleryItems.length;
  const item = galleryItems[lbIndex];
  lbImg.src = item.dataset.full;
  lbImg.alt = item.dataset.alt;
  lbCap.textContent = item.dataset.alt;
};
const openLightbox = (i) => {
  lbOpener = galleryItems[i];
  showPhoto(i);
  lightbox.hidden = false;
  document.body.style.overflow = "hidden";
  lightbox.querySelector(".lightbox__close").focus();
};
const closeLightbox = () => {
  lightbox.hidden = true;
  document.body.style.overflow = "";
  if (lbOpener) lbOpener.focus();
};
galleryItems.forEach((item, i) => item.addEventListener("click", () => openLightbox(i)));
lightbox.querySelector(".lightbox__close").addEventListener("click", closeLightbox);
lightbox.querySelector(".lightbox__nav--prev").addEventListener("click", () => showPhoto(lbIndex - 1));
lightbox.querySelector(".lightbox__nav--next").addEventListener("click", () => showPhoto(lbIndex + 1));
lightbox.addEventListener("click", (e) => { if (e.target === lightbox) closeLightbox(); });
document.addEventListener("keydown", (e) => {
  if (lightbox.hidden) return;
  if (e.key === "Escape") closeLightbox();
  if (e.key === "ArrowLeft") showPhoto(lbIndex - 1);
  if (e.key === "ArrowRight") showPhoto(lbIndex + 1);
});

document.querySelector("#year").textContent = new Date().getFullYear();
