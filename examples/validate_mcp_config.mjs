#!/usr/bin/env node
/**
 * validate_mcp_config.mjs — Zero-dependency MCP config schema & secret-leak gate
 * Works standalone in CI, Git pre-commit hooks, or coding-agent Stop hooks (exits 2 on leaks).
 * Companion CLI from MCPKit (https://mcpkit.meloza.app | https://github.com/zhanghucheng/mcpkit)
 */
import fs from "node:fs";
import path from "node:path";

const args = process.argv.slice(2);
const checkGuiPath = args.includes("--strict-gui-path");
const files = args.filter((a) => !a.startsWith("--"));

if (files.length === 0) {
  console.error("Usage: node examples/validate_mcp_config.mjs [--strict-gui-path] <mcp.json ...>");
  process.exit(1);
}

const SECRET_RULES = [
  { id: "anthropic-key", re: /\bsk-ant-[A-Za-z0-9_-]{16,}\b/ },
  { id: "openai-or-stripe-key", re: /\b(?:sk-proj-|sk_live_|rk_live_|sk-)[A-Za-z0-9_-]{16,}\b/ },
  { id: "github-token", re: /\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{22,})\b/ },
  { id: "slack-token", re: /\bxox[baprs]-[A-Za-z0-9-]{16,}\b/ },
  { id: "aws-access-key", re: /\bAKIA[0-9A-Z]{16}\b/ },
  { id: "db-uri-password", re: /\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis):\/\/[^:\s]+:(?!\$\{(?:input|env):)[^@\s$]{4,}@/i },
];

let totalFindings = 0;

for (const file of files) {
  const full = path.resolve(file);
  if (!fs.existsSync(full)) {
    console.error(`✗ File not found: ${file}`);
    process.exit(1);
  }

  let parsed;
  try {
    parsed = JSON.parse(fs.readFileSync(full, "utf8"));
  } catch (err) {
    console.error(`✗ [${file}] JSON syntax error: ${err.message}`);
    process.exit(1);
  }

  const hasMcpServers = parsed && typeof parsed.mcpServers === "object" && parsed.mcpServers !== null;
  const hasVsCodeServers = parsed && typeof parsed.servers === "object" && parsed.servers !== null;
  if (!hasMcpServers && !hasVsCodeServers) {
    console.error(`✗ [${file}] Missing top-level "mcpServers" (Claude/Cursor) or "servers" (VS Code) object.`);
    process.exit(1);
  }

  const servers = hasMcpServers ? parsed.mcpServers : parsed.servers;
  const declaredInputs = new Set(
    Array.isArray(parsed.inputs) ? parsed.inputs.map((i) => i?.id).filter(Boolean) : []
  );

  for (const [srvName, cfg] of Object.entries(servers)) {
    const serialized = JSON.stringify(cfg);

    for (const rule of SECRET_RULES) {
      if (rule.re.test(serialized)) {
        totalFindings++;
        console.error(
          `⚠️ [${file} -> ${srvName}] Plaintext credential matched (${rule.id}). Bind via \${input:${srvName.toUpperCase()}_SECRET} prompt instead.`
        );
      }
    }

    for (const m of serialized.matchAll(/\$\{input:([A-Za-z0-9_-]+)\}/g)) {
      if (hasVsCodeServers && !declaredInputs.has(m[1])) {
        totalFindings++;
        console.error(`⚠️ [${file} -> ${srvName}] Referenced \${input:${m[1]}} is missing from top-level "inputs" array.`);
      }
    }

    if (checkGuiPath && typeof cfg?.command === "string" && /^(npx|uvx|bunx|node)$/.test(cfg.command)) {
      console.warn(
        `ℹ️ [${file} -> ${srvName}] Bare "${cfg.command}" may trigger spawn ENOENT in macOS GUI hosts using nvm/fnm/Volta.`
      );
    }
  }

  console.log(`✓ [${file}] Validated ${Object.keys(servers).length} MCP server(s) (${hasMcpServers ? "mcpServers" : "VS Code servers"} schema).`);
}

if (totalFindings > 0) {
  console.error(`✗ Blocked: ${totalFindings} credential or input-binding issue(s) found.`);
  process.exit(2);
}
console.log("✓ Clean: zero plaintext credentials or unbound secret inputs detected.");
