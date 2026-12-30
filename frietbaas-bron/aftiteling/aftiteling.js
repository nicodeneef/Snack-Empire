// Aftiteling van "Van Zakgeld tot Frietbaas". Los bestand, wordt pas geladen als het nodig is.
// Gebruik: startAftiteling({ naam, av, avKop, kraam:{ naam, k }, klaar })
(() => {
const P = __POPPEN__, IMG = __HOOFDEN__, LV = __LEVELS__;
const VOLGORDE = [
  ['karin', 'Van € 7,50 zakgeld naar een eigen kraam. En nu je kamer nog.'],
  ['leon', 'De koelkast mag je houden. Met deuk.'],
  ['herman', 'Jullie sparen toch nog wel, hè?'],
  ['willeke', 'Tegen zo’n einde kun je je niet verzekeren.'],
  ['ben', 'Ik heb deze aftiteling gecontroleerd. Hij is veilig.'],
  ['daan', 'De kaartjes hangen goed. Denk ik.'],
  ['samira', 'Het is al laat. Moet jij niet naar huis?'],
  ['hector', 'Neem een nummertje voor de uitgang.'],
  ['jerryzuil', 'Heb je hem al uit en aan gezet?'],
  ['balv', 'Mogguh. Of nou ja… welterusten.'],
  ['fenna', 'Dit komt op de voorpagina!'],
  ['tosca', 'Ik ben níét Naomi. Dat is mijn zus.'],
  ['willem', 'Ik heb geen vuiltje in mijn oog. Het is de ui.'],
  ['nadja', 'Zullen we morgen een ijskar beginnen?'],
  ['cees', 'Ik was wél de goedkoopste.'],
  ['neef', 'Je begon als klant. Nu ben je de baas. Ik ben trots op je.'] ];
const ROL = [
  ['lv', 1, 'Level 1 · Klant met zakgeld'], ['Zakgeld betaald door', 'Karin'], ['Frietjes gepikt door', 'Nadja'], ['Koptelefoons verkocht door', 'Leon'], ['Kraam van Cees gecontroleerd door', 'Ben'],
  ['lv', 2, 'Level 2 · Sparen voor je kraam'], ['Spaargeld bewaard door', 'Herman'], ['Fietsen verzekerd door', 'Willeke'],
  ['lv', 3, 'Level 3 · Bijbaantje bij Cees'], ['Contract op een servet', 'Cees'], ['Bedtijd bewaakt door', 'Samira'], ['Wachtrij verzorgd door', 'Hector'], ['Storingen verzorgd door', 'Jerry'],
  ['lv', 4, 'Level 4 · Je eigen kraam'], ['Patat gebakken door', 'Opa Willem'], ['Aardappels toegezongen door', 'Boer Balluf'], ['Laatste nieuws', 'Fenna'],
  ['lv', 5, 'Level 5 · Handelen en concurreren'], ['Cola gestapeld door', 'Tosca<small>(niet Naomi)</small>'], ['Koelkast uitgeleend door', 'Leon'], ['Kaartjes opgehangen door', 'Daan'], ['Duiven geverfd door', 'Cees'], ['Moeilijke woorden uitgelegd door', 'Meneer De Neef'],
  ['klein', 'Alle patat in dit spel is echt opgegeten.'], ['klein', 'Er is geen duif gewond geraakt. Eentje is nu wel oranje.'], ['klein', 'De eenden hebben Cees vergeven.'] ];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;' }[c]));
const mix = (c, f) => '#' + [1, 3, 5].map(i => { const v = parseInt(c.slice(i, i + 2), 16); return Math.round(Math.max(0, Math.min(255, f < 1 ? v * f : v + (255 - v) * (f - 1)))).toString(16).padStart(2, '0'); }).join('');
const lijf = k => P[k].svg.replace(/@@(\w+)@@/g, (_, x) => 'data:image/webp;base64,' + IMG[x]);
const pop = (k, inh) => `<svg viewBox="0 0 800 1120" class="af-svg" aria-hidden="true"><ellipse cx="400" cy="1078" rx="250" ry="22" fill="#000" opacity=".3"/><g class="af-lijf">${inh || lijf(k)}</g></svg>`;
function speler(o){
  const a = o.av, h = { S:a.shirt, S1:mix(a.shirt, .72), S2:mix(a.shirt, .8), S3:mix(a.shirt, 1.18), H:a.skin, H1:mix(a.skin, .75), H2:mix(a.skin, .72) };
  const kop = `<g class="hf"><g transform="translate(100 14) scale(1.5)">${o.avKop(a)}</g></g>`;
  return P.speler.svg.replace(/\{(S\d?|H\d?)\}/g, (_, x) => h[x]).replace('@@HOOFD@@', kop);
}
const CSS = `#af{position:fixed;inset:0;z-index:90;overflow:hidden;background:#131c3d;color:#fff;font-family:"Lilita One",sans-serif;cursor:pointer;user-select:none;-webkit-user-select:none}
#af .af-bg{position:absolute;inset:0;width:100%;height:100%}#af .af-lamp{opacity:.12;transition:opacity .5s}#af.aan .af-lamp{opacity:1}
#af .af-laag{position:absolute;inset:0;transition:background .8s}#af .af-laag.donker{background:rgba(9,13,32,.72)}
#af .af-svg{display:block;width:100%;height:100%;overflow:visible}
#af .af-pop{position:absolute;left:7vw;bottom:3vh;height:min(80vh,58vw);aspect-ratio:800/1120;transform-origin:50% 100%}
#af .hf{transform-box:view-box;transform-origin:400px 520px;animation:afwieg 2.6s ease-in-out infinite}
@keyframes afwieg{0%,100%{transform:rotate(-1.6deg)}50%{transform:rotate(1.6deg)}}
#af .af-txt{position:absolute;left:50vw;right:5vw;top:50%;transform:translateY(-50%)}
#af .af-naam{display:inline-block;background:#ffd23f;color:#14301f;border:5px solid #14301f;transform-origin:0 100%;font-size:clamp(26px,3.9vw,68px);line-height:1.1;padding:.18em .55em;border-radius:.3em;margin-bottom:.35em}
#af .af-quote{background:#fff;color:#14301f;border:6px solid #14301f;border-radius:26px;padding:.5em .65em;font-size:clamp(24px,3.7vw,66px);line-height:1.16;text-wrap:balance}
#af .af-midden{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:5vw;gap:.2em}
#af .af-groot{font-size:clamp(34px,6.4vw,110px);line-height:1.05;color:#ffd23f;text-shadow:0 .06em 0 #7a1016}#af .af-mid{font-size:clamp(20px,2.8vw,46px)}
#af .af-rol{position:absolute;left:0;right:0;top:0;text-align:center;padding:0 5vw}
#af .af-rol div{margin:0 0 clamp(30px,6.5vh,70px)}#af .af-rol i{display:block;font:800 clamp(17px,1.9vw,30px) Nunito,sans-serif;color:#dfe6ff}#af .af-rol b{display:block;font-weight:400;font-size:clamp(42px,6.6vw,116px);line-height:1.08;color:#ffd23f;text-shadow:0 .055em 0 #b3141c,0 .11em .12em rgba(0,0,0,.45);overflow-wrap:anywhere}#af .af-rol b small{display:block;font-size:.45em;color:#fff;text-shadow:none}
#af .af-rol .lv{display:inline-block;background:#fff;color:#14301f;padding:10px 10px 8px;border-radius:6px;font-size:clamp(17px,1.7vw,26px);transform:rotate(-2deg);box-shadow:0 10px 24px rgba(0,0,0,.4);margin:3vh 0 6vh;width:min(76vw,430px);box-sizing:border-box}#af .af-rol .lv.r{transform:rotate(2deg)}#af .af-rol .lv img{display:block;width:100%;margin-bottom:6px}#af .af-rol .blok{margin:0}
#af .af-rol .klein{font:800 clamp(16px,1.6vw,24px) Nunito,sans-serif;color:#c9d4f5}
#af .af-foto{position:absolute;left:50%;top:47%;width:min(94vw,calc((94vh - 170px)*1.8));transform:translate(-50%,-50%);transition:transform .5s}
#af .af-foto>svg{display:block;width:100%;height:auto;border-radius:6px}
#af .af-foto figcaption{visibility:hidden;color:#14301f;text-align:center;padding:.35em .3em .1em;font-size:clamp(17px,2vw,32px);line-height:1.1}#af .af-foto figcaption b{display:block;font-weight:400;color:#d81820;font-size:1.75em;overflow-wrap:anywhere}
#af .af-foto.klik{background:#fff;padding:12px 12px 8px;border-radius:8px;box-shadow:0 18px 50px rgba(0,0,0,.55);transform:translate(-50%,-50%) rotate(-1deg);box-sizing:border-box}#af .af-foto.klik figcaption{visibility:visible}
#af .af-flits{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none}
#af .af-knop{font:400 clamp(16px,1.4vw,22px) "Lilita One",sans-serif;background:#14301f;color:#fff;border:3px solid #fff;border-radius:14px;padding:.5em 1em;cursor:pointer;min-height:44px}#af .af-knop:focus-visible{outline:4px solid #ffd23f;outline-offset:2px}
#af .af-boven{position:absolute;right:max(14px,env(safe-area-inset-right));top:max(14px,env(safe-area-inset-top));z-index:7;display:flex;gap:10px}#af .af-muz[aria-pressed=true]{background:#ffd23f;color:#14301f;border-color:#14301f}
#af .af-rij{position:absolute;left:0;right:0;bottom:max(12px,env(safe-area-inset-bottom));display:flex;gap:12px;justify-content:center;align-items:center;z-index:6}
#af .af-hint{position:absolute;left:0;right:0;bottom:10px;text-align:center;font:800 15px Nunito,sans-serif;color:#dfe6ff;opacity:.85;pointer-events:none}
#af .af-loopduif{position:absolute;bottom:62px;left:0;width:clamp(50px,6vw,96px);z-index:5;pointer-events:none}
@media (max-aspect-ratio:1/1){#af .af-pop{left:50%;margin-left:calc(min(58vh,118vw)*-.357);height:min(58vh,118vw);bottom:6vh}#af .af-txt{left:5vw;right:5vw;top:76px;transform:none;text-align:center}#af .af-naam{font-size:30px;border-width:4px}#af .af-quote{font-size:clamp(21px,6.4vw,40px);border-width:4px;border-radius:18px}#af .af-foto{width:min(94vw,calc((92vh - 190px)*.66));top:46%}}
#af .zwaai{transform-box:view-box;transform-origin:648px 612px;animation:afzwaai .7s ease-in-out infinite alternate}
@keyframes afzwaai{from{transform:rotate(-16deg)}to{transform:rotate(14deg)}}#af .klik .zwaai{animation:none}
@media (prefers-reduced-motion:reduce){#af .hf,#af .zwaai{animation:none}}`;
function lucht(){
  let s = 7; const r = () => (s = s * 16807 % 2147483647) / 2147483647;
  const ster = Array.from({ length:80 }, () => `<circle cx="${(r() * 1600).toFixed()}" cy="${(r() * 470).toFixed()}" r="${(1 + r() * 1.8).toFixed(1)}" fill="#fff" opacity="${(.35 + r() * .6).toFixed(2)}"/>`).join('');
  const K = ['#ffd23f', '#ff7043', '#7bd88f', '#6ec6ff'];
  let l = ''; for (let i = 0; i < 24; i++){ const x = 34 + i * 66.6, y = 40 + 62 * Math.sin((x % 533) / 533 * Math.PI) + 12; l += `<g class="af-lamp" style="transition-delay:${i * 70}ms"><circle cx="${x}" cy="${y}" r="26" fill="${K[i % 4]}" opacity=".2"/><circle cx="${x}" cy="${y}" r="10" fill="${K[i % 4]}"/></g>`; }
  const draad = [0, 1, 2].map(i => `<path d="M${i * 533} 40 Q${i * 533 + 267} 164 ${i * 533 + 533} 40" fill="none" stroke="#0a1020" stroke-width="4"/>`).join('');
  let ramen = ''; for (let y = 0; y < 2; y++) for (let x = 0; x < 12; x++) ramen += `<rect x="${250 + x * 94}" y="${420 + y * 74}" width="58" height="44" fill="${(x * 5 + y * 3) % 7 === 0 ? '#ffd98a' : '#26335f'}"/>`;
  return `<svg class="af-bg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="afl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#111936"/><stop offset="1" stop-color="#3a4a86"/></linearGradient></defs><rect width="1600" height="900" fill="url(#afl)"/>${ster}<circle cx="1330" cy="215" r="46" fill="#fdf3d0"/><circle cx="1350" cy="203" r="40" fill="#1d2750"/>
    <rect x="210" y="390" width="1180" height="200" fill="#1a2447"/><rect x="190" y="376" width="1220" height="18" fill="#141c39"/>${ramen}<rect x="0" y="470" width="190" height="120" fill="#16243a"/><rect x="1410" y="450" width="190" height="140" fill="#16243a"/>
    <rect y="588" width="1600" height="312" fill="#474b61"/>${Array.from({ length:5 }, (_, i) => `<path d="M0 ${620 + i * 62} H1600" stroke="#3c4055" stroke-width="4"/>`).join('')}${Array.from({ length:15 }, (_, i) => `<path d="M${800 + (i - 7) * 110} 588 L${800 + (i - 7) * 230} 900" stroke="#3c4055" stroke-width="4"/>`).join('')}${draad}${l}</svg>`;
}
function kraam(o, x, y, b){
  const k = o.kraam.k, n = 9, w = b / n, d = '#14301f', nm = esc(o.kraam.naam), hs = Math.min(b * .092, b * 1.5 / Math.max(10, o.kraam.naam.length));
  return `<g transform="translate(${x} ${y})"><rect x="${b * .05}" y="150" width="${b * .9}" height="420" fill="#5a331b"/><rect x="${b * .05}" y="150" width="22" height="430" fill="#7a4825"/><rect x="${b * .95 - 22}" y="150" width="22" height="430" fill="#7a4825"/>
    <rect x="${b * .06}" y="0" width="${b * .88}" height="96" rx="8" fill="${d}" stroke="#7a4825" stroke-width="8"/><text x="${b / 2}" y="${48 + hs * .35}" font-family="Lilita One" font-size="${hs}" fill="#ffd23f" text-anchor="middle">${nm}</text>
    ${Array.from({ length:n }, (_, i) => `<path d="M${i * w} 104 H${(i + 1) * w} V170 a${w / 2} 22 0 0 1 ${-w} 0Z" fill="${i % 2 ? '#fbe7bd' : k}" stroke="${d}" stroke-width="4"/>`).join('')}</g>`;
}
function groep(o, staand){
  const ks = VOLGORDE.map(x => x[0]), z = (k, x, y, s, i, inh) => `<g class="af-g" data-i="${i}" transform="translate(${x - 400 * s} ${y - 1080 * s}) scale(${s})"><g>${inh || lijf(k)}</g></g>`;
  const A = ['balv', 'herman', 'ben', 'jerryzuil', 'daan', 'hector', 'willeke', 'leon'], V = ['samira', 'tosca', 'fenna', 'nadja', 'neef', 'willem', 'karin', 'cees'];
  let u = ''; const nr = k => ks.indexOf(k);
  if (staand){
    const R = [['ben', 'herman', 'hector', 'leon'], ['balv', 'jerryzuil', 'daan', 'willeke'], ['samira', 'tosca', 'fenna', 'karin'], ['cees', 'nadja', 'neef', 'willem']];
    R.forEach((r, j) => r.forEach((k, i) => u += z(k, (j === 3 ? [812, 118, 300, 640] : [130, 345, 560, 770])[i] - (j % 2 ? 12 : 0), 640 + j * 178, .4, nr(k))));
    return `<svg viewBox="0 0 900 1300" aria-hidden="true">${achter(900, 1300, 560)}${kraam(o, 60, 50, 780)}${u}<g class="af-ik">${z('', 455, 1278, .43, 99, speler(o))}</g></svg>`;
  }
  A.forEach((k, i) => u += z(k, 135 + i * 190, 612, .36, nr(k)));
  V.map((k, i) => [k, i]).sort((a, b) => (b[0] === 'cees') - (a[0] === 'cees')).forEach(([k, i]) => u += z(k, i < 4 ? 92 + i * 178 : 980 + (i - 4) * 178, 836, .385, nr(k)));
  return `<svg viewBox="0 0 1600 870" aria-hidden="true">${achter(1600, 870, 520)}${kraam(o, 400, 34, 800)}${u}<g class="af-ik">${z('', 803, 856, .43, 99, speler(o))}</g></svg>`;
}
const achter = (b, h, g) => `<rect width="${b}" height="${h}" fill="#26315f"/><rect y="${g}" width="${b}" height="${h - g}" fill="#53576e"/>`;
window.startAftiteling = o => {
  const oud = document.getElementById('af'); if (oud) oud.remove();
  if (!document.getElementById('afcss')){ const c = document.createElement('style'); c.id = 'afcss'; c.textContent = CSS; document.head.append(c); }
  const rustig = matchMedia('(prefers-reduced-motion:reduce)').matches, el = document.createElement('div'), terugNaar = document.activeElement, ov = document.documentElement.style.overflow;
  el.id = 'af'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-modal', 'true'); el.setAttribute('aria-label', 'Aftiteling');
  el.innerHTML = lucht() + '<div class="af-laag"></div><div class="af-flits"></div><div class="af-boven"><button class="af-knop af-muz" aria-pressed="true">🎵 Muziek uit</button><button class="af-knop af-over">Overslaan</button></div><div class="af-hint"></div>';
  document.body.append(el); document.documentElement.style.overflow = 'hidden';
  const laag = el.querySelector('.af-laag'), over = el.querySelector('.af-over'), hint = el.querySelector('.af-hint'); let dicht = false, sprong = false, tik = null;
  const sluit = () => { if (dicht) return; dicht = true; stil(.25); if (ac) setTimeout(() => ac.close().catch(() => {}), 700); document.removeEventListener('keydown', toets); document.documentElement.style.overflow = ov; el.remove(); if (tik) tik(); if (terugNaar && terugNaar.isConnected) terugNaar.focus(); if (o.klaar) o.klaar(); };
  // klok: alles loopt op vaste tijden, zodat beeld en muziek gelijk blijven. Doortikken zet de klok vooruit.
  let t0 = performance.now(), begonnen = false, voor = 0; const nu = () => (performance.now() - t0) / 1000 + voor, zet = T => { if (nu() < T) voor += T - nu(); }, tot = async T => { await wacht(Math.max(0, (T - nu()) * 1000)); zet(T); };
  // muziek: staat vanzelf aan; de klok begint pas als het nummer geladen is (hoogstens 6 seconden wachten)
  const muz = el.querySelector('.af-muz'); let ac = null, buf = null, bron = null, aan = false, start0 = 0;
  const stil = (s = .12) => { if (!bron) return; const b = bron; bron = null; try { b.g.gain.cancelScheduledValues(ac.currentTime); b.g.gain.setTargetAtTime(0, ac.currentTime, s / 3); b.n.stop(ac.currentTime + s * 2); } catch(e){} };
  const speel = T => { if (!begonnen || !aan || !buf || dicht) return; stil(); if (T >= buf.duration - .05) return; const n = ac.createBufferSource(), g = ac.createGain(); n.buffer = buf; n.connect(g).connect(ac.destination); g.gain.setValueAtTime(T > .3 ? 0 : .8, ac.currentTime); g.gain.linearRampToValueAtTime(.8, ac.currentTime + .06); n.start(0, T); start0 = ac.currentTime - T; bron = { n, g }; };
  const gelijk = () => { if (aan && buf && (!bron || Math.abs(ac.currentTime - start0 - nu()) > .12)) speel(nu()); };
  const knopTekst = t => { muz.textContent = t || (aan ? '🎵 Muziek uit' : '🔇 Muziek aan'); muz.setAttribute('aria-pressed', aan); };
  const muziekAan = async () => { aan = o.muziek = true; knopTekst('Even laden…');
    try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); ac.resume();
      if (!window.AF_MUZIEK) await new Promise((ok, fout) => { const s = document.createElement('script'); s.src = 'frietbaas-aftiteling-muziek.js'; s.onload = ok; s.onerror = () => { s.remove(); fout(); }; document.head.append(s); });
      if (!buf){ const b = atob(window.AF_MUZIEK), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); buf = await new Promise((ok, fout) => ac.decodeAudioData(u.buffer, ok, fout)); }
      if (ac.state !== 'running') await Promise.race([ac.resume(), new Promise(r => setTimeout(r, 400))]); if (ac.state !== 'running') aan = false; // browser houdt geluid tegen: knop blijft op "Muziek aan"
      knopTekst(); if (aan) speel(nu()); } catch(e){ aan = o.muziek = false; knopTekst('Muziek lukt niet'); } };
  muz.onclick = () => { if (aan){ aan = o.muziek = false; stil(); knopTekst(); } else muziekAan(); };
  // wachten op tijd of op een tik
  const wacht = ms => new Promise(r => { if (sprong || dicht) return r(); const t = setTimeout(kl, ms); function kl(){ clearTimeout(t); if (tik === kl) tik = null; r(); } tik = kl; });
  const beweeg = (n, kf, ms, ez = 'ease-out', heel) => { if (dicht) return Promise.resolve(); const a = n.animate(kf, { duration:rustig && !heel ? Math.min(ms, 300) : ms, easing:ez, fill:'both' }); return new Promise(r => { a.onfinish = r; a.oncancel = r; if (sprong) a.finish(); else { const f = () => a.finish(); tik = () => { tik = null; f(); }; } }).then(() => { tik = null; }); };
  const toets = e => { if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); klaarKnop ? sluit() : slaOver(); } else if (e.key === 'ArrowRight' || ((e.key === ' ' || e.key === 'Enter') && !(e.target.closest && e.target.closest('.af-knop')))) { e.preventDefault(); if (tik) tik(); } };
  let klaarKnop = false; const slaOver = () => { sprong = true; if (tik) tik(); };
  document.addEventListener('keydown', toets); el.addEventListener('click', e => { if (!e.target.closest('.af-knop') && tik) tik(); }); over.onclick = slaOver; over.focus({ preventScroll:true });
  const loop = (n, van, naar, ms) => { const kf = [], N = 8; for (let i = 0; i <= N; i++){ const p = i / N; kf.push({ transform:`translateX(${van + (naar - van) * p}vw) translateY(${i % 2 ? -1.4 : 0}vh) rotate(${i === N || i === 0 ? 0 : i % 2 ? 5 : -5}deg)` }); } return beweeg(n, rustig ? [{ opacity:van === 0 ? 1 : 0 }, { opacity:naar === 0 ? 1 : 0 }] : kf, ms, 'linear'); };
  (async () => {
    if (o.muziek !== false) await Promise.race([muziekAan(), wacht(6000)]); if (dicht) return;
    tik = null; t0 = performance.now(); voor = 0; begonnen = true; speel(0);
    await tot(.5); el.classList.add('aan'); laag.classList.add('donker'); laag.innerHTML = '<div class="af-midden"><div class="af-mid">Met dank aan…</div></div>'; beweeg(laag.firstChild, [{ opacity:0 }, { opacity:1 }], 500); await tot(3); laag.innerHTML = ''; laag.classList.remove('donker');
    hint.textContent = 'Tik om verder te gaan';
    const VAN = 3, NEEF = 92.4, ROLT = 101.45, FOTO = 125.6, FLITS = 130.03;   // tijden uit het nummer: rustig, feest, laatste klap
    const lang = VOLGORDE.slice(0, -1).map(x => 60 + x[1].length), som = lang.reduce((a, b) => a + b, 0); let eind = VAN; const EIND = [...lang.map(x => eind += (NEEF - VAN) * x / som), ROLT];
    for (const [i, [k, q]] of VOLGORDE.entries()){ if (sprong || dicht) break; const begin = i ? EIND[i - 1] : VAN; await tot(begin);
      laag.innerHTML = `<div class="af-pop">${pop(k)}</div><div class="af-txt" aria-live="polite" style="visibility:hidden"><div class="af-naam">${P[k].naam}</div><div class="af-quote">${q}</div></div>`;
      const p = laag.querySelector('.af-pop'), t = laag.querySelector('.af-txt');
      await loop(p, k === 'jerryzuil' ? 100 : -65, 0, k === 'jerryzuil' ? 1500 : 1000); if (dicht) return; if (!sprong) zet(begin + (rustig ? .3 : k === 'jerryzuil' ? 1.5 : 1));
      t.style.visibility = 'visible'; [...t.children].forEach((x, i) => x.animate([{ transform:'scale(.6)', opacity:0 }, { transform:'scale(1.05)', opacity:1, offset:.7 }, { transform:'scale(1)' }], { duration:rustig ? 1 : 320, delay:i * 160, fill:'both', easing:'ease-out' }));
      const d = p.querySelector('.duif'); if (d && !rustig) d.animate([{ transform:'none' }, { transform:'translate(-60px,-140px) rotate(-14deg)' }, { transform:'translate(40px,-380px) rotate(8deg)' }, { transform:'translate(-500px,-900px) rotate(-18deg)' }], { duration:1700, delay:1500, fill:'forwards', easing:'ease-in' });
      await tot(EIND[i] - .9); if (dicht) return; t.style.visibility = 'hidden';
      await loop(p, 0, k === 'jerryzuil' ? -65 : 115, 880); if (!sprong) zet(EIND[i] - .02); }
    if (dicht) return;
    if (!sprong){ let nl = 0; laag.classList.add('donker'); laag.innerHTML = `<div class="af-rol"><div class="af-groot">Van Zakgeld tot Frietbaas</div>${ROL.map(r => r[0] === 'lv' ? `<div class="blok"><div class="lv ${nl++ % 2 ? 'r' : ''}"><img src="data:image/webp;base64,${LV[r[1] - 1]}" alt="">${r[2]}</div></div>` : r[0] === 'klein' ? `<div class="klein">${r[1]}</div>` : `<div><i>${r[0]}</i><b>${r[1]}</b></div>`).join('')}</div>`; hint.textContent = '';
      const rol = laag.firstChild, H = innerHeight; if (!rustig && window.IntersectionObserver){ const io = new IntersectionObserver(E => E.forEach(e => { if (!e.isIntersecting) return; io.unobserve(e.target); e.target.animate([{ transform:'scale(.35) rotate(-4deg)', opacity:0 }, { transform:'scale(1.18) rotate(2deg)', opacity:1, offset:.6 }, { transform:'none', opacity:1 }], { duration:480, easing:'ease-out' }); }), { root:el, rootMargin:'0px 0px -14% 0px' }); rol.querySelectorAll('b').forEach(x => io.observe(x)); } await beweeg(rol, rustig ? [{ transform:'none' }, { transform:`translateY(calc(${H}px - 100%))` }] : [{ transform:`translateY(${H}px)` }, { transform:'translateY(-100%)' }] /* in procenten: de plaatjes maken de rol pas na het laden langer */, Math.max(1, FOTO - nu()) * 1000, 'linear', true); if (!sprong) zet(FOTO); }
    if (dicht) return; const was = sprong; sprong = false; over.hidden = true; if (was) zet(FLITS - .15); gelijk(); laag.classList.remove('donker'); hint.textContent = '';
    // de groepsfoto
    const staand = innerWidth < innerHeight;
    laag.innerHTML = `<figure class="af-foto" style="margin:0">${groep(o, staand)}<figcaption>En in de hoofdrol:<b>${esc(o.naam)}</b>Frietbaas van Lekkerkerk</figcaption></figure>`;
    const f = laag.firstChild, ik = f.querySelector('.af-ik'), G = [...f.querySelectorAll('.af-g')].filter(x => x.dataset.i !== '99');
    if (!was && !rustig){ ik.style.opacity = 0; G.forEach(g => g.firstElementChild.animate([{ transform:'translateY(60px)', opacity:0 }, { transform:'translateY(-14px)', opacity:1, offset:.7 }, { transform:'none', opacity:1 }], { duration:420, delay:150 + g.dataset.i * 110, fill:'both' })); await tot(FOTO + 2.5); ik.style.opacity = 1; await beweeg(ik, [{ transform:'translateY(420px)' }, { transform:'translateY(-22px)', offset:.75 }, { transform:'none' }], 900); await tot(FLITS); }
    if (was || rustig) await tot(FLITS); gelijk(); if (dicht) return; G.forEach(g => g.firstElementChild.getAnimations().forEach(a => a.finish()));
    f.classList.add('klik'); f.querySelectorAll('.hf').forEach(x => x.style.animation = 'none'); if (!rustig) el.querySelector('.af-flits').animate([{ opacity:1 }, { opacity:0 }], { duration:900, easing:'ease-out' });
    const rij = document.createElement('div'); rij.className = 'af-rij'; rij.innerHTML = '<button class="af-knop">Nog een keer</button><button class="af-knop">Klaar</button>'; el.append(rij); klaarKnop = true;
    rij.children[0].onclick = () => { const k = o.klaar; o.klaar = null; sluit(); o.klaar = k; startAftiteling(o); }; rij.children[1].onclick = sluit; rij.children[1].focus({ preventScroll:true });
    if (!rustig){ const d = document.createElement('div'); d.className = 'af-loopduif'; d.innerHTML = `<svg viewBox="-74 -70 184 162" style="display:block;transform:scaleX(-1)">${P.duif.svg}</svg>`; el.append(d); const N = 28, kf = []; for (let i = 0; i <= N; i++) kf.push({ transform:`translateX(${-12 + 124 * i / N}vw) translateY(${i % 2 ? -9 : 0}px) rotate(${i % 2 ? 5 : -5}deg)` }); d.animate(kf, { duration:9000, delay:1800, fill:'both' }).onfinish = () => d.remove(); }
  })();
};
})();
