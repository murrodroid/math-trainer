// Run in the document head so the first paint uses the saved palette.
(() => {
  const root = document.documentElement;
  const key = 'math-trainer.theme';
  const system = matchMedia('(prefers-color-scheme: dark)');
  let preference;
  try { preference = localStorage.getItem(key); } catch { /* Storage may be disabled. */ }

  function apply() {
    const dark = preference ? preference === 'dark' : system.matches;
    root.dataset.theme = dark ? 'dark' : 'light';
    window.Quasar?.Dark.set(dark);
    for (const button of document.querySelectorAll('theme-switch button')) {
      button.setAttribute('aria-checked', String(dark));
    }
  }

  function choose(dark) {
    preference = dark ? 'dark' : 'light';
    try { localStorage.setItem(key, preference); } catch { /* Keep this page usable. */ }
    apply();
  }

  apply();
  document.addEventListener('DOMContentLoaded', apply);
  system.addEventListener('change', apply);
  window.addEventListener('storage', event => {
    if (event.key === key || event.key === null) {
      preference = event.newValue;
      apply();
    }
  });

  // Exercise navigation can replace the whole header. Wire each new switch locally.
  customElements.define('theme-switch', class extends HTMLElement {
    connectedCallback() {
      this.innerHTML = `
        <button type="button" role="switch" aria-label="Dark mode" title="Dark mode">
          <span class="theme-track" aria-hidden="true">
            <span class="theme-thumb">
              <svg viewBox="0 0 24 24" fill="currentColor">
                <mask id="moon-cutout">
                  <rect width="24" height="24" fill="white"/>
                  <circle class="eclipse" cx="16" cy="8" r="8" fill="black"/>
                </mask>
                <path class="rays" d="M12 1v2.5 M12 20.5V23 M1 12h2.5 M20.5 12H23
                  M4.2 4.2 6 6 M18 18l1.8 1.8 M4.2 19.8 6 18 M18 6l1.8-1.8"
                  stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/>
                <circle class="disc" cx="12" cy="12" r="9.5" mask="url(#moon-cutout)"/>
              </svg>
            </span>
          </span>
        </button>`;
      const button = this.querySelector('button');
      const isDark = () => root.dataset.theme === 'dark';
      button.setAttribute('aria-checked', String(isDark()));
      let drag = null;
      let ignoreClick = false;

      button.onclick = event => {
        if (!ignoreClick || event.detail === 0) choose(!isDark());
        ignoreClick = false;
      };
      button.onkeydown = event => {
        if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
          event.preventDefault();
          choose(event.key === 'ArrowRight');
        }
      };
      button.onpointerdown = event => {
        if (!event.isPrimary || event.button !== 0) return;
        ignoreClick = false;
        const travel = parseFloat(getComputedStyle(button).getPropertyValue('--travel'));
        drag = {id: event.pointerId, x: event.clientX, start: Number(isDark()), travel};
        button.setPointerCapture(event.pointerId);
      };
      button.onpointermove = event => {
        if (drag?.id !== event.pointerId) return;
        const distance = event.clientX - drag.x;
        if (!ignoreClick && Math.abs(distance) < 4) return;
        ignoreClick = true;
        drag.value = Math.max(0, Math.min(1, drag.start + distance / drag.travel));
        button.style.setProperty('--phase', drag.value);
        button.classList.add('sliding');
      };
      function finish(event) {
        if (drag?.id !== event.pointerId) return;
        if (event.type === 'pointerup' && ignoreClick) choose(drag.value >= 0.5);
        drag = null;
        button.classList.remove('sliding');
        button.style.removeProperty('--phase');
      }
      button.onpointerup = button.onpointercancel = button.onlostpointercapture = finish;
    }
  });
})();
