const slides = Array.from(document.querySelectorAll("[data-slide]"));
const dots = Array.from(document.querySelectorAll("[data-slide-to]"));
const tabs = Array.from(document.querySelectorAll("[data-filter]"));
const cards = Array.from(document.querySelectorAll("[data-category]"));

let currentSlide = 0;
let slideTimer = null;

function showSlide(index) {
  currentSlide = index;
  slides.forEach((slide, slideIndex) => {
    slide.classList.toggle("active", slideIndex === index);
  });
  dots.forEach((dot, dotIndex) => {
    dot.classList.toggle("active", dotIndex === index);
  });
}

function startSlider() {
  if (slides.length <= 1) {
    return;
  }

  slideTimer = window.setInterval(() => {
    showSlide((currentSlide + 1) % slides.length);
  }, 4200);
}

dots.forEach((dot) => {
  dot.addEventListener("click", () => {
    window.clearInterval(slideTimer);
    showSlide(Number(dot.dataset.slideTo));
    startSlider();
  });
});

tabs.forEach((tab) => {
  tab.addEventListener("click", () => {
    const filter = tab.dataset.filter;

    tabs.forEach((item) => item.classList.toggle("active", item === tab));
    cards.forEach((card) => {
      const isVisible = filter === "all" || card.dataset.category === filter;
      card.classList.toggle("hidden", !isVisible);
    });
  });
});

startSlider();
