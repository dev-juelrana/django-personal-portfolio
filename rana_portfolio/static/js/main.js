// Small frontend enhancements. The contact form is a visual demo until connected to Django.
document.addEventListener("DOMContentLoaded", () => {
  const year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();

  const form = document.getElementById("contactForm");
  const note = document.getElementById("formNote");

  if (form && note) {
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      note.textContent = "Frontend preview only — connect this form to a Django view to send messages.";
      note.classList.add("text-warning");
    });
  }

  // Close the mobile navigation after selecting a section.
  document.querySelectorAll("#mainNav .nav-link").forEach((link) => {
    link.addEventListener("click", () => {
      const nav = document.getElementById("mainNav");
      if (nav && nav.classList.contains("show") && window.bootstrap) {
        bootstrap.Collapse.getOrCreateInstance(nav).hide();
      }
    });
  });
});

