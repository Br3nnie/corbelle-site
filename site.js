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

// The CFO Test. 46 working weeks, 20% employer costs, 1,725 working hours a year. Passes if it pays back within 12 months.
const people = document.getElementById('people');
if (people) {
  const $ = id => document.getElementById(id);
  const gbp = n => '£' + Math.round(n).toLocaleString('en-GB');
  const AIMS = {
    revenue: ['increase revenue', 'Extra revenue a year'],
    cost: ['cut cost', ''],
    margin: ['protect margin', 'Margin you’d lose a year'],
    risk: ['reduce risk', 'What that risk could cost you a year']
  };
  const NOTES = {
    revenue: 'Payback uses the profit on that revenue, because extra sales have costs too.',
    cost: 'Wages are based on 46 weeks a year, plus 20% for employer costs.',
    margin: 'Use the profit you’d keep, before tax.',
    risk: 'Use what it would cost if it happened, times how likely it is in a year.'
  };
  const update = () => {
    const aim = document.querySelector('[name=aim]:checked').value;
    document.querySelectorAll('.f-cost').forEach(e => { e.hidden = aim !== 'cost'; });
    document.querySelectorAll('.f-value').forEach(e => { e.hidden = aim === 'cost'; });
    document.querySelectorAll('.f-revenue').forEach(e => { e.hidden = aim !== 'revenue'; });
    if (aim !== 'cost') document.querySelector('[for=value]').textContent = AIMS[aim][1];
    const v = id => +$(id).value;
    ['people', 'hours'].forEach(id => { $('o-' + id).textContent = v(id); });
    ['salary', 'value', 'spend'].forEach(id => { $('o-' + id).textContent = gbp(v(id)); });
    ['gone', 'keep'].forEach(id => { $('o-' + id).textContent = v(id) + '%'; });
    const wages = v('people') * v('hours') * 46 * (v('salary') * 1.2 / 1725) * v('gone') / 100;
    const worth = aim === 'cost' ? Math.max(100, Math.round(wages / 100) * 100) : v('value');
    const back = aim === 'revenue' ? worth * v('keep') / 100 : worth;
    const months = Math.ceil(v('spend') * 12 / back);
    const pass = months <= 12;
    const time = months > 60 ? 'take more than 5 years to pay for itself' : 'pay for itself in ' + months + (months === 1 ? ' month' : ' months');
    $('line').textContent = '“This matters because it will ' + AIMS[aim][0] + ' by roughly ' + gbp(worth) + ' a year, and ' + time + '.”';
    $('verdict').textContent = pass ? 'Passes the CFO Test.' : 'Don’t spend it yet.';
    $('answer').classList.toggle('pass', pass);
    $('how').textContent = 'To pass, it has to pay for itself within 12 months. ' + NOTES[aim];
  };
  $('calculator').addEventListener('input', update);
  update();
}
