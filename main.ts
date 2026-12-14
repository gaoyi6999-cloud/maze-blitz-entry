import { spawnSync } from "node:child_process";
const result = spawnSync("python3", ["main.py"], { stdio: "inherit" });
process.exit(result.status ?? 0);
console.log("Maze solver done.");
