(() => {
  const root = document.documentElement;
  const base = document.body.dataset.base || '';
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const load = (store, key) => { try { return window[store].getItem(key); } catch { return null; } };
  const save = (store, key, value) => { try { window[store].setItem(key, value); } catch { /* blocked */ } };

  /* theme: light, system, dark */
  const dark = matchMedia('(prefers-color-scheme: dark)');
  const applyTheme = choice => {
    root.dataset.choice = choice;
    root.dataset.theme = choice === 'system' ? (dark.matches ? 'dark' : 'light') : choice;
    $$('[data-set-theme]').forEach(b => b.setAttribute('aria-pressed', b.dataset.setTheme === choice));
  };
  applyTheme(root.dataset.choice);
  $$('[data-set-theme]').forEach(b => b.addEventListener('click', () => {
    save('localStorage', 'theme', b.dataset.setTheme); applyTheme(b.dataset.setTheme);
  }));
  dark.addEventListener('change', () => applyTheme(root.dataset.choice));

  /* sidebar: remember expanded groups and scroll position */
  let nav = {};
  try { nav = JSON.parse(load('sessionStorage', 'nav') || '{}') || {}; } catch { nav = {}; }
  const sidebar = $('.sidebar-scroll');
  $$('.nav-parent').forEach(li => {
    const button = $(':scope > .nav-row > .nav-toggle', li);
    const current = li.querySelector('[aria-current]');
    const set = open => { li.classList.toggle('open', open); button.setAttribute('aria-expanded', open); };
    if (!current && li.dataset.key in nav) set(nav[li.dataset.key]);
    button.addEventListener('click', () => {
      const open = !li.classList.contains('open'); set(open);
      nav[li.dataset.key] = open; save('sessionStorage', 'nav', JSON.stringify(nav));
    });
    if (current) { nav[li.dataset.key] = true; save('sessionStorage', 'nav', JSON.stringify(nav)); }
  });
  sidebar.scrollTop = Number(load('sessionStorage', 'nav-scroll') || 0);
  const active = $('[aria-current]', sidebar);
  if (active) {
    const a = active.getBoundingClientRect(), s = sidebar.getBoundingClientRect();
    if (a.top < s.top || a.bottom > s.bottom) sidebar.scrollTop += a.top - s.top - s.height / 2;
  }
  addEventListener('pagehide', () => save('sessionStorage', 'nav-scroll', sidebar.scrollTop));
  $('.menu-button').addEventListener('click', e => { e.stopPropagation(); document.body.classList.toggle('menu-open'); });
  document.addEventListener('click', e => {
    if (!e.target.closest('.sidebar')) document.body.classList.remove('menu-open');
  });

  /* cover: offset the image by coverY source pixels from centre */
  const cover = $('.cover img');
  if (cover) {
    const place = () => {
      const { naturalWidth: w, naturalHeight: h, clientWidth: cw, clientHeight: ch } = cover;
      if (!w) return;
      const scale = Math.max(cw / w, ch / h), spare = (h * scale - ch) / 2;
      const shift = Math.max(-spare, Math.min(spare, Number(cover.dataset.coverY) * scale));
      cover.style.objectPosition = `50% calc(50% + ${shift}px)`;
    };
    cover.complete ? place() : cover.addEventListener('load', place);
    addEventListener('resize', place);
  }

  /* tabs */
  function selectTab(button) {
    $$(':scope > button', button.parentElement).forEach(b => {
      const on = b === button;
      b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1;
      document.getElementById(b.getAttribute('aria-controls')).hidden = !on;
    });
  }
  $$('.tab-bar').forEach(bar => {
    bar.addEventListener('click', e => { const b = e.target.closest('button'); if (b) selectTab(b); });
    bar.addEventListener('keydown', e => {
      const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!step) return;
      const all = $$('button', bar), next = all[(all.indexOf(e.target) + step + all.length) % all.length];
      selectTab(next); next.focus();
    });
  });

  /* open whatever contains the linked heading */
  function reveal() {
    const target = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (!target) return;
    for (let el = target; el; el = el.parentElement) {
      if (el.tagName === 'DETAILS') el.open = true;
      if (el.classList.contains('tab-panel') && el.hidden) selectTab(document.getElementById(el.getAttribute('aria-labelledby')));
    }
    target.scrollIntoView();
  }
  addEventListener('hashchange', reveal); reveal();

  /* copy buttons */
  $$('pre.code').forEach(pre => {
    const button = Object.assign(document.createElement('button'), { type: 'button', className: 'copy', ariaLabel: 'Copy code' });
    const icon = id => $(`#icon-${id}`).content.cloneNode(true);
    button.append(icon('copy'));
    button.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText($('code', pre).textContent); } catch { return; }
      button.replaceChildren(icon('check')); setTimeout(() => button.replaceChildren(icon('copy')), 1500);
    });
    pre.append(button);
  });

  /* table search */
  $$('.table-search input').forEach(input => input.addEventListener('input', () => {
    const q = input.value.trim().toLowerCase();
    $$('tbody tr', input.closest('.table-block')).forEach(tr => { tr.hidden = !tr.textContent.toLowerCase().includes(q); });
  }));

  /* image zoom */
  $$('figure img').forEach(img => img.addEventListener('click', () => {
    const box = Object.assign(document.createElement('dialog'), { className: 'lightbox' });
    box.style.cssText = 'width:100%;height:100%;max-width:100%;max-height:100%;border:0';
    box.append(Object.assign(document.createElement('img'), { src: img.src, alt: img.alt }));
    box.addEventListener('click', () => box.close()); box.addEventListener('close', () => box.remove());
    document.body.append(box); box.showModal();
  }));

  /* table of contents highlight */
  const links = $$('.toc a');
  const headings = links.map(a => document.getElementById(decodeURIComponent(a.hash.slice(1))));
  const spy = () => {
    let current = 0;
    headings.forEach((h, i) => { if (h && h.offsetParent && h.getBoundingClientRect().top < 160) current = i; });
    if (innerHeight + scrollY >= document.body.scrollHeight - 2 && scrollY > 0) current = links.length - 1;
    links.forEach((a, i) => a.classList.toggle('active', i === current));
  };
  if (links.length) { addEventListener('scroll', spy, { passive: true }); spy(); }

  /* relative "Last updated" */
  $$('.updated time').forEach(t => {
    const seconds = (new Date(t.dateTime) - Date.now()) / 1000;
    const units = [['year', 31536000], ['month', 2592000], ['day', 86400], ['hour', 3600], ['minute', 60]];
    const [unit, size] = units.find(([, s]) => Math.abs(seconds) >= s) || units[4];
    t.textContent = new Intl.RelativeTimeFormat('en', { numeric: 'auto' }).format(Math.round(seconds / size), unit);
  });

  /* search */
  const dialog = $('.search-dialog'), input = $('input', dialog), results = $('.search-results', dialog);
  let index, selected = 0;
  const el = (tag, text, className) => Object.assign(document.createElement(tag), { textContent: text || '', className: className || '' });
  const message = text => results.replaceChildren(el('div', text, 'search-empty'));
  async function open() {
    if (!dialog.open) dialog.showModal();
    input.select();
    if (!index) {
      try {
        const response = await fetch(`${base}/_theme/search.json`);
        if (!response.ok) throw new Error(response.status);
        index = await response.json(); run();
      } catch { message('Search could not be loaded.'); }
    }
  }
  function marked(text, words) {
    const span = el('span');
    const pattern = new RegExp(`(${words.map(w => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|')})`, 'i');
    text.split(pattern).forEach((part, i) => span.append(i % 2 ? el('mark', part) : part));
    return span;
  }
  function run() {
    const words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    selected = 0;
    if (!words.length || !index) { results.replaceChildren(); return; }
    const hits = [];
    for (const page of index) {
      const title = page.title.toLowerCase(), text = page.text.toLowerCase();
      const heads = page.headings.map(h => h[0].toLowerCase());
      let score = 0;
      if (!words.every(w => {
        const s = (title.includes(w) ? 20 : 0) + (heads.some(h => h.includes(w)) ? 5 : 0) + (text.includes(w) ? 1 : 0);
        score += s; return s;
      })) continue;
      const heading = page.headings.find((h, i) => words.some(w => heads[i].includes(w)));
      hits.push({ page, score, heading });
    }
    hits.sort((a, b) => b.score - a.score);
    if (!hits.length) { message('No results found'); return; }
    results.replaceChildren(...hits.slice(0, 12).map(({ page, heading }) => {
      const a = el('a', '', 'result');
      a.href = page.url + (heading && !words.some(w => page.title.toLowerCase().includes(w)) ? `#${heading[1]}` : '');
      const at = Math.max(0, page.text.toLowerCase().indexOf(words[0]) - 50);
      a.append(el('strong', page.title), el('small', page.path), marked(page.text.slice(at, at + 140), words));
      a.addEventListener('click', () => dialog.close());
      return a;
    }));
    results.firstChild.classList.add('selected');
  }
  input.addEventListener('input', run);
  input.addEventListener('keydown', e => {
    const all = $$('.result', results);
    if (!all.length) return;
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault(); selected = (selected + (e.key === 'ArrowDown' ? 1 : -1) + all.length) % all.length;
      all.forEach((a, i) => a.classList.toggle('selected', i === selected));
      all[selected].scrollIntoView({ block: 'nearest' });
    } else if (e.key === 'Enter') { e.preventDefault(); all[selected].click(); }
  });
  $('.search-button').addEventListener('click', open);
  dialog.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
  document.addEventListener('keydown', e => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); open(); }
  });
})();
