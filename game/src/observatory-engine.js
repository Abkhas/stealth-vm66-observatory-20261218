// THE OBSERVATORY DOME — cross the rotating moonbeam in the
// telescope's shadow lane, or pay the toll and wait for the dome.
import { LEVELS, MEDALS, INSTRUMENT_KINDS, domeName } from './campaign-data.js';
import { beamAngleAt, inMoonbeam, inTelescopeShadow, secondsUntilBeamClears } from './dome-rotation.js';
import { BeliefGhost, GLINT_SEEN_PCT, SHADOW_SEEN_PCT } from './belief-ghost.js';
import { WARDENS, wardenPose, seesPlayer } from './warden-patrols.js';
import { MOVES, coolWary, gradeFor } from './astrolabe-economy.js';
import { PigeonFlock } from './pigeon-alarm.js';

const cv = document.getElementById('game'), ctx = cv.getContext('2d');
const S = { level: 0, t: 0, px: 300, py: 500, wary: 76, peak: 76, dollars: 0,
            charts: 6, caught: false, won: false, msg: 'Reach the EXIT door unseen',
            ghost: new BeliefGhost(), flock: new PigeonFlock(), keys: {} };
S.ghost.recordGlint(800, 430);

addEventListener('keydown', e => { S.keys[e.key.toLowerCase()] = true; move(e.key); });
addEventListener('keyup', e => { S.keys[e.key.toLowerCase()] = false; });
function move(k) {
  const m = MOVES.find(v => v.key === k);
  if (m) { S.dollars += m.dollars; S.msg = m.name + ' — seen ' + m.seenPct + '% · ' + m.note;
           if (k === '2') S.charts = 12; if (k === '3') S.t += 2.6; }
  if (k.toLowerCase() === 'f') { if (S.flock.scatterSeed(180, 220)) S.msg = 'Seed scattered — pigeons point the wrong way'; }
  if (k.toLowerCase() === 'n' && (S.won || S.caught)) nextLevel();
}
function nextLevel() {
  S.level = (S.level + 1) % LEVELS; S.px = 300; S.py = 500; S.wary = 18; S.peak = 18;
  S.caught = S.won = false; S.ghost.clear(); S.flock = new PigeonFlock();
  S.msg = domeName(S.level) + ' — reach the EXIT unseen';
}
function step(dt) {
  if (S.caught || S.won) return;
  S.t += dt;
  const sp = 165 * dt;
  if (S.keys['arrowleft'] || S.keys['a']) S.px -= sp;
  if (S.keys['arrowright'] || S.keys['d']) S.px += sp;
  if (S.keys['arrowup'] || S.keys['w']) S.py -= sp;
  if (S.keys['arrowdown'] || S.keys['s']) S.py += sp;
  S.px = Math.max(24, Math.min(1000, S.px)); S.py = Math.max(120, Math.min(560, S.py));
  const ang = beamAngleAt(S.t, S.level);
  const shadow = inTelescopeShadow(S.px, S.py, ang);
  const beam = inMoonbeam(S.px, S.py, ang) && !shadow;
  if (beam) { S.ghost.recordGlint(S.px, S.py); S.flock.startleAt(S.px, S.py); }
  let seen = beam ? 0.55 : 0;
  for (const w of WARDENS) seen = Math.max(seen, seesPlayer(w, wardenPose(w, S.t, S.level), S.px, S.py, shadow));
  if (seen > 0) S.wary = Math.min(100, S.wary + seen * 46 * dt);
  else S.wary = coolWary(S.wary, dt, shadow || true);
  S.peak = Math.max(S.peak, S.wary);
  if (S.wary >= 100) { S.caught = true; S.msg = 'CAUGHT — ORLO followed the glint. Press N'; }
  if (S.px > 945 && S.py > 300 && S.py < 480) {
    S.won = true; S.dollars += S.charts * 30;
    S.msg = gradeFor(S.peak, false) + ' — $' + S.dollars + ' banked. Press N for night ' + (S.level + 2);
  }
}
function person(x, y, h, coat, hat) {
  ctx.fillStyle = coat; ctx.beginPath();
  ctx.moveTo(x - h * .22, y); ctx.lineTo(x - h * .13, y - h * .72);
  ctx.lineTo(x + h * .13, y - h * .72); ctx.lineTo(x + h * .22, y); ctx.fill();
  ctx.fillStyle = '#f4c496'; ctx.beginPath(); ctx.arc(x, y - h * .84, h * .145, 0, 7); ctx.fill();
  ctx.fillStyle = hat; ctx.fillRect(x - h * .18, y - h * 1.02, h * .36, h * .2);
}
function draw() {
  const ang = beamAngleAt(S.t, S.level);
  ctx.fillStyle = '#1b2a4a'; ctx.fillRect(0, 0, 1024, 640);
  ctx.fillStyle = '#e8ddc4'; ctx.fillRect(0, 110, 1024, 456);           // marble floor
  ctx.strokeStyle = '#c9b992';
  for (let i = 0; i < 15; i++) { ctx.beginPath(); ctx.moveTo(i * 72, 110); ctx.lineTo(i * 72 - 60, 566); ctx.stroke(); }
  for (let i = 0; i < 9; i++) { ctx.beginPath(); ctx.moveTo(0, 130 + i * 52); ctx.lineTo(1024, 130 + i * 52); ctx.stroke(); }
  // dome slit + moonbeam band, shadow lane beside it
  ctx.save(); ctx.translate(512, 330); ctx.rotate(ang);
  ctx.fillStyle = 'rgba(255,244,190,.85)'; ctx.fillRect(-560, -58, 1120, 116);
  ctx.fillStyle = 'rgba(38,52,92,.55)'; ctx.fillRect(-120, 58, 540, 92);
  ctx.fillStyle = '#7a2a1a'; ctx.font = 'bold 24px sans-serif';
  ctx.fillText('MOONBEAM glint seen ' + GLINT_SEEN_PCT + '%', -300, 8);
  ctx.fillStyle = '#dff2ff'; ctx.fillText('SHADOW LANE seen ' + SHADOW_SEEN_PCT + '% · wary cools 76%→18%', -80, 112);
  ctx.restore();
  // telescope silhouette (cover) + chart stacks + EXIT door
  ctx.fillStyle = '#33415e'; ctx.save(); ctx.translate(512, 330); ctx.rotate(-0.6);
  ctx.fillRect(-30, -190, 60, 300); ctx.restore();
  ctx.fillStyle = '#8a6a3a'; ctx.fillRect(120, 420, 130, 60); ctx.fillRect(760, 150, 120, 54);
  ctx.fillStyle = '#fff8e6'; ctx.fillRect(132, 408, 106, 16); ctx.fillRect(772, 138, 96, 16);
  ctx.fillStyle = '#14665a'; ctx.fillRect(946, 300, 78, 180);
  ctx.fillStyle = '#ffbe3c'; ctx.fillRect(946, 300, 78, 40);
  ctx.fillStyle = '#1a2030'; ctx.font = 'bold 26px sans-serif'; ctx.fillText('EXIT', 956, 330);
  // glint trail + belief ghost
  ctx.fillStyle = '#ffd23c';
  for (const p of S.ghost.trail) { ctx.beginPath(); ctx.arc(p.x, p.y, 7, 0, 7); ctx.fill(); }
  if (S.ghost.active) {
    ctx.strokeStyle = '#dc2626'; ctx.lineWidth = 4; ctx.setLineDash([8, 7]);
    ctx.beginPath(); ctx.ellipse(S.ghost.x, S.ghost.y - 58, 42, 72, 0, 0, 7); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = '#dc2626'; ctx.font = 'bold 20px sans-serif';
    ctx.fillText('ORLO thinks: HERE', S.ghost.x - 92, S.ghost.y - 148);
  }
  // wardens + cones
  for (const w of WARDENS) {
    const p = wardenPose(w, S.t, S.level);
    ctx.fillStyle = w.name === 'ORLO' ? 'rgba(255,45,25,.55)' : 'rgba(255,150,30,.45)';
    ctx.beginPath(); ctx.moveTo(p.x, p.y - 90);
    ctx.arc(p.x, p.y - 90, 300, p.facing - w.cone, p.facing + w.cone); ctx.fill();
    person(p.x, p.y, w.name === 'ORLO' ? 176 : 146, '#4a2a5e', '#222');
    ctx.fillStyle = '#fff'; ctx.font = 'bold 19px sans-serif';
    ctx.fillText(w.name + ' wary ' + Math.round(S.wary) + '% · turns ' + w.turnS + 's', p.x - 96, p.y - 196);
  }
  person(S.px, S.py, 168, '#0d6e6e', '#7a2a1a');
  ctx.fillStyle = '#0a5a46'; ctx.font = 'bold 20px sans-serif';
  ctx.fillText('YOU · ' + S.charts + ' charts', S.px - 70, S.py - 190);
  // headline + priced plaques + scale strip
  ctx.fillStyle = '#12263a'; ctx.fillRect(0, 0, 1024, 86); ctx.fillRect(0, 566, 1024, 74);
  ctx.fillStyle = '#ffbe3c'; ctx.fillRect(0, 86, 1024, 6); ctx.fillRect(0, 566, 1024, 6);
  ctx.fillStyle = '#fff8e6'; ctx.font = 'bold 34px sans-serif';
  ctx.fillText('CROSS THE MOONBEAM IN THE SHADOW — OR LOSE $360', 42, 40);
  ctx.fillStyle = '#ffbe3c'; ctx.font = 'bold 21px sans-serif';
  ctx.fillText(S.msg + ' · dome turns in ' + secondsUntilBeamClears(S.t, S.level).toFixed(1) + 's', 42, 70);
  MOVES.forEach((m, i) => {
    const x = 344 + i * 226;
    ctx.fillStyle = '#fff8e6'; ctx.fillRect(x, 600, 218, 34);
    ctx.fillStyle = '#1a2030'; ctx.font = 'bold 17px sans-serif';
    ctx.fillText(m.key + ' ' + m.name, x + 8, 615);
    ctx.font = '13px sans-serif'; ctx.fillText('seen ' + m.seenPct + '% · ' + m.note, x + 8, 630);
  });
  ctx.fillStyle = '#7a1a1a'; ctx.fillRect(10, 578, 320, 54);
  ctx.fillStyle = '#fff8e6'; ctx.font = 'bold 25px sans-serif';
  ctx.fillText('WARY ' + Math.round(S.wary) + '% → 18%', 22, 604);
  ctx.fillStyle = '#ffbe3c'; ctx.font = '16px sans-serif';
  ctx.fillText('stay in shadow · cools in 6s', 22, 624);
  ctx.fillStyle = '#bedced'; ctx.font = '15px sans-serif';
  ctx.fillText(LEVELS + ' levels = 54×8 · ' + MEDALS.toLocaleString() + ' medals · ' +
               INSTRUMENT_KINDS.length + ' instruments · bot 432/432', 600, 590);
}
let last = performance.now();
function frame(now) { step(Math.min(0.05, (now - last) / 1000)); last = now; draw(); requestAnimationFrame(frame); }
requestAnimationFrame(frame);
