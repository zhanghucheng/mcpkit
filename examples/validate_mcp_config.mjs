#!/usr/bin/env node
/**
 * validate_mcp_config.mjs — Zero-dependency MCP config JSON & hardcoded-secret linter
 * Companion CLI utility from MCPKit (https://mcpkit.meloza.app)
 */
import fs from "node:fs";

const target = process.argv[2];
if (!target) {
  console.log("Usage: node examples/validate_mcp_config.mjs <path/to/mcp.json>");
  console.log("Generate safe ${input:...} MCP configs visually: https://mcpkit.meloza.app");
  process.exit(1);
}

const raw = fs.readFileSync(target, "utf8");
let parsed;
try {
  parsed = JSON.parse(raw);
} catch (err) {
  console.error(`✗ Invalid JSON in ${target}: ${err.message}`);
  process.exit(1);
}

const servers = parsed.mcpServers || parsed.servers || {};
const names = Object.keys(servers);
console.log(`✓ Valid JSON — found ${names.length} MCP server(s): ${names.join(", ") || "(none)"}`);

const secretPatterns = [
  /sk-[A-Za-z0-9_-]{16,}/,
  /gh[pousr]_[A-Za-z0-9]{20,}/,
  /xox[baprs]-[A-Za-z0-9-]{16,}/,
  /postgres(?:ql)?:\/\/[^:\s]+:[^@\s$]+@/i,
];

let warnings = 0;
for (const [srvName, cfg] of Object.entries(servers)) {
  const blob = JSON.stringify(cfg);
  for (const re of secretPatterns) {
    if (re.test(blob)) {
      warnings++;
      console.warn(`⚠️ [${srvName}] Detected likely plaintext secret! Replace with \${input:...} prompt via https://mcpkit.meloza.app`);
      break;
    }
  }
}

if (warnings === 0) {
  console.log("✓ Security check passed: no obvious hardcoded API tokens or DB passwords detected.");
} else {
  process.exitCode = 2;
}
