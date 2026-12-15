/* Crystal Clear Guides — page behaviour.
   Small and dependency-free: mobile menu, runtime brand swap, the self-check quiz. */
(function () {
  "use strict";

  /* ---------- mobile menu ---------- */
  var menuBtn = document.querySelector("[data-menu]");
  var panel = document.querySelector("[data-menu-panel]");
  if (menuBtn && panel) {
    menuBtn.addEventListener("click", function () {
      panel.classList.toggle("is-open");
      var open = panel.classList.contains("is-open");
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
      menuBtn.innerHTML = open
        ? '<svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg>'
        : '<svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>';
    });
  }

  /* ---------- runtime brand swap: ?brand=<id> ----------
     The build writes every brand file into assets/brands.json. Opening any page
     with ?brand=alt-brand-example re-skins it without touching the markup. */
  var params = new URLSearchParams(window.location.search);
  var brandId = params.get("brand");
  if (brandId) {
    var root = document.body.dataset.root || "";
    fetch(root + "assets/brands.json")
      .then(function (r) { return r.json(); })
      .then(function (all) {
        var b = all[brandId];
        if (!b) return;
        var st = document.documentElement.style;
        Object.keys(b.colors || {}).forEach(function (k) {
          st.setProperty("--" + k.replace(/[A-Z]/g, function (m) { return "-" + m.toLowerCase(); }), b.colors[k]);
        });
        st.setProperty("--display-weight", (b.fonts && b.fonts.displayWeight) || 700);
        document.querySelectorAll(".cc-brand__name").forEach(function (el) { el.textContent = b.name; });
        document.body.dataset.brand = b.id;
      })
      .catch(function () { /* the brand swap is a demo nicety, never a blocker */ });
  }

  /* ---------- self-check quiz ---------- */
  var quiz = document.querySelector("[data-quiz]");
  if (!quiz) return;

  var steps = Array.prototype.slice.call(quiz.querySelectorAll(".cc-quiz-step"));
  var result = quiz.querySelector("[data-result]");
  var bar = quiz.querySelector("[data-progress]");
  var counter = quiz.querySelector("[data-counter]");
  var nextBtn = quiz.querySelector("[data-next]");
  var backBtn = quiz.querySelector("[data-back]");
  var nav = quiz.querySelector(".cc-quiz-nav");
  var index = 0;
  var answers = {};

  function render() {
    steps.forEach(function (s, i) { s.classList.toggle("is-active", i === index); });
    counter.textContent = "Question " + (index + 1) + " of " + steps.length;
    bar.style.width = Math.round(((index + 1) / steps.length) * 100) + "%";
    backBtn.disabled = index === 0;
    nextBtn.disabled = !answers[index];
    nextBtn.textContent = index === steps.length - 1 ? "See the result" : "Next";
  }

  quiz.querySelectorAll(".cc-option").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var step = btn.closest(".cc-quiz-step");
      var i = parseInt(step.dataset.step, 10) - 1;
      step.querySelectorAll(".cc-option").forEach(function (o) { o.classList.remove("is-selected"); });
      btn.classList.add("is-selected");
      answers[i] = btn.dataset.answer;
      nextBtn.disabled = false;
    });
  });

  nextBtn.addEventListener("click", function () {
    if (index < steps.length - 1) {
      index += 1;
      render();
    } else {
      steps.forEach(function (s) { s.classList.remove("is-active"); });
      result.classList.add("is-active");
      nav.style.display = "none";
      bar.style.width = "100%";
      counter.textContent = "Done";
    }
  });

  backBtn.addEventListener("click", function () {
    if (index > 0) { index -= 1; render(); }
  });

  render();
})();
