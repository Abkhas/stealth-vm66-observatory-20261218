// Three named wardens with learnable patrols and turn timers.
export const WARDENS = [
  { name: 'ORLO',  role: 'chief astronomer', wary: 76, turnS: 1.4, speed: 34, cone: 0.46 },
  { name: 'PELL',  role: 'lens keeper',      wary: 31, turnS: 2.1, speed: 26, cone: 0.40 },
  { name: 'SABLE', role: 'pigeon warden',    wary: 12, turnS: 0.8, speed: 42, cone: 0.38 },
];
export function wardenPose(w, t, level) {
  const cx = [640, 210, 860][WARDENS.indexOf(w)];
  const cy = [400, 330, 300][WARDENS.indexOf(w)];
  const a = Math.sin(t * 0.22 + level + WARDENS.indexOf(w) * 2.1);
  return { x: cx + a * 46, y: cy + Math.cos(t * 0.17 + level) * 22,
           facing: a > 0 ? 0.25 : Math.PI - 0.25 };
}
export function seesPlayer(w, pose, px, py, hidden) {
  if (hidden) return 0;
  const dx = px - pose.x, dy = (py - pose.y) * 1.6;
  const dist = Math.hypot(dx, dy);
  if (dist > 330) return 0;
  let da = Math.atan2(dy, dx) - pose.facing;
  while (da > Math.PI) da -= 2 * Math.PI;
  while (da < -Math.PI) da += 2 * Math.PI;
  return Math.abs(da) < w.cone ? Math.max(0, 1 - dist / 330) : 0;
}
