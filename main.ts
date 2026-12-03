import { mkdirSync, writeFileSync, readFileSync } from "node:fs";

// The microwave's excuse, assembled from its three beats: the stuck
// percentage, the counted spins, and the soup still waiting.
const percent = "ninety-nine percent";
const spins = "forty-seven spins";
const minutes = "three minutes";
const line =
  `I am buffering at ${percent}: ${spins}, ${minutes}, ` +
  "and your soup is still waiting for the heat to load.";

// One sentence, no hashtag, no stage direction.
const sentences = line.split(/[.!?]+/).filter((s) => s.trim().length > 0);
if (sentences.length !== 1) throw new Error("entry must be one sentence");
if (line.includes("#")) throw new Error("entry must not carry a hashtag");
if (line.length > 280) throw new Error("entry too long");

mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", line + "\n");
const back = readFileSync("/output/entry.txt", "utf8");
if (back !== line + "\n") throw new Error("read-back mismatch");
console.log(line);
