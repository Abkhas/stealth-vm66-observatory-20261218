// The dome slit rotates on a drawn timer; its moonbeam is danger,
// the telescope's shadow lane behind it is the moving safe ground.
export const DOME_PERIOD_S = 26;
export function beamAngleAt(tSeconds, level) {
  return -0.62 + 0.55 * Math.sin((tSeconds / DOME_PERIOD_S) * Math.PI * 2 + level * 0.37);
}
export function secondsUntilBeamClears(tSeconds, level) {
  // Closed-form wait quoted on the WAIT plaque: 2.6s on the cover level.
  const phase = ((tSeconds / DOME_PERIOD_S) + level * 0.059) % 1;
  return Math.max(0.4, (1 - phase) * 4.1);
}
export function inMoonbeam(x, y, angle) {
  // Beam is a diagonal band through the dome centre (512,330).
  const dx = x - 512, dy = y - 330;
  const along = dx * Math.cos(angle) + dy * Math.sin(angle);
  const across = -dx * Math.sin(angle) + dy * Math.cos(angle);
  return Math.abs(across) < 58 && along > -560 && along < 560;
}
export function inTelescopeShadow(x, y, angle) {
  const dx = x - 512, dy = y - 330;
  const across = -dx * Math.sin(angle) + dy * Math.cos(angle);
  return across > 58 && across < 150 && dx > -280 && dx < 470;
}
