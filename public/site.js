// Syed Enterprises — small, honest JavaScript. No tracking, no frameworks.
(function () {
  // Mobile nav toggle
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("main-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.textContent = open ? "Close" : "Menu";
    });
  }

  // FAQ accordion
  document.querySelectorAll(".faq-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var item = btn.closest(".faq-item");
      var panel = item.querySelector(".faq-panel");
      var open = item.classList.toggle("open");
      panel.classList.toggle("open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });

  // Back to top
  var toTop = document.querySelector(".to-top");
  if (toTop) {
    var onScroll = function () {
      toTop.classList.toggle("show", window.scrollY > 600);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    toTop.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  // Contact form: builds a mailto link, sends nothing itself.
  var form = document.getElementById("contact-form");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var name = document.getElementById("cf-name").value.trim();
      var email = document.getElementById("cf-email").value.trim();
      var msg = document.getElementById("cf-msg").value.trim();
      var ok = true;
      var setErr = function (id, bad) {
        document.getElementById(id).hidden = !bad;
        if (bad) ok = false;
      };
      setErr("cf-name-err", name === "");
      setErr("cf-email-err", !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email));
      setErr("cf-msg-err", msg === "");
      if (!ok) return;
      var subject = encodeURIComponent("Message from " + name + " (via syedsenterprises.org)");
      var body = encodeURIComponent(msg + "\n\n— " + name + " <" + email + ">");
      window.location.href = "mailto:syedsinterprises@gmail.com?subject=" + subject + "&body=" + body;
      document.getElementById("cf-done").hidden = false;
    });
  }
})();
