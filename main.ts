// BotArena bidding strategy (deterministic).
// Note on how a bid is chosen: cost is 3 points per capacity unit, so a
// bid is only ever offered when it clears cost and fits the capacity
// left; otherwise the strategy passes. When a valid bid exists it shades
// the gap between cost and the order's ceiling: from seat 1 (which wins
// ties) it bids cost plus two thirds of the gap, from seat 2 cost plus
// half the gap, always a whole number of points inside (cost, ceiling].
// No randomness, no clock: the same moment always gets the same answer.
import { readdirSync, readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const inDir = process.env.MAKEFUN_INPUT_DIR || "/input";
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";

function decide(size, ceiling, capacity, seat) {
  const cost = 3 * size;
  if (size > capacity || ceiling <= cost) return "pass";
  const gap = ceiling - cost;
  const share = seat === 1 ? Math.ceil((gap * 2) / 3) : Math.ceil(gap / 2);
  const bid = cost + Math.max(1, share);
  return String(Math.min(bid, ceiling));
}

function main() {
  const name = readdirSync(inDir)[0];
  const lines = readFileSync(join(inDir, name), "utf8")
    .split("\n")
    .map((s) => s.trim())
    .filter((s) => s.length > 0);
  const count = Number.parseInt(lines[0], 10);
  const out = [];
  for (let i = 0; i < count; i++) {
    const row = lines[1 + i];
    if (row === undefined) {
      out.push("pass");
      continue;
    }
    const parts = row.split(/\s+/).map(Number);
    const [, size, ceiling, capacity, seat] = parts;
    if (![size, ceiling, capacity, seat].every(Number.isFinite)) {
      out.push("pass");
      continue;
    }
    out.push(decide(size, ceiling, capacity, seat));
  }
  mkdirSync(outDir, { recursive: true });
  const outName = name.endsWith(".in") ? name.slice(0, -3) + ".out" : name + ".out";
  writeFileSync(join(outDir, outName), out.join("\n") + "\n");
}

main();
