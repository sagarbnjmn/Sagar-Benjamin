{
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const home = $('#home'), cases = $$('.case'), title = document.title;

// Each case study has its own address, such as #clarity.
function route(first) {
  const id = location.hash.slice(1), hit = cases.find(c => c.id === id);
  if (id === 'main') return;
  if (id === 'contact') { if (cases.every(c => c.hidden)) home.hidden = false; $('#contact').scrollIntoView(); return; }
  home.hidden = !!hit;
  cases.forEach(c => c.hidden = c !== hit);
  document.title = hit ? hit.dataset.title + ', Sagar Benjamin' : title;
  if (hit) { scrollTo({ top: 0, behavior: 'instant' }); if (!first) hit.querySelector('h1').focus({ preventScroll: true }); }
  else if (id && id !== 'home') document.getElementById(id)?.scrollIntoView();
  else if (!first) scrollTo({ top: 0, behavior: 'instant' });
}
addEventListener('hashchange', () => route(false));
route(true);

const move = (gal, dir) => {
  const items = [...gal.children], step = items[1].offsetLeft - items[0].offsetLeft;
  gal.scrollBy({ left: dir * step, behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' });
};
$$('[data-move]').forEach(b => b.addEventListener('click', () => move(document.getElementById(b.dataset.for), +b.dataset.move)));
$$('.gal').forEach(g => g.addEventListener('keydown', e => {
  if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); move(g, e.key === 'ArrowRight' ? 1 : -1); }
}));

const zoom = $('#zoom'), pic = zoom.querySelector('img');
$$('[data-full]').forEach(b => b.addEventListener('click', () => {
  pic.src = b.dataset.full; pic.alt = b.querySelector('img').alt;
  $('#zt').textContent = b.parentElement.querySelector('h3').textContent;
  zoom.showModal(); zoom.querySelector('.view').scrollTo(0, 0);
}));
$('#zx').addEventListener('click', () => zoom.close());
zoom.addEventListener('click', e => { if (e.target === zoom) zoom.close(); });

const theme = dark => {
  $('#live .spec').classList.toggle('dark', dark);
  $('#dk').setAttribute('aria-pressed', dark); $('#lt').setAttribute('aria-pressed', !dark);
};
$('#lt').addEventListener('click', () => theme(false));
$('#dk').addEventListener('click', () => theme(true));

// Resume links are ordinary downloads. Inside a claude.ai preview, which blocks those, save through the viewer.
if (window.claude?.use) claude.use('downloads').then(d => {
  if (!d) return;
  $$('a[download]').forEach(a => a.addEventListener('click', async e => {
    e.preventDefault();
    try { await d.save({ filename: a.pathname.split('/').pop(), data: await (await fetch(a.href)).blob() }); } catch {}
  }));
}).catch(() => {});
}
