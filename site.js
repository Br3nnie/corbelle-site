const menuButton = document.querySelector('.mb'), menu = document.getElementById('menu');
const setMenu = open => { menu.classList.toggle('open', open); menuButton.setAttribute('aria-expanded', open); menuButton.textContent = open ? 'Close' : 'Menu'; };
menuButton.addEventListener('click', () => setMenu(!menu.classList.contains('open')));
menu.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && menu.classList.contains('open')) { setMenu(false); menuButton.focus(); } });

// Homepage motion button
const motion = document.querySelector('.pz');
if (motion) {
  motion.hidden = false;
  motion.addEventListener('click', () => {
    const held = motion.closest('.hero').classList.toggle('hold');
    document.querySelector('.mq').classList.toggle('hold', held);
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
