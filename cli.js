#!/usr/bin/env node
// npx 启动器：让用户通过 `npx <包名>` 直接运行 Python 版 MCP，无需关心 Python 细节。
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";

const here = path.dirname(fileURLToPath(import.meta.url));
const script = path.join(here, "personal.py");

const py = spawn(process.platform === "win32" ? "python" : "python3", [script], {
  stdio: "inherit",
});

py.on("exit", (code) => process.exit(code ?? 0));
