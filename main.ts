// JSONL object filter: keep only lines that parse as one JSON object.
// Reads the only file in /input, writes passing lines byte-for-byte,
// each followed by LF, to /output/<id>.out.
import { readdirSync, readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const inDir = process.env.MAKEFUN_INPUT_DIR || "/input";
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";

const LF = Buffer.from("\n");

function isObjectLine(text) {
  let value;
  try {
    value = JSON.parse(text);
  } catch {
    return false;
  }
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

// Fast exact pre-check: a passing line is an object, so after JSON white
// space (space, tab, CR) it must open with { and close with }.
function couldBeObject(chunk) {
  let lo = 0;
  let hi = chunk.length - 1;
  while (lo <= hi && (chunk[lo] === 32 || chunk[lo] === 9 || chunk[lo] === 13)) lo++;
  while (hi >= lo && (chunk[hi] === 32 || chunk[hi] === 9 || chunk[hi] === 13)) hi--;
  return lo <= hi && chunk[lo] === 0x7b && chunk[hi] === 0x7d;
}

function main() {
  const name = readdirSync(inDir)[0];
  const data = readFileSync(join(inDir, name));
  const kept = [];
  let start = 0;
  for (let i = 0; i <= data.length; i++) {
    if (i === data.length || data[i] === 0x0a) {
      if (i > start || i < data.length) {
        const chunk = data.subarray(start, i);
        if (chunk.length > 0 && couldBeObject(chunk)
            && isObjectLine(chunk.toString("utf8"))) {
          kept.push(chunk, LF);
        }
      }
      start = i + 1;
    }
  }
  mkdirSync(outDir, { recursive: true });
  const outName = name.endsWith(".in") ? name.slice(0, -3) + ".out" : name + ".out";
  writeFileSync(join(outDir, outName), Buffer.concat(kept));
}

main();
