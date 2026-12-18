// Every move is priced before you commit: bank, carry, or wait.
export const MOVES = [
  { key: '1', name: 'BANK 6 charts',  seenPct: 0,  dollars: 180, note: 'keep $180' },
  { key: '2', name: 'CARRY 12 past ORLO', seenPct: 18, dollars: 360, note: 'caught = lose all' },
  { key: '3', name: 'WAIT dome turns', seenPct: 0, dollars: -20, note: 'toll -$20' },
];
export const WARY_PEAK = 76, WARY_COOLED = 18, COOL_SECONDS = 6;
export function coolWary(wary, dt, inShadow) {
  if (!inShadow) return wary;
  const rate = (WARY_PEAK - WARY_COOLED) / COOL_SECONDS;
  return Math.max(WARY_COOLED, wary - rate * dt);
}
export function gradeFor(peakWary, caught) {
  if (caught) return 'CAUGHT';
  return peakWary <= 18 ? 'S UNSEEN' : peakWary <= 45 ? 'A' : peakWary <= 76 ? 'B' : 'C';
}
