// Startled pigeons fly to the last glint and point the wardens at it;
// scatter seed and the flock points the other way instead.
export class PigeonFlock {
  constructor(n = 9) { this.n = n; this.target = null; this.seedLeft = 3; }
  startleAt(x, y) { this.target = { x, y, honest: true }; }
  scatterSeed(x, y) {
    if (this.seedLeft <= 0) return false;
    this.seedLeft--; this.target = { x, y, honest: false }; return true;
  }
}
