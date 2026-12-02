(function () {
  "use strict";

  var root = document.documentElement;

  /* sticky bar shadow */
  var bar = document.querySelector("[data-bar]");
  if (bar) {
    var ticking = false;
    var onScroll = function () {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () {
        bar.classList.toggle("is-stuck", window.scrollY > 8);
        ticking = false;
      });
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* lightbox */
  var dialog = document.querySelector("[data-lightbox]");
  var shots = Array.prototype.slice.call(document.querySelectorAll("a.shot"));

  if (dialog && typeof dialog.showModal === "function" && shots.length) {
    var img = dialog.querySelector("[data-lb-img]");
    var cap = dialog.querySelector("[data-lb-cap]");
    var group = [];
    var index = 0;

    var show = function (i) {
      index = (i + group.length) % group.length;
      var link = group[index];
      var thumb = link.querySelector("img");
      img.src = link.getAttribute("href");
      img.alt = thumb ? thumb.alt : "";
      cap.textContent = link.getAttribute("data-caption") || "";
      var next = group[(index + 1) % group.length];
      new Image().src = next.getAttribute("href");
    };

    shots.forEach(function (link) {
      link.addEventListener("click", function (event) {
        if (event.metaKey || event.ctrlKey || event.shiftKey) return;
        event.preventDefault();
        var strip = link.closest(".strip, .dark__strip");
        group = strip ? Array.prototype.slice.call(strip.querySelectorAll("a.shot")) : shots;
        show(group.indexOf(link));
        dialog.showModal();
      });
    });

    dialog.addEventListener("click", function (event) {
      if (event.target === dialog) dialog.close();
    });
    dialog.querySelector("[data-close]").addEventListener("click", function () {
      dialog.close();
    });
    dialog.querySelector("[data-prev]").addEventListener("click", function () {
      show(index - 1);
    });
    dialog.querySelector("[data-next]").addEventListener("click", function () {
      show(index + 1);
    });
    dialog.addEventListener("keydown", function (event) {
      if (event.key === "ArrowLeft") { event.preventDefault(); show(index - 1); }
      if (event.key === "ArrowRight") { event.preventDefault(); show(index + 1); }
    });
  }

  /* quiet reveal */
  var targets = document.querySelectorAll(".entry, .strip, .card, .steps li");
  if ("IntersectionObserver" in window && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -6% 0px", threshold: 0.04 });
    Array.prototype.forEach.call(targets, function (el) { io.observe(el); });
  } else {
    Array.prototype.forEach.call(targets, function (el) { el.classList.add("in"); });
  }

  /* footer year stays current */
  var meta = document.querySelector(".foot__meta");
  if (meta) {
    var y = new Date().getFullYear();
    if (y > 2026) meta.textContent = meta.textContent.replace("© 2026", "© " + y);
  }
})();
