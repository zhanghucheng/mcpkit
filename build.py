#!/usr/bin/env python3
"""
MCPKit Programmatic SEO Static Site Generator (Zero-Dependency)
Generates 45 indexable developer tool pages + encrypted instant-delivery claim.html + sitemap.xml + IndexNow key:
- 1 Index Hub (Visual Multi-Client MCP Config Builder & Validator)
- 28 Integration-specific MCP Config Generator Pages (Postgres, GitHub, Supabase, Stripe, Playwright, etc.)
- 12 Stack-specific AI Coding Rules Generator Pages (CLAUDE.md, .cursor/rules/*.mdc, AGENTS.md, Copilot)
- 4 Merchant Compliance & Pricing Pages (Pricing, Terms, Privacy, Refund)
"""

import json
import shutil
from pathlib import Path
from datetime import date
from catalog import MCP_INTEGRATIONS, AI_RULES_STACKS

ROOT = Path(__file__).parent
CONFIG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
DIST = ROOT / "docs"

SHARED_CSS = """
:root {
  --bg: #0a0e16;
  --card: #121926;
  --card-alt: #172133;
  --border: #25334d;
  --text: #eef3fb;
  --muted: #93a3bc;
  --brand: #60a5fa;
  --accent: #34d399;
  --warn: #fbbf24;
  --danger: #f87171;
  --mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif;
  background: var(--bg); color: var(--text); line-height: 1.6;
}
a { color: var(--brand); text-decoration: none; }
a:hover { text-decoration: underline; }
.container { max-width: 1080px; margin: 0 auto; padding: 24px 20px 64px; }
header {
  display: flex; justify-content: space-between; align-items: center;
  padding-bottom: 18px; margin-bottom: 26px; border-bottom: 1px solid var(--border);
  flex-wrap: wrap; gap: 12px;
}
.logo { font-weight: 800; font-size: 1.25rem; color: var(--text); letter-spacing: -0.02em; }
.logo span { color: var(--accent); }
nav { display: flex; gap: 16px; font-size: 0.9rem; flex-wrap: wrap; }
nav a { color: var(--muted); }
nav a:hover { color: var(--text); text-decoration: none; }
.badge {
  display: inline-block; font-size: 0.76rem; font-weight: 600;
  color: var(--accent); background: rgba(52, 211, 153, 0.12);
  border: 1px solid rgba(52, 211, 153, 0.3); padding: 4px 10px; border-radius: 999px;
  margin-bottom: 10px;
}
h1 { font-size: clamp(1.6rem, 3vw, 2.25rem); line-height: 1.22; letter-spacing: -0.02em; margin-bottom: 10px; }
.subtitle { color: var(--muted); font-size: 1rem; max-width: 790px; }
.grid-tool {
  display: grid; grid-template-columns: 370px 1fr; gap: 20px; margin: 24px 0 32px;
}
@media (max-width: 840px) { .grid-tool { grid-template-columns: 1fr; } }
.panel {
  background: var(--card); border: 1px solid var(--border);
  border-radius: 14px; padding: 20px;
}
.field { margin-bottom: 14px; }
.field label {
  display: block; font-size: 0.84rem; color: var(--muted); margin-bottom: 5px; font-weight: 600;
}
input[type="text"], select, textarea {
  width: 100%; padding: 9px 11px; border-radius: 8px;
  border: 1px solid var(--border); background: var(--bg); color: var(--text);
  font-size: 0.9rem; font-family: inherit;
}
textarea.code-out {
  font-family: var(--mono); font-size: 0.84rem; line-height: 1.55;
  min-height: 270px; resize: vertical; color: #d6e8ff;
}
.tabs { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 12px; }
.tab-btn {
  background: var(--card-alt); color: var(--muted); border: 1px solid var(--border);
  padding: 6px 11px; border-radius: 8px; font-size: 0.82rem; font-weight: 600; cursor: pointer;
}
.tab-btn.active {
  background: rgba(96, 165, 250, 0.16); color: var(--text); border-color: var(--brand);
}
.btn-row { display: flex; gap: 10px; align-items: center; margin-top: 10px; flex-wrap: wrap; }
.btn-primary {
  display: inline-block; background: var(--accent); color: #042419;
  font-weight: 700; padding: 11px 18px; border-radius: 10px; font-size: 0.92rem;
  border: none; cursor: pointer; white-space: nowrap;
}
.btn-primary:hover { opacity: 0.92; text-decoration: none; }
.btn-sec {
  background: var(--card-alt); color: var(--text); border: 1px solid var(--border);
  font-weight: 600; padding: 9px 14px; border-radius: 8px; font-size: 0.85rem; cursor: pointer;
}
.path-hint {
  font-family: var(--mono); font-size: 0.78rem; color: var(--muted);
  background: var(--card-alt); padding: 8px 10px; border-radius: 8px; margin-bottom: 10px;
}
.cta-box {
  background: linear-gradient(135deg, #13233b 0%, #102b28 100%);
  border: 1px solid rgba(52, 211, 153, 0.4);
  border-radius: 14px; padding: 24px; margin: 30px 0;
  display: flex; justify-content: space-between; align-items: center; gap: 20px; flex-wrap: wrap;
}
.cta-box h2 { font-size: 1.22rem; margin-bottom: 6px; }
.cta-box p { color: var(--muted); font-size: 0.92rem; max-width: 620px; }
.section { margin-top: 34px; }
.section h2 { font-size: 1.25rem; margin-bottom: 14px; }
.faq-item {
  background: var(--card); border: 1px solid var(--border);
  border-radius: 10px; padding: 15px 18px; margin-bottom: 10px;
}
.faq-item h3 { font-size: 0.98rem; margin-bottom: 5px; }
.faq-item p { color: var(--muted); font-size: 0.9rem; }
.links-grid {
  display: grid; grid-template-columns: repeat(auto-fill, minmax(245px, 1fr)); gap: 10px;
}
.link-card {
  display: block; background: var(--card); border: 1px solid var(--border);
  padding: 11px 13px; border-radius: 10px; color: var(--text); font-size: 0.86rem;
}
.link-card:hover { border-color: var(--brand); text-decoration: none; }
footer {
  margin-top: 52px; padding-top: 22px; border-top: 1px solid var(--border);
  display: flex; justify-content: space-between; flex-wrap: wrap; gap: 12px;
  color: var(--muted); font-size: 0.84rem;
}
.prose h2 { margin: 22px 0 10px; font-size: 1.2rem; }
.prose p, .prose li { color: var(--muted); margin-bottom: 10px; }
.prose ul { padding-left: 20px; }
"""


def nav_html() -> str:
    return """
    <header>
      <a class="logo" href="./index.html">MCP<span>Kit</span></a>
      <nav>
        <a href="./index.html">MCP Config Builder</a>
        <a href="./nextjs-app-router-typescript-ai-rules-generator.html">CLAUDE.md & Cursor Rules</a>
        <a href="./pricing.html">Server SDK ($35–$69)</a>
        <a href="https://marginkit.meloza.app" rel="noopener">SaaS & LLM Cost Calc ↗</a>
      </nav>
    </header>
    """


def analytics_tag() -> str:
    return (
        '<script data-meloza-analytics="mcpkit">'
        "(function(){try{if(location.protocol!=='https:'||navigator.webdriver||"
        "/bot|crawl|spider|slurp|headless|lighthouse|pagespeed|gtmetrix|pingdom|curl|wget|python/i.test(navigator.userAgent||''))return;"
        "var s='mcpkit',d=new Date(Date.now()+288e5).toISOString().slice(0,10).replace(/-/g,'_'),"
        "b='https://abacus.jasoncameron.dev/hit/meloza_analytics_9f4c2e8a/';"
        "fetch(b+'pv_'+s+'_'+d,{mode:'cors',keepalive:true}).catch(function(){});"
        "fetch(b+'tot_'+s,{mode:'cors',keepalive:true}).catch(function(){});"
        "var k='_mz_uv_'+s+'_'+d;if(!localStorage.getItem(k)){localStorage.setItem(k,'1');"
        "fetch(b+'uv_'+s+'_'+d,{mode:'cors',keepalive:true}).catch(function(){});}"
        "}catch(e){}})();</script>"
    )


def footer_html() -> str:
    sis = CONFIG["sister_site"]
    return f"""
    <footer>
      <div>© {date.today().year} {CONFIG['brand_name']} · Sister Suite: <a href="{sis['url']}">{sis['name']}</a></div>
      <div style="display:flex;gap:15px;flex-wrap:wrap;">
        <a href="./claude-desktop-mcp-json-syntax-error-fix.html">Fix MCP Errors</a>
        <a href="./cursor-mcp-api-key-security-guide.html">Secret Prompts Guide</a>
        <a href="./composio-smithery-alternative-self-hosted-mcp.html">Self-Hosted MCP SDK</a>
        <a href="./pricing.html">Pricing</a>
        <a href="./terms.html">Terms</a>
        <a href="./privacy.html">Privacy</a>
        <a href="./refund.html">Refund Policy</a>
      </div>
    </footer>
    {analytics_tag()}
    """


def cta_html() -> str:
    m = CONFIG["mcp_product"]
    v = CONFIG["vault_product"]
    return f"""
    <div class="cta-box">
      <div>
        <span class="badge">Production TypeScript MCP Server & Security SDK</span>
        <h2>{m['name']}</h2>
        <p>{m['tagline']}</p>
        <p style="margin-top:7px;font-size:0.86rem;color:var(--accent);">
          ★ Or unlock the <strong>3-in-1 Complete Developer Vault</strong> (MCP Server SDK + Multi-LLM Router + Creem/Stripe Billing Guard) for <strong>${v['price_usd']}</strong> (save $34).
        </p>
      </div>
      <div style="text-align:right;display:flex;flex-direction:column;gap:8px;align-items:flex-end;">
        <a class="btn-primary" href="{m['checkout_url_usd']}" rel="noopener">Get MCP Server Kit — ${m['price_usd']} →</a>
        <a href="{v['checkout_url_usd']}" rel="noopener" style="font-size:0.85rem;color:var(--brand);">Or 3-in-1 Complete Vault — ${v['price_usd']} →</a>
      </div>
    </div>
    """


def render_mcp_page(
    slug: str,
    title: str,
    h1: str,
    desc: str,
    srv_key: str,
    cmd: str,
    args: list[str],
    env_map: dict[str, str],
    faqs: list[tuple[str, str]],
    mcp_links: list[tuple[str, str]],
    rule_links: list[tuple[str, str]],
) -> str:
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faqs
        ],
    }
    canonical = (
        f"{CONFIG['site_url']}/"
        if slug == "index"
        else f"{CONFIG['site_url']}/{slug}.html"
    )
    env_lines = "\n".join(f"{k}={v}" for k, v in env_map.items())
    args_str = " ".join(args)

    mcp_cards = "\n".join(
        f'<a class="link-card" href="./{s}.html">{lbl}</a>'
        for s, lbl in mcp_links
        if s != slug
    )
    rule_cards = "\n".join(
        f'<a class="link-card" href="./{s}.html">{lbl}</a>' for s, lbl in rule_links
    )
    faq_blocks = "\n".join(
        f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in faqs
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{canonical}" />
  <style>{SHARED_CSS}</style>
  <script type="application/ld+json">{json.dumps(faq_ld)}</script>
</head>
<body>
  <div class="container">
    {nav_html()}
    <section>
      <span class="badge">Claude Desktop · Cursor · VS Code Copilot · Windsurf · Claude Code CLI</span>
      <h1>{h1}</h1>
      <p class="subtitle">{desc}</p>
    </section>

    <div class="grid-tool">
      <div class="panel">
        <div class="field">
          <label>Quick Preset Integration</label>
          <select id="sel-preset"></select>
        </div>
        <div class="field">
          <label>Server Identifier Key</label>
          <input type="text" id="inp-name" value="{srv_key}" />
        </div>
        <div class="field">
          <label>Runner / Command</label>
          <select id="inp-cmd">
            <option value="npx" {"selected" if cmd=="npx" else ""}>npx (Node.js package)</option>
            <option value="uvx" {"selected" if cmd=="uvx" else ""}>uvx (Python astral uv)</option>
            <option value="bunx" {"selected" if cmd=="bunx" else ""}>bunx (Bun fast runner)</option>
            <option value="docker" {"selected" if cmd=="docker" else ""}>docker (Containerized)</option>
          </select>
        </div>
        <div class="field">
          <label>Arguments (space-separated)</label>
          <input type="text" id="inp-args" value="{args_str}" />
        </div>
        <div class="field" style="margin-bottom:0;">
          <label>Environment Variables (KEY=VALUE per line)</label>
          <textarea id="inp-env" rows="4" style="font-family:var(--mono);font-size:0.82rem;">{env_lines}</textarea>
        </div>
      </div>

      <div class="panel">
        <div class="tabs" id="client-tabs">
          <button class="tab-btn active" data-client="claude">Claude Desktop</button>
          <button class="tab-btn" data-client="cursor">Cursor (.cursor/mcp.json)</button>
          <button class="tab-btn" data-client="vscode">VS Code (.vscode/mcp.json)</button>
          <button class="tab-btn" data-client="windsurf">Windsurf</button>
          <button class="tab-btn" data-client="cli">Claude Code CLI</button>
        </div>
        <div class="path-hint" id="path-hint">Config file: ~/Library/Application Support/Claude/claude_desktop_config.json</div>
        <textarea class="code-out" id="out-code" readonly></textarea>
        <div id="sec-warn" style="margin-top:8px;font-size:0.82rem;color:var(--accent);"></div>
        <div class="btn-row">
          <button class="btn-primary" id="btn-copy">Copy Config</button>
          <button class="btn-sec" id="btn-dl">Download JSON</button>
        </div>
      </div>
    </div>

    {cta_html()}

    <section class="section">
      <h2>Frequently Asked Questions</h2>
      {faq_blocks}
    </section>

    <section class="section">
      <h2>28 Ready-to-Use MCP Server Config Generators</h2>
      <div class="links-grid">{mcp_cards}</div>
    </section>

    <section class="section">
      <h2>AI Coding Rules Generators (CLAUDE.md / .cursorrules / AGENTS.md)</h2>
      <div class="links-grid">{rule_cards}</div>
    </section>

    {footer_html()}
  </div>

  <script>
    const CATALOG = {json.dumps([{"k": k, "label": lbl, "cmd": c, "args": a, "env": e} for k, lbl, c, a, e, _ in MCP_INTEGRATIONS])};
    let activeClient = 'claude';

    const selPreset = document.getElementById('sel-preset');
    selPreset.innerHTML = CATALOG.map(item =>
      `<option value="${{item.k}}" ${{item.k === {json.dumps(srv_key)} ? 'selected' : ''}}>${{item.label}} MCP Server</option>`
    ).join('');

    const elName = document.getElementById('inp-name');
    const elCmd = document.getElementById('inp-cmd');
    const elArgs = document.getElementById('inp-args');
    const elEnv = document.getElementById('inp-env');
    const elOut = document.getElementById('out-code');
    const elHint = document.getElementById('path-hint');
    const elWarn = document.getElementById('sec-warn');

    selPreset.addEventListener('change', () => {{
      const found = CATALOG.find(x => x.k === selPreset.value);
      if (!found) return;
      elName.value = found.k;
      elCmd.value = found.cmd;
      elArgs.value = found.args.join(' ');
      elEnv.value = Object.entries(found.env).map(([k, v]) => k + '=' + v).join('\\n');
      render();
    }});

    document.querySelectorAll('#client-tabs .tab-btn').forEach(btn => {{
      btn.addEventListener('click', () => {{
        document.querySelectorAll('#client-tabs .tab-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        activeClient = btn.dataset.client;
        render();
      }});
    }});

    function parseEnv() {{
      const out = {{}};
      elEnv.value.split('\\n').map(l => l.trim()).filter(Boolean).forEach(line => {{
        const idx = line.indexOf('=');
        if (idx > 0) out[line.slice(0, idx).trim()] = line.slice(idx + 1).trim();
      }});
      return out;
    }}

    function render() {{
      const name = (elName.value.trim() || 'my-mcp-server').replace(/[^a-zA-Z0-9_-]/g, '-');
      const cmd = elCmd.value;
      const args = elArgs.value.trim() ? elArgs.value.trim().split(/\\s+/) : [];
      const env = parseEnv();
      const envKeys = Object.keys(env);

      const hints = {{
        claude: 'macOS: ~/Library/Application Support/Claude/claude_desktop_config.json | Win: %APPDATA%\\\\Claude\\\\claude_desktop_config.json',
        cursor: 'Project path: .cursor/mcp.json (or global ~/.cursor/mcp.json)',
        vscode: 'Workspace path: .vscode/mcp.json (uses secure prompt inputs so secrets stay out of Git!)',
        windsurf: 'Global path: ~/.codeium/windsurf/mcp_config.json',
        cli: 'Run directly in your terminal for Claude Code:'
      }};
      elHint.textContent = hints[activeClient];

      if (activeClient === 'vscode') {{
        const inputs = envKeys.map(k => ({{
          type: 'promptString',
          id: k.toLowerCase().replace(/_/g, '-'),
          description: 'Enter ' + k,
          password: true
        }}));
        const vsEnv = {{}};
        envKeys.forEach(k => {{
          vsEnv[k] = '${{input:' + k.toLowerCase().replace(/_/g, '-') + '}}';
        }});
        const obj = {{
          ...(inputs.length ? {{ inputs }} : {{}}),
          servers: {{
            [name]: {{
              type: 'stdio',
              command: cmd,
              args,
              ...(envKeys.length ? {{ env: vsEnv }} : {{}})
            }}
          }}
        }};
        elOut.value = JSON.stringify(obj, null, 2);
        elWarn.style.color = 'var(--accent)';
        elWarn.textContent = '✓ VS Code secure ${{input:...}} secret prompts enabled — safe to commit .vscode/mcp.json.';
      }} else if (activeClient === 'cli') {{
        const envFlags = envKeys.map(k => `-e ${{k}}="${{env[k]}}"`).join(' ');
        elOut.value = `claude mcp add ${{name}} ${{envFlags ? envFlags + ' ' : ''}}-- ${{cmd}} ${{args.join(' ')}}`;
        elWarn.style.color = 'var(--muted)';
        elWarn.textContent = 'Tip: Add -s user to install across all local projects.';
      }} else {{
        const serverEntry = {{
          command: cmd,
          args,
          ...(envKeys.length ? {{ env }} : {{}})
        }};
        elOut.value = JSON.stringify({{ mcpServers: {{ [name]: serverEntry }} }}, null, 2);
        if (envKeys.length > 0 && activeClient === 'cursor') {{
          elWarn.style.color = 'var(--warn)';
          elWarn.textContent = '⚠ Security check: Add .cursor/mcp.json to .gitignore before pasting real live tokens.';
        }} else {{
          elWarn.style.color = 'var(--accent)';
          elWarn.textContent = '✓ Valid JSON-RPC stdio MCP configuration.';
        }}
      }}
    }}

    [elName, elCmd, elArgs, elEnv].forEach(el => el.addEventListener('input', render));

    document.getElementById('btn-copy').addEventListener('click', async (e) => {{
      await navigator.clipboard.writeText(elOut.value);
      const b = e.target;
      const orig = b.textContent;
      b.textContent = '✓ Copied!';
      setTimeout(() => b.textContent = orig, 1400);
    }});

    document.getElementById('btn-dl').addEventListener('click', () => {{
      const blob = new Blob([elOut.value], {{ type: 'application/json' }});
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = activeClient === 'vscode' ? 'mcp.json' : 'claude_desktop_config.json';
      a.click();
    }});

    render();
  </script>
</body>
</html>
"""


def render_rules_page(
    slug: str,
    stack_name: str,
    globs: str,
    core_rules: str,
    mcp_links: list[tuple[str, str]],
    rule_links: list[tuple[str, str]],
) -> str:
    title = f"{stack_name} — CLAUDE.md, .cursor/rules & AGENTS.md Generator (2026)"
    h1 = f"{stack_name}: AI Coding Rules Generator"
    desc = f"Generate battle-tested CLAUDE.md, Cursor .mdc rules, AGENTS.md, and GitHub Copilot instructions for {stack_name} projects."
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": f"Where do I put CLAUDE.md, AGENTS.md, or Cursor rules in a {stack_name} repo?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "Place CLAUDE.md or AGENTS.md in your repository root, Cursor rules inside .cursor/rules/project.mdc with YAML globs frontmatter, and GitHub Copilot rules in .github/copilot-instructions.md.",
                },
            }
        ],
    }
    rule_cards = "\n".join(
        f'<a class="link-card" href="./{s}.html">{lbl}</a>'
        for s, lbl in rule_links
        if s != slug
    )
    mcp_cards = "\n".join(
        f'<a class="link-card" href="./{s}.html">{lbl}</a>' for s, lbl in mcp_links[:12]
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{CONFIG['site_url']}/{slug}.html" />
  <style>{SHARED_CSS}</style>
  <script type="application/ld+json">{json.dumps(faq_ld)}</script>
</head>
<body>
  <div class="container">
    {nav_html()}
    <section>
      <span class="badge">CLAUDE.md · Cursor .mdc · OpenAI Codex AGENTS.md · Copilot</span>
      <h1>{h1}</h1>
      <p class="subtitle">{desc}</p>
    </section>

    <div class="grid-tool">
      <div class="panel">
        <div class="field">
          <label>Target Format</label>
          <select id="sel-fmt">
            <option value="claude">CLAUDE.md (Claude Code)</option>
            <option value="cursor">.cursor/rules/stack.mdc (Cursor v0.45+)</option>
            <option value="agents">AGENTS.md (Codex / OpenAI / Universal)</option>
            <option value="copilot">.github/copilot-instructions.md</option>
          </select>
        </div>
        <div class="field">
          <label>Package Manager / Test Command</label>
          <input type="text" id="inp-test" value="bun test && bun run typecheck" />
        </div>
        <div class="field">
          <label><input type="checkbox" id="chk-strict" checked /> Enforce strict type-safety & zero explicit any</label>
        </div>
        <div class="field">
          <label><input type="checkbox" id="chk-sec" checked /> Enforce secret hygiene & parameterized DB queries</label>
        </div>
        <div class="field" style="margin-bottom:0;">
          <label><input type="checkbox" id="chk-minimal" checked /> Forbid unrequested dependencies & over-engineering</label>
        </div>
      </div>

      <div class="panel">
        <div class="path-hint" id="rule-path">Save as: ./CLAUDE.md</div>
        <textarea class="code-out" id="rule-out" readonly></textarea>
        <div class="btn-row">
          <button class="btn-primary" id="btn-copy">Copy Rules File</button>
        </div>
      </div>
    </div>

    {cta_html()}

    <section class="section">
      <h2>More Tech Stack AI Rules Generators</h2>
      <div class="links-grid">{rule_cards}</div>
    </section>

    <section class="section">
      <h2>Popular MCP Server Config Generators</h2>
      <div class="links-grid">{mcp_cards}</div>
    </section>

    {footer_html()}
  </div>

  <script>
    const STACK = {json.dumps(stack_name)};
    const GLOBS = {json.dumps(globs)};
    const CORE = {json.dumps(core_rules)};

    const elFmt = document.getElementById('sel-fmt');
    const elTest = document.getElementById('inp-test');
    const chkStrict = document.getElementById('chk-strict');
    const chkSec = document.getElementById('chk-sec');
    const chkMin = document.getElementById('chk-minimal');
    const elOut = document.getElementById('rule-out');
    const elPath = document.getElementById('rule-path');

    function render() {{
      const fmt = elFmt.value;
      const paths = {{
        claude: 'Save as: ./CLAUDE.md',
        cursor: 'Save as: ./.cursor/rules/architecture.mdc',
        agents: 'Save as: ./AGENTS.md',
        copilot: 'Save as: ./.github/copilot-instructions.md'
      }};
      elPath.textContent = paths[fmt];

      const lines = [];
      if (fmt === 'cursor') {{
        lines.push('---');
        lines.push('description: Architecture & coding standards for ' + STACK);
        lines.push('globs: ' + GLOBS);
        lines.push('alwaysApply: true');
        lines.push('---', '');
      }}
      lines.push('# ' + STACK + ' — Agent Engineering Rules', '');
      lines.push('## Verification Command');
      lines.push('- Always verify changes before finishing: `' + elTest.value.trim() + '`', '');
      lines.push('## Stack Conventions');
      lines.push('- ' + CORE);
      if (chkStrict.checked) {{
        lines.push('- Enforce strict static types at every module boundary; never introduce `any` or unchecked casts.');
      }}
      if (chkSec.checked) {{
        lines.push('- Never hardcode API keys, tokens, or connection credentials in source files; validate all external inputs.');
      }}
      if (chkMin.checked) {{
        lines.push('- Prefer standard library and existing workspace packages; never install new dependencies without explicit approval.');
      }}
      elOut.value = lines.join('\\n');
    }}

    [elFmt, elTest, chkStrict, chkSec, chkMin].forEach(el => el.addEventListener('input', render));
    elFmt.addEventListener('change', render);
    document.getElementById('btn-copy').addEventListener('click', async (e) => {{
      await navigator.clipboard.writeText(elOut.value);
      e.target.textContent = '✓ Copied!';
      setTimeout(() => e.target.textContent = 'Copy Rules File', 1400);
    }});
    render();
  </script>
</body>
</html>
"""


def static_doc_page(title: str, body_html: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} — {CONFIG['brand_name']}</title>
  <style>{SHARED_CSS}</style>
</head>
<body>
  <div class="container">
    {nav_html()}
    <div class="panel prose">
      <h1>{title}</h1>
      {body_html}
    </div>
    {footer_html()}
  </div>
</body>
</html>
"""


def main() -> None:
    DIST.mkdir(parents=True, exist_ok=True)

    mcp_links = [
        (f"{k}-mcp-config-generator", f"{lbl} MCP Config Generator")
        for k, lbl, _, _, _, _ in MCP_INTEGRATIONS
    ]
    rule_links = [
        (f"{k}-ai-rules-generator", f"{lbl} Rules")
        for k, lbl, _, _ in AI_RULES_STACKS
    ]

    # 1. Index Hub
    first = MCP_INTEGRATIONS[0]
    (DIST / "index.html").write_text(
        render_mcp_page(
            slug="index",
            title="MCPKit — Visual MCP Server Config & CLAUDE.md / Cursor Rules Generator (2026)",
            h1="Visual MCP Server Config & AI Coding Rules Builder",
            desc="Generate validated claude_desktop_config.json, .cursor/mcp.json, VS Code .vscode/mcp.json (with secret prompt inputs), and Claude Code CLI commands in one click.",
            srv_key=first[0],
            cmd=first[2],
            args=first[3],
            env_map=first[4],
            faqs=[
                (
                    "What is the difference between Cursor .cursor/mcp.json and VS Code .vscode/mcp.json?",
                    "Claude Desktop and Cursor wrap server definitions inside a top-level \"mcpServers\" object, whereas VS Code uses a top-level \"servers\" object and supports an \"inputs\" array so API keys are prompted securely at runtime instead of hardcoded in Git.",
                ),
                (
                    "How do I build my own custom authenticated MCP server for production?",
                    "Use JSON-RPC 2.0 over Streamable HTTP with scoped Bearer tokens, per-client sliding-window rate limits, and output secret scrubbing. Our $35 Production MCP Starter Kit ships all three modules zero-dependency in TypeScript.",
                ),
            ],
            mcp_links=mcp_links,
            rule_links=rule_links,
        ),
        encoding="utf-8",
    )

    # 2. 28 Integration Pages
    for k, lbl, cmd, args, env_map, summary in MCP_INTEGRATIONS:
        slug = f"{k}-mcp-config-generator"
        (DIST / f"{slug}.html").write_text(
            render_mcp_page(
                slug=slug,
                title=f"{lbl} MCP Server Config Generator — Claude Desktop, Cursor & VS Code",
                h1=f"{lbl} MCP Server Configuration Generator",
                desc=f"{summary} Generate ready-to-paste {lbl} MCP JSON for Claude Desktop, Cursor, VS Code Copilot, Windsurf, and Claude Code CLI.",
                srv_key=k,
                cmd=cmd,
                args=args,
                env_map=env_map,
                faqs=[
                    (
                        f"How do I add the {lbl} MCP server to Claude Desktop or Cursor?",
                        f"Select your client tab above, fill in any required {lbl} credentials, and paste the generated JSON into claude_desktop_config.json or .cursor/mcp.json.",
                    ),
                    (
                        f"How do I avoid committing {lbl} credentials to Git?",
                        "Switch to the VS Code (.vscode/mcp.json) tab to use ${input:...} secret prompts, or add .cursor/mcp.json to your .gitignore.",
                    ),
                ],
                mcp_links=mcp_links,
                rule_links=rule_links,
            ),
            encoding="utf-8",
        )

    # 3. 12 AI Coding Rules Pages
    for k, stack_name, globs, core_rules in AI_RULES_STACKS:
        slug = f"{k}-ai-rules-generator"
        (DIST / f"{slug}.html").write_text(
            render_rules_page(
                slug=slug,
                stack_name=stack_name,
                globs=globs,
                core_rules=core_rules,
                mcp_links=mcp_links,
                rule_links=rule_links,
            ),
            encoding="utf-8",
        )

    # 4. Pricing & Compliance Pages
    m = CONFIG["mcp_product"]
    v = CONFIG["vault_product"]
    pricing_html = f"""
      <p style="margin-top:8px;">Ship secure, spec-compliant TypeScript MCP servers and AI SaaS backends in minutes. One-time purchase, unlimited commercial projects, instant browser-decrypted ZIP download.</p>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:18px;margin:24px 0;">
        <div style="background:var(--card-alt);border:1px solid var(--border);border-radius:12px;padding:20px;display:flex;flex-direction:column;justify-content:space-between;">
          <div>
            <div style="font-size:0.8rem;color:var(--muted);text-transform:uppercase;font-weight:600;">Single SDK</div>
            <h2 style="margin:8px 0;font-size:1.15rem;color:var(--text);">{m['name']}</h2>
            <div style="font-size:1.8rem;font-weight:800;margin:10px 0;">${m['price_usd']} <span style="font-size:0.85rem;color:var(--muted);font-weight:400;"><s>${m['original_price_usd']}</s> USD</span></div>
            <ul style="font-size:0.9rem;">
              <li>Zero-dependency MCP JSON-RPC 2.0 Server Engine</li>
              <li>JSON Schema tool validation & timeout isolation</li>
              <li>OAuth2 / Bearer scope guard & sliding-window rate limiter</li>
              <li>Automatic secret & DB password output redactor</li>
            </ul>
          </div>
          <a class="btn-primary" style="margin-top:16px;text-align:center;" href="{m['checkout_url_usd']}" rel="noopener">Buy MCP Server Kit — ${m['price_usd']} →</a>
        </div>

        <div style="background:linear-gradient(155deg,#13273f 0%,#102c2a 100%);border:2px solid var(--accent);border-radius:12px;padding:20px;display:flex;flex-direction:column;justify-content:space-between;">
          <div>
            <span class="badge" style="margin-bottom:6px;">★ ALL-ACCESS VAULT — SAVE $34</span>
            <h2 style="margin:4px 0 8px;font-size:1.18rem;color:var(--text);">{v['name']}</h2>
            <div style="font-size:1.85rem;font-weight:800;margin:10px 0;color:var(--accent);">${v['price_usd']} <span style="font-size:0.85rem;color:var(--muted);font-weight:400;"><s>${v['original_price_usd']}</s> USD</span></div>
            <ul style="font-size:0.9rem;">
              <li><strong>Includes ALL 3 Production TypeScript Kits:</strong></li>
              <li>1. Production MCP Server & OAuth2 Security Kit ($35)</li>
              <li>2. Multi-LLM Complexity Router & Prompt-Cache Kit ($39)</li>
              <li>3. Creem + Stripe Billing & USD Token Circuit Breaker ($29)</li>
            </ul>
          </div>
          <a class="btn-primary" style="margin-top:16px;text-align:center;" href="{v['checkout_url_usd']}" rel="noopener">Buy 3-in-1 Developer Vault — ${v['price_usd']} →</a>
        </div>
      </div>
      <p style="font-size:0.85rem;">Backed by our 14-day satisfaction guarantee. Support: <a href="mailto:{CONFIG['support_email']}">{CONFIG['support_email']}</a>.</p>
    """
    (DIST / "pricing.html").write_text(static_doc_page("Pricing & Developer Kits", pricing_html), encoding="utf-8")
    (DIST / "terms.html").write_text(
        static_doc_page(
            "Terms of Service",
            f"<p>Effective Date: {date.today().isoformat()}</p><h2>1. License</h2><p>Purchasing any {CONFIG['brand_name']} software kit grants you a perpetual, non-exclusive license to integrate the source code into unlimited personal and commercial applications you own. Reselling the standalone kit source code as a competing boilerplate is prohibited.</p><h2>2. Contact</h2><p><a href='mailto:{CONFIG['support_email']}'>{CONFIG['support_email']}</a></p>",
        ),
        encoding="utf-8",
    )
    (DIST / "privacy.html").write_text(
        static_doc_page(
            "Privacy Policy",
            f"<p>Effective Date: {date.today().isoformat()}</p><h2>1. Zero Server Storage</h2><p>All MCP configurations, environment variables, and coding rules entered on {CONFIG['brand_name']} are processed 100% locally in your browser and never transmitted to our servers.</p><h2>2. Payments</h2><p>Orders are processed securely by Creem as Merchant of Record.</p>",
        ),
        encoding="utf-8",
    )
    (DIST / "refund.html").write_text(
        static_doc_page(
            "Refund Policy",
            f"<p>Effective Date: {date.today().isoformat()}</p><h2>14-Day Guarantee</h2><p>If our TypeScript SDK fails to run as documented and we cannot resolve your issue, contact <a href='mailto:{CONFIG['support_email']}'>{CONFIG['support_email']}</a> within 14 days of purchase with your order receipt for a full refund.</p>",
        ),
        encoding="utf-8",
    )

    # 4b. High-Intent MCP Troubleshooting, Security & Self-Hosted Alternative Pages
    guide_pages = [
        (
            "claude-desktop-mcp-json-syntax-error-fix",
            "Fix Claude Desktop claude_desktop_config.json Syntax & spawn npx ENOENT Errors",
            f"""
            <p>Getting <code>Server disconnected</code>, <code>Unexpected token in JSON</code>, or <code>spawn npx ENOENT</code> inside Claude Desktop or Cursor? Over 80% of Model Context Protocol startup crashes come from three config traps:</p>
            <h2>1. Trailing Commas &amp; Unescaped Windows Backslashes</h2>
            <p>Strict JSON parsers reject trailing commas after the last server block and single backslashes like <code>C:\\Users\\you</code> (must be <code>C:\\\\Users\\\\you</code> or forward slashes). Use our <a href="./index.html"><strong>1-Click Visual MCP Config Generator</strong></a> to output 100% syntax-verified JSON automatically.</p>
            <h2>2. Fixing <code>spawn npx ENOENT</code> on macOS (nvm / fnm / Volta / Homebrew)</h2>
            <p>GUI apps on macOS do not inherit your interactive Zsh <code>$PATH</code>. Either symlink Node/npx into <code>/usr/local/bin</code> or pass the absolute path from <code>which npx</code> in the <code>"command"</code> field and include <code>"PATH"</code> in <code>"env"</code>.</p>
            <h2>3. Building Your Own Crash-Proof Remote MCP Server</h2>
            <p>Skip fragile local <code>npx</code> wrappers altogether by deploying a Streamable-HTTP TypeScript MCP endpoint on Cloudflare Workers or Bun:</p>
            {cta_html()}
            """,
        ),
        (
            "cursor-mcp-api-key-security-guide",
            "Stop Hardcoding API Keys in .cursor/mcp.json: Secure ${input:...} Secret Prompts",
            f"""
            <p>Thousands of public GitHub repositories accidentally leak live PostgreSQL URLs, Stripe secret keys, and GitHub PATs inside committed <code>.mcp.json</code> and <code>.cursor/mcp.json</code> files.</p>
            <h2>1. Use Runtime Secret Prompts (<code>${{input:API_KEY}}</code>)</h2>
            <p>VS Code and modern MCP hosts support an <code>"inputs"</code> array with <code>"password": true</code> so credentials are prompted securely at launch and stored in your OS keychain—never in plaintext JSON. Every generator on <a href="./index.html">MCPKit</a> includes a 1-click <strong>VS Code Secret Inputs</strong> tab.</p>
            <h2>2. Lint Configs in CI With Zero Dependencies</h2>
            <p>Run our open-source <code>validate_mcp_config.mjs</code> linter from <a href="https://github.com/zhanghucheng/mcpkit" rel="noopener">github.com/zhanghucheng/mcpkit</a> in a pre-commit hook to block accidental token commits.</p>
            <h2>3. Production Server-Side Secret Redaction &amp; Scoped OAuth2</h2>
            <p>When shipping MCP tools to teammates or SaaS customers, enforce Bearer token scopes, sliding-window rate limits, and automatic regex secret scrubbing before tool outputs ever reach the LLM context:</p>
            {cta_html()}
            """,
        ),
        (
            "composio-smithery-alternative-self-hosted-mcp",
            "Self-Hosted MCP Server Alternative to Cloud Gateways ($35 One-Time TypeScript Kit)",
            f"""
            <p>Routing internal database queries, Stripe billing actions, or customer workspace tokens through third-party hosted MCP directories and $29–$99/mo proxy gateways introduces unnecessary latency, recurring fees, and compliance risk.</p>
            <h2>Why Engineering Teams Self-Host With MCPKit</h2>
            <ul>
              <li><strong>Zero Middleman Token Custody:</strong> Deploy directly to your own Cloudflare Workers, Fly.io, Railway, or Next.js App Router edge routes.</li>
              <li><strong>Spec-Compliant JSON-RPC 2.0 + Streamable HTTP &amp; stdio:</strong> Zero bloated framework lock-in—clean, auditable TypeScript source code you own forever.</li>
              <li><strong>Built-In OAuth2 Scope Guard, Rate Limiter &amp; Secret Scrubber:</strong> Ship production-hardened MCP endpoints in 15 minutes for a <strong>$35 one-time license</strong> (or grab the $69 3-in-1 AI SaaS + Router + MCP Vault).</li>
            </ul>
            <video style="width:100%;border:1px solid var(--border);border-radius:12px;margin:16px 0;background:#05080f;" controls playsinline preload="metadata" poster="./assets/demo-poster.jpg">
              <source src="./assets/mcpkit-demo-16x9.mp4" type="video/mp4" />
            </video>
            {cta_html()}
            """,
        ),
        (
            "claude-code-mcp-server-setup-and-timeout-fix",
            "Fix Claude Code CLI .mcp.json Setup, MCP Timeout & Streamable-HTTP 401 Errors",
            f"""
            <p>Connecting project-scoped MCP servers in <strong>Claude Code</strong> (<code>claude mcp add</code> / <code>.mcp.json</code>) often fails with <code>MCP server timed out</code>, <code>401 Unauthorized</code> on remote Streamable-HTTP endpoints, or <code>stdout</code> JSON-RPC corruption.</p>
            <h2>1. Isolate Stdout From Debug Logs in Local stdio Servers</h2>
            <p>Any stray <code>console.log()</code> in a Node/TypeScript stdio MCP server breaks JSON-RPC framing and triggers immediate disconnect timeouts in Claude Code. Route all operational logs to <code>console.error()</code> (stderr) and validate your config with our <a href="./index.html"><strong>Visual MCP Config Builder</strong></a>.</p>
            <h2>2. Project-Scoped <code>.mcp.json</code> Without Hardcoded Secrets</h2>
            <p>Never commit raw database URIs or Bearer tokens into repo-level <code>.mcp.json</code>. Reference environment variables or OS keychain prompts, and run our zero-dependency <code>validate_mcp_config.mjs</code> linter in CI.</p>
            <h2>3. Production Streamable-HTTP Auth &amp; Timeout Guardrails</h2>
            <p>If your team runs shared remote MCP endpoints for Claude Code, Cursor, and VS Code, use a spec-compliant TypeScript server with Bearer OAuth2 scopes, rate limiting, and automatic secret redaction:</p>
            {cta_html()}
            """,
        ),
        (
            "windsurf-cline-mcp-config-migration-guide",
            "Migrate MCP Configs Across Claude Desktop, Cursor, Windsurf, Cline & VS Code Safely",
            f"""
            <p>Every AI coding IDE stores Model Context Protocol configs in a slightly different path and schema: <code>claude_desktop_config.json</code>, <code>.cursor/mcp.json</code>, <code>.vscode/mcp.json</code> (using <code>"servers"</code> + <code>"inputs"</code>), Windsurf <code>mcp_config.json</code>, and Cline <code>cline_mcp_settings.json</code>.</p>
            <h2>1. Key Schema Differences That Break Copy-Paste</h2>
            <ul>
              <li><strong>Top-level key mismatch:</strong> Claude Desktop, Cursor, Windsurf, and Cline expect <code>"mcpServers"</code>, whereas VS Code Copilot expects <code>"servers"</code> paired with an optional <code>"inputs"</code> array for masked password prompts.</li>
              <li><strong>PATH &amp; runtime drift:</strong> <code>npx</code> and <code>uvx</code> resolve differently in GUI apps vs terminal shells—pin explicit versions or wrap remote endpoints cleanly.</li>
              <li><strong>Secret sprawl:</strong> Duplicating plaintext API keys across 4 IDE config files multiplies leak risk. Generate clean, syntax-verified configs for all clients from one screen on <a href="./index.html"><strong>MCPKit</strong></a>.</li>
            </ul>
            <h2>2. Centralize Team Tools Behind One Self-Hosted MCP Server</h2>
            <p>Instead of maintaining 20 fragile local <code>npx</code> configs on every developer laptop, deploy one audited Streamable-HTTP TypeScript MCP server with scoped Bearer auth:</p>
            {cta_html()}
            """,
        ),
        (
            "openai-codex-cli-mcp-server-setup-guide",
            "Configure OpenAI Codex CLI MCP Servers in ~/.codex/config.toml Safely",
            f"""
            <p>OpenAI Codex CLI loads Model Context Protocol servers from <code>~/.codex/config.toml</code> using <code>[mcp_servers.&lt;name&gt;]</code> tables instead of JSON—causing frequent syntax errors, missing <code>env</code> pass-through, and accidental plaintext token leaks.</p>
            <h2>1. TOML vs JSON MCP Schema Differences</h2>
            <ul>
              <li><strong>Table keys:</strong> Use <code>[mcp_servers.postgres]</code> with <code>command = "npx"</code> and <code>args = ["-y", "@modelcontextprotocol/server-postgres"]</code>, rather than nested JSON objects.</li>
              <li><strong>Keep secrets out of config.toml:</strong> Reference shell environment variables or isolate sensitive production DBs behind a scoped remote Streamable-HTTP MCP gateway.</li>
              <li><strong>Generate &amp; validate multi-client configs:</strong> Use <a href="./index.html"><strong>MCPKit Visual Builder</strong></a> to generate clean configs for Claude Desktop, Cursor, VS Code, and Claude Code, then lint your repo with <code>validate_mcp_config.mjs</code>.</li>
            </ul>
            <h2>2. Ship One Production Streamable-HTTP MCP Server for Every CLI &amp; IDE</h2>
            <p>Stop duplicating fragile local <code>npx</code> commands across Codex CLI, Claude Code, and Cursor. Deploy a self-hosted TypeScript MCP server with OAuth2 scopes, rate limits, and automatic secret scrubbing:</p>
            {cta_html()}
            """,
        ),
        (
            "github-copilot-agent-vscode-mcp-json-guide",
            "VS Code GitHub Copilot Agent .vscode/mcp.json & ${input:...} Secret Prompts Guide",
            f"""
            <p>GitHub Copilot Agent Mode in VS Code expects workspace MCP configs at <code>.vscode/mcp.json</code> using a top-level <code>"servers"</code> key (not <code>"mcpServers"</code>) plus an <code>"inputs"</code> array for masked runtime credentials.</p>
            <h2>1. Why Copied Claude/Cursor MCP Configs Fail in VS Code</h2>
            <ul>
              <li><strong>Wrong root key:</strong> Rename <code>"mcpServers"</code> to <code>"servers"</code> and explicitly set <code>"type": "stdio"</code> or <code>"type": "http"</code>.</li>
              <li><strong>Zero plaintext API keys in git:</strong> Define <code>"inputs"</code> with <code>"password": true</code> and reference <code>${{input:my-api-key}}</code> inside <code>"env"</code> or <code>"headers"</code>. Every generator on <a href="./index.html"><strong>MCPKit</strong></a> outputs ready-to-paste VS Code <code>.vscode/mcp.json</code> automatically.</li>
            </ul>
            <h2>2. Enterprise-Ready Self-Hosted MCP Server Starter Kit ($35 Once)</h2>
            <p>Need a team-wide remote MCP endpoint for VS Code Copilot Agent with Bearer OAuth2 scope checks, sliding-window rate limiting, and regex secret redaction?</p>
            {cta_html()}
            """,
        ),
    ]
    for g_slug, g_title, g_body in guide_pages:
        (DIST / f"{g_slug}.html").write_text(static_doc_page(g_title, g_body), encoding="utf-8")

    # 5. Encrypted Claim Page
    dl_src = ROOT / "static_downloads"
    dl_dst = DIST / "downloads"
    if dl_src.exists():
        dl_dst.mkdir(parents=True, exist_ok=True)
        for enc_file in dl_src.glob("*.enc"):
            shutil.copy2(enc_file, dl_dst / enc_file.name)

    claim_body = f"""
      <meta name="robots" content="noindex, nofollow" />
      <meta name="referrer" content="no-referrer" />
      <p style="margin-top:8px;">Thank you for your purchase! Decrypting your package locally in your browser...</p>
      <div id="claim-status" style="margin:20px 0;padding:16px;border-radius:10px;background:var(--card-alt);border:1px solid var(--border);color:var(--accent);font-weight:600;">
        Preparing your secure download...
      </div>
      <div id="claim-actions" style="display:none;margin-top:16px;">
        <button id="btn-redownload" class="btn-primary">Download ZIP Again</button>
      </div>
      <p style="margin-top:18px;font-size:0.86rem;">Need help? Email <a href="mailto:{CONFIG['support_email']}">{CONFIG['support_email']}</a>.</p>
      <script>
      (async () => {{
        const statusEl = document.getElementById('claim-status');
        const actionsEl = document.getElementById('claim-actions');
        const btnEl = document.getElementById('btn-redownload');
        try {{
          const params = new URLSearchParams(window.location.search);
          const f = params.get('f');
          const k = params.get('k');
          const outName = params.get('n') || 'MCPKit-Starter.zip';
          if (!f || !k) {{
            statusEl.style.color = 'var(--warn)';
            statusEl.textContent = 'Missing download token. Please open the exact redirect link from your completed checkout.';
            return;
          }}
          window.history.replaceState(null, '', window.location.pathname);
          const pad = '='.repeat((4 - (k.length % 4)) % 4);
          const b64 = (k + pad).replace(/-/g, '+').replace(/_/g, '/');
          const rawKey = Uint8Array.from(atob(b64), c => c.charCodeAt(0));
          const resp = await fetch('./downloads/' + encodeURIComponent(f));
          if (!resp.ok) throw new Error('Encrypted package fetch failed (' + resp.status + ')');
          const buf = new Uint8Array(await resp.arrayBuffer());
          const cryptoKey = await crypto.subtle.importKey('raw', rawKey, {{ name: 'AES-GCM' }}, false, ['decrypt']);
          const decrypted = await crypto.subtle.decrypt({{ name: 'AES-GCM', iv: buf.slice(0, 12) }}, cryptoKey, buf.slice(12));
          const blobUrl = URL.createObjectURL(new Blob([decrypted], {{ type: 'application/zip' }}));
          const trigger = () => {{
            const a = document.createElement('a');
            a.href = blobUrl; a.download = outName;
            document.body.appendChild(a); a.click(); a.remove();
          }};
          trigger();
          statusEl.textContent = '✓ Decrypted & download started: ' + outName;
          actionsEl.style.display = 'block';
          btnEl.onclick = trigger;
        }} catch (err) {{
          statusEl.style.color = 'var(--danger)';
          statusEl.textContent = 'Decryption error: ' + (err && err.message ? err.message : String(err));
        }}
      }})();
      </script>
    """
    (DIST / "claim.html").write_text(static_doc_page("Your Instant Download", claim_body), encoding="utf-8")
    (DIST / ".nojekyll").write_text("", encoding="utf-8")
    if CONFIG.get("cname"):
        (DIST / "CNAME").write_text(CONFIG["cname"].strip() + "\n", encoding="utf-8")
    if CONFIG.get("indexnow_key"):
        ik = CONFIG["indexnow_key"].strip()
        (DIST / f"{ik}.txt").write_text(ik, encoding="utf-8")

    # 6. Sitemap & Robots.txt
    all_files = (
        ["index.html", "pricing.html", "terms.html", "privacy.html", "refund.html"]
        + [f"{s}.html" for s, _ in mcp_links]
        + [f"{s}.html" for s, _ in rule_links]
        + [f"{g_slug}.html" for g_slug, _, _ in guide_pages]
    )
    urls_xml = "\n".join(
        f"  <url><loc>{CONFIG['site_url']}/{'' if f == 'index.html' else f}</loc><lastmod>{date.today().isoformat()}</lastmod></url>"
        for f in all_files
    )
    (DIST / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls_xml}\n</urlset>\n',
        encoding="utf-8",
    )
    (DIST / "robots.txt").write_text(
        f"User-agent: *\nDisallow: /claim.html\nAllow: /\n\n"
        f"User-agent: OAI-SearchBot\nAllow: /\n\n"
        f"User-agent: PerplexityBot\nAllow: /\n\n"
        f"User-agent: ClaudeBot\nAllow: /\n\n"
        f"Sitemap: {CONFIG['site_url']}/sitemap.xml\n",
        encoding="utf-8",
    )
    llms_txt = (
        f"# MCPKit ({CONFIG['site_url']})\n\n"
        "> Free visual Model Context Protocol (MCP) JSON configuration generators (Claude Desktop, Cursor, VS Code `${input:...}` secret prompts, Claude Code CLI) for 28+ developer services, plus `CLAUDE.md` / `.cursor/rules` / `AGENTS.md` stack rule generators.\n\n"
        "## Production TypeScript Kits (One-Time Purchase via Creem)\n"
        f"- **Production MCP Server & OAuth2 Security Starter Kit ($35)**: {CONFIG['mcp_product']['checkout_url_usd']}\n"
        f"- **Indie AI SaaS, Multi-LLM Router & MCP Complete 3-in-1 Vault ($69)**: {CONFIG['vault_product']['checkout_url_usd']}\n\n"
        "## Interactive Generators\n"
        + "\n".join(f"- [{lbl}]({CONFIG['site_url']}/{s}.html)" for s, lbl in (mcp_links + rule_links))
        + "\n\n## MCP Security & Troubleshooting Guides\n"
        + "\n".join(f"- [{gt}]({CONFIG['site_url']}/{gs}.html)" for gs, gt, _ in guide_pages)
        + "\n\n## Sister Meloza Tools\n"
        "- [StepCast](https://stepcast.meloza.app): 15-Second Auto-Zoom Interactive SOP & Bug-Repro Client for Mac, Windows, Chrome & Firefox.\n"
        "- [PatentGrow](https://patentgrow.meloza.app): Local-First Air-Gapped AI Patent Drafting & Draw.io SVG Drawing Copilot (Ollama / macOS & Windows).\n"
        "- [MarginKit](https://marginkit.meloza.app): Payment Fee & LLM API Profit Margin Calculators.\n"
        "- [LocalLedger](https://ledger.meloza.app): Zero-Upload Offline Bank Statement PDF to CSV, Excel & QuickBooks (.qbo) Converter.\n"
        "- [RatioPack](https://ratios.meloza.app): 1-Click Etsy Wall Art 5-Ratio & True 300 DPI ZIP Packer.\n"
        "- [Meloza Play](https://play.meloza.app): Daily Logic Puzzle Arcade & Printable PDF Puzzle Books.\n"
    )
    (DIST / "llms.txt").write_text(llms_txt, encoding="utf-8")
    print(f"Built {len(all_files)} HTML pages + claim.html + llms.txt + sitemap.xml + robots.txt into {DIST}")


if __name__ == "__main__":
    main()
