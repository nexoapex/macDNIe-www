/* macdnie.com — Google Analytics 4, loaded only after explicit consent.
 * Until "Aceptar/Accept" is clicked, gtag.js is never requested: this file
 * injects it, it is never present as a static <script> in page source.
 *
 * Withdrawal ("Rechazar/Reject" after an earlier accept) has to hold on the
 * page where it happens, not only on the next one:
 *   - window["ga-disable-<ID>"] is Google's documented switch; it stops the
 *     gtag.js already loaded from building further hits and from writing its
 *     cookies again;
 *   - gtag.js also keeps a short queue that it flushes when the page is
 *     hidden, so an event queued a moment before the withdrawal would still
 *     leave afterwards. sealPage() closes that route (see there);
 *   - a stored "denied" sweeps any leftover _ga* cookie on every page load.
 * Analytics cookies are written with Secure and an explicit SameSite. */
(function () {
  "use strict";
  var GA_ID = "G-N6JCPVBQ5Q";
  var STORAGE_KEY = "macdnie_consent";
  var DISABLE_KEY = "ga-disable-" + GA_ID;
  var banner = document.getElementById("consent-banner");
  var sealed = false;

  function loadGA() {
    window[DISABLE_KEY] = false;
    if (window.__gaLoaded) return;
    window.__gaLoaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("js", new Date());
    window.gtag("config", GA_ID, { cookie_flags: "SameSite=Lax;Secure" });
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_ID;
    document.head.appendChild(s);
  }

  /* A Content-Security-Policy added to a document applies to every request
   * made after it and cannot be lifted, so this ends the page's only route to
   * Google for the rest of this page view. Only needed when gtag.js is
   * already running; nothing on the site loads images or data from another
   * origin, so nothing else is affected. */
  function sealPage() {
    if (sealed) return;
    sealed = true;
    var meta = document.createElement("meta");
    meta.httpEquiv = "Content-Security-Policy";
    meta.content = "connect-src 'self'; img-src 'self'";
    document.head.appendChild(meta);
  }

  function purgeGACookies() {
    var host = location.hostname;
    document.cookie.split(";").forEach(function (entry) {
      var name = entry.split("=")[0].trim();
      if (name.indexOf("_ga") === 0) {
        document.cookie = name + "=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/;";
        document.cookie = name + "=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/; domain=" + host + ";";
      }
    });
  }

  function setConsent(value) {
    try { window.localStorage.setItem(STORAGE_KEY, value); } catch (e) {}
    if (value === "granted") {
      /* Accepting again on a page that was sealed by a withdrawal: the seal
       * cannot be undone, so start the page over with the new choice. */
      if (sealed) { location.reload(); return; }
      loadGA();
    } else {
      window[DISABLE_KEY] = true;
      if (window.__gaLoaded) sealPage();
      purgeGACookies();
    }
  }

  var stored = null;
  try { stored = window.localStorage.getItem(STORAGE_KEY); } catch (e) {}

  if (stored === "granted") {
    loadGA();
  } else {
    if (stored === "denied") purgeGACookies();
    else if (banner) banner.hidden = false;
  }

  if (banner) {
    var acceptBtn = document.getElementById("consent-accept");
    var rejectBtn = document.getElementById("consent-reject");
    if (acceptBtn) acceptBtn.addEventListener("click", function () {
      setConsent("granted");
      banner.hidden = true;
    });
    if (rejectBtn) rejectBtn.addEventListener("click", function () {
      setConsent("denied");
      banner.hidden = true;
    });
  }

  document.querySelectorAll(".consent-reopen").forEach(function (link) {
    link.addEventListener("click", function (e) {
      e.preventDefault();
      if (banner) banner.hidden = false;
    });
  });
})();
