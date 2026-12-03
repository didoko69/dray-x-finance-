// Terra Luna — phone-app scenes (a crypto price app on a giant phone). Generic, no real logos.
function tlPhone(up, label, sub) {
  const c = up ? '#3ad07a' : '#ff4a3a';
  let s = `<rect x="140" y="90" width="620" height="900" rx="60" fill="#111" stroke="${INK}" stroke-width="10"/><rect x="175" y="150" width="550" height="780" rx="20" fill="#0b1020"/>`;
  s += `<rect x="390" y="110" width="120" height="16" rx="8" fill="#333"/>`;
  s += T(450, 240, 54, label, '#e8ecf4', 900) + T(450, 300, 34, sub, c, 900);
  for (let i = 0; i < 6; i++) s += `<path d="M195 ${380 + i * 90} H705" stroke="#1d2640" stroke-width="3"/>`;
  const pts = up ? [[200, 820], [280, 780], [360, 790], [440, 700], [520, 640], [600, 600], [700, 470]]
                 : [[200, 470], [280, 480], [360, 520], [440, 600], [520, 720], [600, 800], [700, 870]];
  s += `<path d="M${pts.map(p => p.join(' ')).join(' L')}" stroke="${c}" stroke-width="12" fill="none" stroke-linejoin="round"/>`;
  return s;
}
ENV.phonecrash = L => `<rect width="1920" height="1080" fill="#1a1420"/>` + Array.from({ length: 40 }, (_, i) => `<circle cx="${(i * 397) % 1920}" cy="${(i * 211) % 1080}" r="${2 + (i % 4)}" fill="#ff4a3a" opacity=".25"/>`).join('') + tlPhone(0, 'UST', '▼ BELOW $1');
ENV.phoneup = L => `<rect width="1920" height="1080" fill="#14202a"/>` + Array.from({ length: 40 }, (_, i) => `<circle cx="${(i * 397) % 1920}" cy="${(i * 211) % 1080}" r="${2 + (i % 4)}" fill="#3ad07a" opacity=".2"/>`).join('') + tlPhone(1, 'SAVINGS', '~20% A YEAR');
ENV.lunanight = L => `<rect width="1920" height="1080" fill="#0d1226"/>` + Array.from({ length: 70 }, (_, i) => `<circle cx="${(i * 389) % 1920}" cy="${(i * 173) % 700}" r="${1 + (i % 3)}" fill="#fff" opacity=".7"/>`).join('')
  + `<circle cx="1500" cy="260" r="170" fill="#e8d9a0" stroke="${INK}" stroke-width="8"/><circle cx="1440" cy="220" r="30" fill="#cdbd80"/><circle cx="1560" cy="320" r="40" fill="#cdbd80"/><circle cx="1530" cy="190" r="18" fill="#cdbd80"/>`
  + `<path d="M1380 150 L1470 260 L1420 330 L1520 420" stroke="${INK}" stroke-width="8" fill="none"/>`
  + `<rect y="880" width="1920" height="200" fill="#1c1c28"/><path d="M0 880 H1920" stroke="${INK}" stroke-width="7"/>`;
