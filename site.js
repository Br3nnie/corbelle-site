const bar = document.querySelector('.nv'), menuButton = document.querySelector('.mb'), menu = document.getElementById('menu');
const drop = document.querySelector('.dd'), dropButton = document.querySelector('.db');
const setDrop = open => { drop.classList.toggle('open', open); dropButton.setAttribute('aria-expanded', open); };
const setMenu = open => {
  menu.classList.toggle('open', open);
  document.documentElement.classList.toggle('lock', open);
  menuButton.setAttribute('aria-expanded', open);
  menuButton.setAttribute('aria-label', open ? 'Close menu' : 'Menu');
};
menuButton.addEventListener('click', () => setMenu(!menu.classList.contains('open')));
menu.addEventListener('click', e => { if (e.target.closest('a')) { setMenu(false); setDrop(false); } });

// "What we do" opens on hover with a mouse, and on click, tap or keyboard everywhere
let hoverOpened = 0;
drop.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') { setDrop(true); hoverOpened = Date.now(); } });
drop.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') setDrop(false); });
dropButton.addEventListener('click', () => { if (Date.now() - hoverOpened > 500) setDrop(!drop.classList.contains('open')); });
drop.addEventListener('focusout', e => { if (!drop.contains(e.relatedTarget)) setDrop(false); });
document.addEventListener('click', e => { if (!drop.contains(e.target)) setDrop(false); });
document.addEventListener('keydown', e => {
  if (e.key !== 'Escape') return;
  if (drop.classList.contains('open')) { setDrop(false); dropButton.focus(); }
  if (menu.classList.contains('open')) { setMenu(false); menuButton.focus(); }
});

// The bar tucks away as you read down and comes back when you scroll up
let lastY = scrollY;
addEventListener('scroll', () => {
  const y = Math.max(0, scrollY);
  if (Math.abs(y - lastY) < 6) return;
  bar.classList.toggle('up', y > lastY && y > 160 && !menu.classList.contains('open') && !drop.classList.contains('open'));
  lastY = y;
}, { passive: true });

// Homepage motion button
const motion = document.querySelector('.pz');
if (motion) {
  motion.hidden = false;
  motion.addEventListener('click', () => {
    const held = motion.closest('.hero').classList.toggle('hold');
    motion.textContent = held ? 'Play motion' : 'Pause motion';
  });
}

// Homepage calculator. 46 working weeks, 20% employer costs, 1,725 working hours a year.
const people = document.getElementById('people');
if (people) {
  const $ = id => document.getElementById(id);
  const gbp = n => '£' + Math.round(n).toLocaleString('en-GB');
  const update = () => {
    const p = +$('people').value, h = +$('hours').value, s = +$('salary').value;
    $('o-people').textContent = p; $('o-hours').textContent = h; $('o-salary').textContent = gbp(s);
    $('total').textContent = gbp(Math.round(p * h * 46 * (s * 1.2 / 1725) / 100) * 100);
  };
  ['people', 'hours', 'salary'].forEach(id => $(id).addEventListener('input', update));
  update();
}
