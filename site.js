const root = document.body.dataset.root, q = document.getElementById('q'), box = document.getElementById('results');
const fold = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
q.addEventListener('input', () => {
  const f = fold(q.value.trim()), hits = f.length < 2 ? [] : INDEX.filter(([n]) => fold(n).includes(f)).slice(0, 12);
  box.replaceChildren(...hits.map(([n, u]) => Object.assign(document.createElement('a'), {href: root + u + '/', textContent: n})));
  box.hidden = !hits.length;
});
// extraits d'attaques : lecture seulement quand ils sont à l'écran
const clips = document.querySelectorAll('.moves video');
if (clips.length && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const watch = new IntersectionObserver(list => list.forEach(x => x.isIntersecting ? x.target.play().catch(() => {}) : x.target.pause()), {threshold: .4});
  clips.forEach(v => watch.observe(v));
}
// tri et filtres des tableaux d'ennemis
document.addEventListener('click', e => {
  const th = e.target.closest('th[data-sort]'), btn = e.target.closest('[data-type]');
  if (th) {
    const table = th.closest('table'), i = th.cellIndex, dir = th.dataset.dir = th.dataset.dir === '1' ? -1 : 1;
    const key = r => r.cells[i].textContent.replace(/\s/g, '').replace(',', '.');
    [...table.rows].slice(1).sort((a, b) => key(a).localeCompare(key(b), 'fr', {numeric: true}) * dir).forEach(r => r.parentNode.appendChild(r));
  }
  if (btn) {
    document.querySelectorAll('[data-type]').forEach(b => b.classList.toggle('on', b === btn));
    document.querySelectorAll('table.wiki tr').forEach((r, n) => { if (n) r.hidden = btn.dataset.type !== 'Tous' && r.cells[2].textContent !== btn.dataset.type; });
  }
});
