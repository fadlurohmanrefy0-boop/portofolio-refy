(() => {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  if (!window.gsap || !window.ScrollTrigger) return;
  gsap.registerPlugin(ScrollTrigger);

  // Lenis Smooth Scroll
  if (window.Lenis) {
    const lenis = new Lenis({ lerp: 0.08, smoothWheel: true });
    lenis.on("scroll", ScrollTrigger.update);
    gsap.ticker.add((t) => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
  }

  // Hero Entrance Animation
  const heroTl = gsap.timeline({ delay: 0.2 });
  heroTl.fromTo(".hero-meta", { y: 20, opacity: 0 }, { y: 0, opacity: 1, duration: 0.8, ease: "power3.out" })
        .fromTo(".hero-title", { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 1, ease: "power4.out" }, "-=0.6")
        .fromTo(".hero-bottom", { y: 20, opacity: 0 }, { y: 0, opacity: 1, duration: 0.8, ease: "power3.out" }, "-=0.8")
        .fromTo(".hero-visual", { scale: 0.95, opacity: 0 }, { scale: 1, opacity: 1, duration: 1.2, ease: "power3.out" }, "-=1");

  // Scroll Reveal (General)
  const reveals = document.querySelectorAll(".reveal");
  reveals.forEach((el) => {
    gsap.fromTo(el, 
      { y: 40, opacity: 0 },
      {
        y: 0, opacity: 1, duration: 0.9, ease: "power3.out",
        scrollTrigger: { trigger: el, start: "top 85%", once: true }
      }
    );
  });

  // Stagger Reveal for Project Cards
  const projectCards = document.querySelectorAll(".project-card");
  projectCards.forEach((card, i) => {
    gsap.fromTo(card,
      { y: 50, opacity: 0 },
      {
        y: 0, opacity: 1, duration: 1, ease: "power3.out",
        scrollTrigger: { trigger: card, start: "top 85%", once: true }
      }
    );
  });

  window.addEventListener("load", () => ScrollTrigger.refresh());
})();