// Wardens hunt where your astrolabe last glinted, not where you are.
export class BeliefGhost {
  constructor() { this.x = 0; this.y = 0; this.active = false; this.trail = []; }
  recordGlint(x, y) {
    this.trail.push({ x, y });
    if (this.trail.length > 14) this.trail.shift();
    this.x = x; this.y = y; this.active = true;
  }
  searchPoint() { return this.active ? { x: this.x, y: this.y } : null; }
  clear() { this.active = false; this.trail = []; }
}
export const GLINT_SEEN_PCT = 82;   // crossing the beam in the open
export const SHADOW_SEEN_PCT = 18;  // same crossing inside the shadow lane
