/* macdnie.com — the site's own script (the cookie banner is consent.js).
 * Two small enhancements; every page works without them. No tracking, no fetches.
 *
 * 1. Header menus. The language menu and the phone menu are <details>
 *    disclosures, so they open and close with no script. This only adds what
 *    <details> lacks: closing on Escape, on a tap outside, when focus leaves,
 *    and after choosing a link inside.
 * 2. Home hero. Reveals the secure-channel transcript line by line, like the
 *    real handshake. Without JS (or with reduced motion) every line is simply
 *    visible: the class that hides lines is only ever added here. */
(function () {
  "use strict";

  var menus = document.querySelectorAll(".lang-menu, .nav-menu");
  function closeMenus(except) {
    for (var m = 0; m < menus.length; m += 1) {
      if (menus[m] !== except) menus[m].removeAttribute("open");
    }
  }
  if (menus.length) {
    document.addEventListener("click", function (e) {
      var inside = e.target.closest ? e.target.closest(".lang-menu, .nav-menu") : null;
      // A link inside a menu was chosen: close it (same-page anchors do not reload).
      if (inside && e.target.closest("a")) { closeMenus(null); return; }
      closeMenus(inside);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      for (var m = 0; m < menus.length; m += 1) {
        if (menus[m].hasAttribute("open")) {
          menus[m].removeAttribute("open");
          var s = menus[m].querySelector("summary");
          if (s && menus[m].contains(document.activeElement)) s.focus();
        }
      }
    });
    document.addEventListener("focusin", function (e) {
      for (var m = 0; m < menus.length; m += 1) {
        if (!menus[m].contains(e.target)) menus[m].removeAttribute("open");
      }
    });
  }

  var t = document.querySelector(".transcript");
  if (!t) return;
  if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  var lines = t.querySelectorAll(".ln");
  if (!lines.length) return;
  t.classList.add("armed");

  var i = 0;
  function next() {
    if (i >= lines.length) return;
    lines[i].classList.add("on");
    i += 1;
    window.setTimeout(next, 620);
  }
  window.setTimeout(next, 420);
})();
