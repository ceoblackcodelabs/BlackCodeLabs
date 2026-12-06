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

document.querySelector("#year").textContent = new Date().getFullYear();
