document.addEventListener("DOMContentLoaded", () => {
  const year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();

  const rotatingRole = document.querySelector(".hero-role .role-rotator");
  if (rotatingRole && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const configuredRoles = rotatingRole.dataset.roles
      ?.split("|")
      .map(role => role.trim())
      .filter(Boolean) || [];
    if (typeof window.Typed !== "function") {
      console.error("Typed.js did not load, so the hero role animation could not start.");
    } else {
      new window.Typed(".text", {
        strings: configuredRoles.length ? configuredRoles : [rotatingRole.textContent.trim()],
        typeSpeed: 100,
        backSpeed: 100,
        backDelay: 1000,
        loop: true
      });
    }
  }

  // Create a decorative GitHub-style contribution grid (not live GitHub data).
  const grid = document.querySelector(".contribution-grid");
  if (grid) {
    for (let i = 0; i < 65; i++) {
      const cell = document.createElement("i");
      grid.appendChild(cell);
    }
  }

  // Theme toggle with saved preference.
  const themeToggle = document.getElementById("themeToggle");
  const savedTheme = localStorage.getItem("siam-portfolio-theme");
  if (savedTheme === "light") document.body.classList.add("light-theme");
  const updateThemeIcon = () => {
    if (!themeToggle) return;
    themeToggle.innerHTML = document.body.classList.contains("light-theme")
      ? '<i class="bi bi-moon-stars-fill"></i>'
      : '<i class="bi bi-sun-fill"></i>';
  };
  updateThemeIcon();
  themeToggle?.addEventListener("click", () => {
    document.body.classList.toggle("light-theme");
    localStorage.setItem("siam-portfolio-theme",
      document.body.classList.contains("light-theme") ? "light" : "dark");
    updateThemeIcon();
  });

  // Scroll reveal animation.
  const revealItems = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    revealItems.forEach(item => observer.observe(item));
  } else {
    revealItems.forEach(item => item.classList.add("visible"));
  }

  // Highlight the current navigation item while scrolling.
  const sections = document.querySelectorAll("main section[id]");
  const navLinks = document.querySelectorAll(".nav-link");
  const navObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        navLinks.forEach(link => {
          link.classList.toggle("active", link.getAttribute("href") === `#${entry.target.id}`);
        });
      }
    });
  }, { rootMargin: "-35% 0px -55% 0px" });
  sections.forEach(section => navObserver.observe(section));

  // Close the mobile menu after choosing a section.
  document.querySelectorAll(".navbar-nav .nav-link").forEach(link => {
    link.addEventListener("click", () => {
      const menu = document.getElementById("mainNav");
      if (menu?.classList.contains("show")) bootstrap.Collapse.getOrCreateInstance(menu).hide();
    });
  });

  const form = document.getElementById("contactForm");
  const note = document.getElementById("formNote");
  const submitButton = form?.querySelector("button[type='submit']");
  form?.addEventListener("submit", async (event) => {
    event.preventDefault();
    if (!note || !submitButton) return;

    submitButton.disabled = true;
    note.classList.remove("text-success", "text-danger");
    note.textContent = "Sending your message...";
    try {
      const csrfToken = form.querySelector("[name='csrfmiddlewaretoken']")?.value;
      const headers = { "Accept": "application/json" };
      if (csrfToken) headers["X-CSRFToken"] = csrfToken;

      const response = await fetch(form.action, {
        method: "POST",
        headers,
        body: new FormData(form)
      });
      if (!response.ok) {
        const responseBody = await response.text();
        let result = {};
        try {
          result = JSON.parse(responseBody);
        } catch {
          if (response.status === 403 && responseBody.includes("CSRF verification failed")) {
            throw new Error("Security check failed. Refresh the page and try again.");
          }
        }
        throw new Error(result && typeof result.detail === "string"
          ? result.detail
          : `The contact service returned HTTP ${response.status}.`);
      }

      const result = await response.json();
      note.textContent = result.message;
      note.classList.add("text-success");
      form.reset();
    } catch (error) {
      console.error("Contact form submission failed:", error);
      note.textContent = error instanceof Error
        ? error.message
        : "Could not send your message. Please try again.";
      note.classList.add("text-danger");
    } finally {
      submitButton.disabled = false;
    }
  });

});
