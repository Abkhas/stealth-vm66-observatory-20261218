// Campaign scale for THE OBSERVATORY DOME: 54 domes x 8 nights.
export const DOMES = 54, NIGHTS = 8, LEVELS = DOMES * NIGHTS; // 432
export const MEDALS = LEVELS * 3;                              // 1,296
export const INSTRUMENT_KINDS = [
  'brass astrolabe','orrery','sextant','star atlas','comet ledger',
  'moon dial','telescope shadow','chart stack','velvet curtain',
  'pigeon loft','dome slit','counterweight','lens crate','ink well',
  'globe stand','ladder rail','oil lamp','hour glass','quadrant',
  'transit circle','meridian mark','plumb line','shutter crank','bell rope',
]; // 24 kinds of cover and loot
export function levelSeed(level) { return (level * 2654435761) >>> 0; }
export function domeName(level) {
  const names = ['Vesper','Halcyon','Meridian','Solstice','Perihelion','Zenith'];
  return names[Math.floor(level / NIGHTS) % names.length] + ' Dome, night ' + (level % NIGHTS + 1);
}
