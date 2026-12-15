/* Command palette (Ctrl/Cmd+K): jump to a page or search problems.
 *
 * Navigation commands are always available offline; problem search uses
 * the same JSON list endpoint as the problems page (/api/problems).
 * Arrow keys move, Enter opens, Esc closes. Closes on backdrop click.
 */

const PAGES = [
  { label: 'Practice home', href: '/', hint: 'Page' },
  { label: 'Browse all problems', href: '/practice', hint: 'Page' },
];

const openButton = document.getElementById('palette-open');
const backdrop = document.getElementById('palette');
const input = document.getElementById('palette-input');
const list = document.getElementById('palette-list');

if (openButton && backdrop && input && list) {
  let items = [];
  let active = 0;
  let timer = null;

  function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, (ch) => ({
      '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
    }[ch]));
  }

  function render(groups) {
    items = [];
    let html = '';
    for (const group of groups) {
      if (!group.entries.length) continue;
      html += `<li class="palette-group">${escapeHtml(group.name)}</li>`;
      for (const entry of group.entries) {
        const index = items.length;
        items.push(entry);
        html += `<li class="palette-option${index === active ? ' is-active' : ''}" data-index="${index}">`
          + `<span class="palette-label">${escapeHtml(entry.label)}</span>`
          + `<span class="palette-hint">${escapeHtml(entry.hint || '')}</span></li>`;
      }
    }
    if (!items.length) {
      html = '<li class="palette-empty">No matches.</li>';
    }
    list.innerHTML = html;
    list.querySelectorAll('.palette-option').forEach((node) => {
      node.addEventListener('click', () => openIndex(Number(node.dataset.index)));
      node.addEventListener('mouseenter', () => {
        active = Number(node.dataset.index);
        paintActive();
      });
    });
  }

  function paintActive() {
    list.querySelectorAll('.palette-option').forEach((node) => {
      node.classList.toggle('is-active', Number(node.dataset.index) === active);
    });
  }

  function openIndex(index) {
    const entry = items[index];
    if (entry && entry.href) window.location.href = entry.href;
  }

  async function search(query) {
    active = 0;
    const pages = PAGES.filter((p) => p.label.toLowerCase().includes(query.toLowerCase()));
    let problems = [];
    if (query) {
      try {
        const response = await fetch(`/api/problems?limit=8&q=${encodeURIComponent(query)}`);
        if (response.ok) {
          const data = await response.json();
          problems = (data.problems || []).map((p) => ({
            label: p.title, href: `/p/${encodeURIComponent(p.slug)}`, hint: p.difficulty || '',
          }));
        }
      } catch { /* offline: page commands still work */ }
    }
    render([
      { name: 'Pages', entries: pages },
      { name: 'Problems', entries: problems },
    ]);
  }

  function open() {
    backdrop.hidden = false;
    input.value = '';
    search('');
    input.focus();
  }

  function close() {
    backdrop.hidden = true;
    if (openButton) openButton.focus();
  }

  openButton.addEventListener('click', open);
  backdrop.addEventListener('click', (event) => {
    if (event.target === backdrop) close();
  });
  input.addEventListener('input', () => {
    clearTimeout(timer);
    timer = setTimeout(() => search(input.value.trim()), 150);
  });
  input.addEventListener('keydown', (event) => {
    if (event.key === 'ArrowDown') {
      event.preventDefault();
      active = Math.min(active + 1, items.length - 1);
      paintActive();
    } else if (event.key === 'ArrowUp') {
      event.preventDefault();
      active = Math.max(active - 1, 0);
      paintActive();
    } else if (event.key === 'Enter') {
      event.preventDefault();
      openIndex(active);
    } else if (event.key === 'Escape') {
      close();
    }
  });
  document.addEventListener('keydown', (event) => {
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'k') {
      event.preventDefault();
      if (backdrop.hidden) open(); else close();
    }
  });
}
