# MCPKit — Visual MCP Config & AI Coding Rules (`CLAUDE.md` / `.cursor/rules` / `AGENTS.md`) Suite

[![Open MCPKit](https://img.shields.io/badge/Live_Generators-mcpkit.meloza.app-6366f1?style=for-the-badge)](https://mcpkit.meloza.app)
[![28+ MCP Servers](https://img.shields.io/badge/MCP_Generators-28_Services-10b981?style=for-the-badge)](https://mcpkit.meloza.app)
[![Zero Secret Leaks](https://img.shields.io/badge/Security-VS_Code_%24%7Binput%7D_Prompts-0f172a?style=for-the-badge)](https://mcpkit.meloza.app)

> **Stop hand-editing broken `claude_desktop_config.json` brackets or committing raw API keys into `.cursor/mcp.json`.** MCPKit provides **40+ free, client-side visual generators** for Model Context Protocol (MCP) server configs across **Claude Desktop, Cursor, VS Code (`${input:...}` secret prompts), and `claude mcp add` CLI**, plus production `CLAUDE.md` / `.cursor/rules` / `AGENTS.md` rule files.

👉 **Use All 45+ Generators Free Online:** **[https://mcpkit.meloza.app](https://mcpkit.meloza.app)**

![MCPKit Visual Config & Secret Prompt Builder](docs/assets/demo.gif)

---

## What's Inside MCPKit

### 1. 28 Interactive MCP Server Config Builders
Generate copy-paste JSON or CLI commands with read-only safety flags and secret-prompt bindings for:
- **Databases & Storage:** [PostgreSQL](https://mcpkit.meloza.app/postgres-mcp-config-generator.html) · [Supabase](https://mcpkit.meloza.app/supabase-mcp-config-generator.html) · [SQLite](https://mcpkit.meloza.app/sqlite-mcp-config-generator.html) · [MySQL](https://mcpkit.meloza.app/mysql-mcp-config-generator.html) · [MongoDB](https://mcpkit.meloza.app/mongodb-mcp-config-generator.html) · [Redis](https://mcpkit.meloza.app/redis-mcp-config-generator.html) · [BigQuery](https://mcpkit.meloza.app/bigquery-mcp-config-generator.html)
- **DevOps & Code:** [GitHub](https://mcpkit.meloza.app/github-mcp-config-generator.html) · [Git](https://mcpkit.meloza.app/git-mcp-config-generator.html) · [Docker](https://mcpkit.meloza.app/docker-mcp-config-generator.html) · [Kubernetes](https://mcpkit.meloza.app/kubernetes-mcp-config-generator.html) · [Cloudflare](https://mcpkit.meloza.app/cloudflare-mcp-config-generator.html) · [AWS](https://mcpkit.meloza.app/aws-mcp-config-generator.html) · [Sentry](https://mcpkit.meloza.app/sentry-mcp-config-generator.html) · [Grafana](https://mcpkit.meloza.app/grafana-mcp-config-generator.html)
- **Browser, Search & Productivity:** [Playwright](https://mcpkit.meloza.app/playwright-mcp-config-generator.html) · [Brave Search](https://mcpkit.meloza.app/brave-search-mcp-config-generator.html) · [Linear](https://mcpkit.meloza.app/linear-mcp-config-generator.html) · [Notion](https://mcpkit.meloza.app/notion-mcp-config-generator.html) · [Slack](https://mcpkit.meloza.app/slack-mcp-config-generator.html) · [Stripe](https://mcpkit.meloza.app/stripe-mcp-config-generator.html) · [Figma](https://mcpkit.meloza.app/figma-mcp-config-generator.html) · [Obsidian](https://mcpkit.meloza.app/obsidian-mcp-config-generator.html)

### 2. 12 Tech-Stack AI Coding Rules Builders (`CLAUDE.md` / `.cursor/rules` / `AGENTS.md`)
- [Next.js App Router + TypeScript](https://mcpkit.meloza.app/nextjs-app-router-typescript-ai-rules-generator.html) · [Cloudflare Workers + Hono](https://mcpkit.meloza.app/cloudflare-workers-hono-ai-rules-generator.html) · [Python FastAPI](https://mcpkit.meloza.app/python-fastapi-pydantic-ai-rules-generator.html) · [Rust Axum + Tokio](https://mcpkit.meloza.app/rust-axum-tokio-ai-rules-generator.html) · [Go Chi + sqlc](https://mcpkit.meloza.app/go-chi-sqlc-ai-rules-generator.html) · [Expo React Native](https://mcpkit.meloza.app/expo-react-native-ai-rules-generator.html) & more.

---

## Free Open-Source CLI Security Linter: `validate_mcp_config.mjs`

Audit your local `.mcp.json`, `.cursor/mcp.json`, or `claude_desktop_config.json` for syntax issues and plaintext hardcoded secrets (`sk-...`, `ghp_...`, `xoxb-...`, Postgres passwords) in 1 command:

```bash
node examples/validate_mcp_config.mjs ~/.cursor/mcp.json
```

---

## MCP Troubleshooting & Security Guides
- [Fix Claude Desktop `claude_desktop_config.json` & `spawn npx ENOENT` Errors](https://mcpkit.meloza.app/claude-desktop-mcp-json-syntax-error-fix.html)
- [Stop Hardcoding API Keys in `.cursor/mcp.json`: `${input:...}` Guide](https://mcpkit.meloza.app/cursor-mcp-api-key-security-guide.html)
- [Self-Hosted TypeScript MCP Server Alternative to Cloud Gateways](https://mcpkit.meloza.app/composio-smithery-alternative-self-hosted-mcp.html)

## Production TypeScript Starter Kits
Shipping a remote Streamable-HTTP MCP server to customers? Check out the **[Production MCP Server & OAuth2 Security Starter Kit ($35)](https://mcpkit.meloza.app/pricing.html)** — zero-dependency JSON-RPC 2.0 MCP engine + Bearer scope guard + sliding-window rate limiter + automatic secret redaction.
