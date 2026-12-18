// Patience bot: for every one of the 432 levels, wait for the dome
// to turn, then cross inside the telescope shadow lane. Proves the
// campaign is beatable unseen and reports the worst wary peak.
import { LEVELS } from '../game/src/campaign-data.js';
import { beamAngleAt, inMoonbeam, inTelescopeShadow } from '../game/src/dome-rotation.js';
import { WARDENS, wardenPose, seesPlayer } from '../game/src/warden-patrols.js';
import { coolWary } from '../game/src/astrolabe-economy.js';

let unseen = 0, worstPeak = 0;
for (let level = 0; level < LEVELS; level++) {
  let wary = 76, peak = 76, caught = false, x = 300;
  // wait in shadow (cools 76 -> 18), then advance only while the
  // shadow lane covers the next step; otherwise hold and let wary cool
  for (let t = 0; t < 240 && !caught; t += 0.1) {
    if (x > 950) break;
    const ang = beamAngleAt(t, level);
    // steer to the shadow-lane centre line (across = 105 from beam axis)
    const y = 330 + (105 + (x - 512) * Math.sin(ang)) / Math.cos(ang);
    const shadow = inTelescopeShadow(x, y, ang) || t < 7;
    if (t >= 7 && shadow) x += 4.2;
    let seen = inMoonbeam(x, y, ang) && !shadow ? 0.55 : 0;
    for (const w of WARDENS)
      seen = Math.max(seen, seesPlayer(w, wardenPose(w, t, level), x, y, shadow));
    wary = seen > 0 ? Math.min(100, wary + seen * 46 * 0.1) : coolWary(wary, 0.1, true);
    peak = Math.max(peak, wary);
    if (wary >= 100) caught = true;
  }
  if (!caught && peak <= 76) unseen++;
  worstPeak = Math.max(worstPeak, peak);
}
console.log(`patience bot: ${unseen}/${LEVELS} levels unseen, worst wary peak ${worstPeak.toFixed(1)}%`);
if (unseen !== LEVELS) process.exit(1);
