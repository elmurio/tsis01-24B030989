/* Language switching, mobile menu and reveal animation.
   Dictionaries are defined in js/i18n/{kk,ru,en}.js as window.I18N[code]. */
(function () {
  "use strict";

  var SUPPORTED = ["kk", "ru", "en"];
  var DEFAULT_LANG = "en";
  var STORAGE_KEY = "lang";

  var root = document.documentElement;
  root.classList.add("js");

  /* ---------- Storage (may be unavailable, e.g. in private mode) ---------- */
  function readSavedLanguage() {
    try {
      return window.localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function saveLanguage(code) {
    try {
      window.localStorage.setItem(STORAGE_KEY, code);
    } catch (e) {
      /* Switching still works; the choice is just not remembered. */
    }
  }

  /* ---------- Language detection (FR-03) ---------- */
  function detectLanguage() {
    var saved = readSavedLanguage();
    if (saved && SUPPORTED.indexOf(saved) !== -1) {
      return saved;
    }
    var preferred = navigator.languages && navigator.languages.length
      ? navigator.languages
      : [navigator.language || ""];
    for (var i = 0; i < preferred.length; i++) {
      var code = String(preferred[i]).toLowerCase().slice(0, 2);
      if (code === "kk" || code === "ru") {
        return code;
      }
    }
    return DEFAULT_LANG;
  }

  /* ---------- Translation (FR-02, FR-12) ---------- */
  function lookup(dict, key) {
    if (dict && Object.prototype.hasOwnProperty.call(dict, key)) {
      return dict[key];
    }
    var fallback = window.I18N && window.I18N[DEFAULT_LANG];
    if (fallback && Object.prototype.hasOwnProperty.call(fallback, key)) {
      console.warn("[i18n] missing key '" + key + "', using English");
      return fallback[key];
    }
    console.warn("[i18n] unknown key '" + key + "'");
    return null;
  }

  function applyTranslations(dict) {
    var nodes = document.querySelectorAll("[data-i18n]");
    for (var i = 0; i < nodes.length; i++) {
      var text = lookup(dict, nodes[i].getAttribute("data-i18n"));
      if (text !== null) {
        nodes[i].textContent = text;
      }
    }

    var attrNodes = document.querySelectorAll("[data-i18n-attr]");
    for (var j = 0; j < attrNodes.length; j++) {
      var pairs = attrNodes[j].getAttribute("data-i18n-attr").split(";");
      for (var k = 0; k < pairs.length; k++) {
        var parts = pairs[k].split(":");
        if (parts.length === 2) {
          var value = lookup(dict, parts[1].trim());
          if (value !== null) {
            attrNodes[j].setAttribute(parts[0].trim(), value);
          }
        }
      }
    }

    var title = lookup(dict, "meta.title");
    if (title !== null) {
      document.title = title;
    }
    var description = document.querySelector('meta[name="description"]');
    var descText = lookup(dict, "meta.description");
    if (description && descText !== null) {
      description.setAttribute("content", descText);
    }
  }

  function setLanguage(code, persist) {
    if (SUPPORTED.indexOf(code) === -1 || !window.I18N || !window.I18N[code]) {
      code = DEFAULT_LANG;
    }
    applyTranslations(window.I18N[code]);
    root.setAttribute("lang", code);

    var buttons = document.querySelectorAll("[data-lang]");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].setAttribute("aria-pressed", String(buttons[i].getAttribute("data-lang") === code));
    }
    updateMenuLabel();
    if (persist) {
      saveLanguage(code);
    }
  }

  /* ---------- Mobile menu (FR-11, AC-13) ---------- */
  var menuButton = document.querySelector('[data-testid="menu"]');
  var navPanel = document.getElementById("site-nav");

  function isMenuOpen() {
    return menuButton && menuButton.getAttribute("aria-expanded") === "true";
  }

  function updateMenuLabel() {
    if (!menuButton) {
      return;
    }
    var dict = window.I18N && window.I18N[root.getAttribute("lang")];
    var label = lookup(dict, isMenuOpen() ? "menu.close" : "menu.open");
    if (label !== null) {
      menuButton.setAttribute("aria-label", label);
    }
  }

  function setMenu(open) {
    if (!menuButton || !navPanel) {
      return;
    }
    menuButton.setAttribute("aria-expanded", String(open));
    navPanel.classList.toggle("is-open", open);
    updateMenuLabel();
  }

  if (menuButton && navPanel) {
    menuButton.addEventListener("click", function () {
      setMenu(!isMenuOpen());
    });

    navPanel.addEventListener("click", function (event) {
      if (event.target.closest && event.target.closest(".site-nav a")) {
        setMenu(false);
      }
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && isMenuOpen()) {
        setMenu(false);
        menuButton.focus();
      }
    });
  }

  /* ---------- Language buttons (FR-01) ---------- */
  var langButtons = document.querySelectorAll("[data-lang]");
  for (var b = 0; b < langButtons.length; b++) {
    langButtons[b].addEventListener("click", function (event) {
      setLanguage(event.currentTarget.getAttribute("data-lang"), true);
    });
  }

  /* ---------- Reveal sections on scroll (FR-13) ---------- */
  function setupReveal() {
    var sections = document.querySelectorAll("[data-section]");
    var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduceMotion || !("IntersectionObserver" in window)) {
      return;
    }
    var observer = new IntersectionObserver(function (entries) {
      for (var i = 0; i < entries.length; i++) {
        if (entries[i].isIntersecting) {
          entries[i].target.classList.add("is-visible");
          observer.unobserve(entries[i].target);
        }
      }
    }, { rootMargin: "0px 0px -10% 0px", threshold: 0.05 });

    for (var s = 0; s < sections.length; s++) {
      sections[s].classList.add("reveal");
      observer.observe(sections[s]);
    }
  }

  setLanguage(detectLanguage(), false);
  setupReveal();
})();
