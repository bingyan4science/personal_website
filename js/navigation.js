(() => {
  const menu = document.querySelector('.language-menu');
  const summary = menu.querySelector('summary');
  const toggle = document.getElementById('nav-toggle');
  const burger = document.querySelector('.nav-burger');
  const nav = document.getElementById('primary-nav');
  const suggestion = document.querySelector('.language-suggestion');
  const storageKey = 'bingyan-language';

  function setNavOpen(open) {
    toggle.checked = open;
    burger.setAttribute('aria-expanded', String(open));
    if (open) menu.open = false;
  }

  toggle.addEventListener('change', () => setNavOpen(toggle.checked));
  burger.addEventListener('keydown', event => {
    if (event.key === 'Enter' || event.key === ' ') {
      event.preventDefault();
      setNavOpen(!toggle.checked);
    }
  });
  menu.addEventListener('toggle', () => {
    if (menu.open) setNavOpen(false);
  });
  function closeOutside(event) {
    if (!menu.contains(event.target)) menu.open = false;
    if (!burger.contains(event.target) && event.target !== toggle && !nav.contains(event.target)) {
      setNavOpen(false);
    }
  }
  document.addEventListener('click', closeOutside);
  document.addEventListener('focusin', closeOutside);
  nav.addEventListener('click', () => setNavOpen(false));
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    if (menu.open) {
      menu.open = false;
      summary.focus();
    } else if (toggle.checked) {
      setNavOpen(false);
      burger.focus();
    }
  });

  function remember(language) {
    try {
      localStorage.setItem(storageKey, language);
    } catch {
      // The language links also work when browser storage is disabled.
    }
  }

  document.querySelectorAll('.language-menu a, .language-suggestion a').forEach(link => {
    link.addEventListener('click', () => {
      remember(link.lang);
      menu.open = false;
    });
  });

  // Only suggest Chinese on the English homepage. Each URL keeps its language.
  if (!suggestion) return;
  const preferences = navigator.languages?.length ? navigator.languages : [navigator.language];
  const preferred = preferences.find(language => /^(en|zh)(-|$)/i.test(language));
  let suggestChinese = /^zh/i.test(preferred);
  try {
    const saved = localStorage.getItem(storageKey);
    if (saved) suggestChinese = saved === 'zh-Hans';
  } catch {
    // Use the browser's language preferences.
  }
  suggestion.hidden = !suggestChinese;
  suggestion.querySelector('button').addEventListener('click', () => {
    remember('en');
    suggestion.hidden = true;
    summary.focus();
  });
})();
