/* Theme choice: System / Light / Dark.
 *
 * Stored under `ducky-theme` ('system' | 'light' | 'dark'; the older
 * 'light'/'dark' values still work). "System" removes the data-theme
 * attribute so the CSS media query governs; an explicit choice sets it,
 * and tokens.css gives that choice real variables (not just
 * `color-scheme`), so it wins over the OS setting. The editor follows
 * the resolved theme via the `ducky:theme` event.
 *
 * Two controls may exist: the segmented radios (name="appearance") on
 * base-layout pages, and a legacy toggle button (#theme-toggle) on the
 * problem page. Both drive the same state.
 */

const KEY = 'ducky-theme';
const root = document.documentElement;

function systemTheme() {
  return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
}

function stored() {
  try { return localStorage.getItem(KEY); } catch { return null; }
}

function choice() {
  const value = stored();
  return (value === 'light' || value === 'dark' || value === 'system') ? value : 'system';
}

function resolved() {
  const current = choice();
  return current === 'system' ? systemTheme() : current;
}

function apply() {
  const selected = choice();
  const theme = selected === 'system' ? systemTheme() : selected;
  if (selected === 'system') {
    delete root.dataset.theme;
  } else {
    root.dataset.theme = selected;
  }
  document.querySelectorAll('input[name="appearance"]').forEach((input) => {
    input.checked = input.value === selected;
  });
  const button = document.getElementById('theme-toggle');
  if (button) {
    button.setAttribute('aria-pressed', String(theme === 'dark'));
  }
  // Let the editor module re-theme if it has mounted.
  window.dispatchEvent(new CustomEvent('ducky:theme', { detail: { theme, choice: selected } }));
}

function persist(value) {
  try { localStorage.setItem(KEY, value); } catch { /* private mode */ }
}

apply();

document.querySelectorAll('input[name="appearance"]').forEach((input) => {
  input.addEventListener('change', () => {
    if (input.checked) {
      persist(input.value);
      apply();
    }
  });
});

const button = document.getElementById('theme-toggle');
if (button) {
  button.addEventListener('click', () => {
    persist(resolved() === 'dark' ? 'light' : 'dark');
    apply();
  });
}

window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => {
  if (choice() === 'system') apply();
});
