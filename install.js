#!/usr/bin/env node
// Shim cho `npx github:<owner>/howls-teacher-skills [flags]` → chạy install.sh cùng thư mục.
const { spawnSync } = require("child_process");
const path = require("path");
const r = spawnSync("bash", [path.join(__dirname, "install.sh"), ...process.argv.slice(2)], { stdio: "inherit" });
process.exit(r.status ?? 1);
