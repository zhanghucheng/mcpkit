"""
Catalog of 28 high-demand MCP server integrations and 12 AI coding rules stacks for MCPKit programmatic SEO.
"""

MCP_INTEGRATIONS = [
    ("postgres", "PostgreSQL", "npx", ["-y", "@modelcontextprotocol/server-postgres", "postgresql://readonly_user:PASSWORD@localhost:5432/mydb"], {}, "Inspect schemas and run read-only SQL queries safely from Claude, Cursor, or VS Code."),
    ("github", "GitHub", "npx", ["-y", "@modelcontextprotocol/server-github"], {"GITHUB_PERSONAL_ACCESS_TOKEN": "ghp_YOUR_FINE_GRAINED_PAT"}, "Manage pull requests, issues, code search, and repository branches via MCP."),
    ("supabase", "Supabase", "npx", ["-y", "@supabase/mcp-server-supabase@latest", "--read-only", "--project-ref=YOUR_PROJECT_REF"], {"SUPABASE_ACCESS_TOKEN": "sbp_YOUR_PERSONAL_TOKEN"}, "Connect Supabase Postgres, Edge Functions, and RLS migrations to your AI IDE."),
    ("stripe", "Stripe", "npx", ["-y", "@stripe/mcp", "--tools=all"], {"STRIPE_SECRET_KEY": "rk_live_RESTRICTED_READ_KEY"}, "Query Stripe customers, subscriptions, invoices, and payment intents with restricted API keys."),
    ("playwright", "Playwright Browser", "npx", ["-y", "@playwright/mcp@latest", "--headless"], {}, "Give AI coding agents deterministic accessibility-tree browser automation and end-to-end UI testing."),
    ("cloudflare", "Cloudflare Workers & D1", "npx", ["-y", "mcp-remote", "https://observability.mcp.cloudflare.com/sse"], {}, "Inspect Cloudflare Workers logs, KV, R2 buckets, and D1 SQLite databases over MCP."),
    ("slack", "Slack Workspace", "npx", ["-y", "@modelcontextprotocol/server-slack"], {"SLACK_BOT_TOKEN": "xoxb-YOUR-BOT-TOKEN", "SLACK_TEAM_ID": "T01234567"}, "Search channels, summarize incident threads, and post release notifications."),
    ("notion", "Notion Workspace", "npx", ["-y", "@notionhq/notion-mcp-server"], {"OPENAPI_MCP_HEADERS": "{\"Authorization\":\"Bearer ntn_YOUR_INTEGRATION_SECRET\",\"Notion-Version\":\"2022-06-28\"}"}, "Query Notion databases, PRDs, and engineering specs directly inside your editor."),
    ("linear", "Linear Issues", "npx", ["-y", "mcp-remote", "https://mcp.linear.app/sse"], {}, "Read Linear tickets, sprint cycles, and update issue states from Cursor or Claude."),
    ("sqlite", "SQLite Local DB", "uvx", ["mcp-server-sqlite", "--db-path", "./data/app.db"], {}, "Explore local SQLite tables, run analytical queries, and prototype schemas locally."),
    ("redis", "Redis / Upstash", "npx", ["-y", "@modelcontextprotocol/server-redis", "redis://localhost:6379"], {}, "Inspect Redis keys, TTLs, pub/sub streams, and cache hit diagnostics."),
    ("docker", "Docker Containers", "uvx", ["mcp-server-docker"], {}, "Inspect running Docker containers, compose stacks, container logs, and local images."),
    ("kubernetes", "Kubernetes (kubectl)", "npx", ["-y", "mcp-server-kubernetes"], {"KUBECONFIG": "~/.kube/config"}, "Debug Kubernetes pods, deployments, events, and logs with read-only RBAC safety."),
    ("sentry", "Sentry Error Tracking", "npx", ["-y", "@sentry/mcp-server@latest"], {"SENTRY_AUTH_TOKEN": "sntrys_YOUR_TOKEN"}, "Pull production stack traces, release regressions, and issue frequency into your IDE."),
    ("aws", "AWS Cloud & Bedrock", "uvx", ["awslabs.core-mcp-server@latest"], {"AWS_PROFILE": "readonly-dev", "AWS_REGION": "us-east-1"}, "Inspect AWS IAM policies, CloudWatch logs, Lambda functions, and CDK architecture."),
    ("bigquery", "Google BigQuery", "uvx", ["mcp-server-bigquery", "--project", "my-gcp-project", "--location", "US"], {}, "Run dry-run cost-checked analytical SQL queries against Google BigQuery datasets."),
    ("filesystem", "Local Filesystem Sandbox", "npx", ["-y", "@modelcontextprotocol/server-filesystem", "/Users/me/projects/allowed-folder"], {}, "Grant sandboxed directory-scoped file access to Claude Desktop with explicit path allowlists."),
    ("git", "Git Repository History", "uvx", ["mcp-server-git", "--repository", "."], {}, "Inspect git blame, commit diffs, branch history, and bisect regressions."),
    ("brave-search", "Brave Web Search", "npx", ["-y", "@modelcontextprotocol/server-brave-search"], {"BRAVE_API_KEY": "BSA_YOUR_SEARCH_API_KEY"}, "Enable real-time web documentation search and grounded citations in local MCP clients."),
    ("puppeteer", "Puppeteer Headless Chrome", "npx", ["-y", "@modelcontextprotocol/server-puppeteer"], {}, "Capture DOM snapshots, console errors, and responsive screenshots from local dev servers."),
    ("figma", "Figma Design-to-Code", "npx", ["-y", "figma-developer-mcp", "--stdio"], {"FIGMA_API_KEY": "figd_YOUR_PERSONAL_TOKEN"}, "Extract exact Figma auto-layout tokens, spacing, and component variants into React/Tailwind."),
    ("jira", "Atlassian Jira & Confluence", "npx", ["-y", "mcp-remote", "https://mcp.atlassian.com/v1/sse"], {}, "Link Jira epics, acceptance criteria, and Confluence RFCs directly to code PRs."),
    ("shopify", "Shopify Dev & GraphQL", "npx", ["-y", "@shopify/dev-mcp@latest"], {}, "Validate Shopify Admin GraphQL queries, Liquid themes, and Functions schemas."),
    ("mongodb", "MongoDB Atlas", "npx", ["-y", "mongodb-mcp-server", "--readOnly"], {"MDB_MCP_CONNECTION_STRING": "mongodb+srv://readonly:PASS@cluster0.mongodb.net/app"}, "Inspect collection schemas, aggregation pipelines, and index usage safely."),
    ("mysql", "MySQL / PlanetScale", "uvx", ["mcp-server-mysql"], {"MYSQL_HOST": "127.0.0.1", "MYSQL_USER": "readonly", "MYSQL_PASS": "SECRET", "MYSQL_DB": "app"}, "Inspect MySQL InnoDB indexes, EXPLAIN plans, and relational table schemas."),
    ("grafana", "Grafana & Prometheus", "npx", ["-y", "mcp-grafana"], {"GRAFANA_URL": "http://localhost:3000", "GRAFANA_API_KEY": "glsa_YOUR_SERVICE_TOKEN"}, "Query PromQL metrics, Loki logs, and Grafana alert rules during incident response."),
    ("obsidian", "Obsidian Knowledge Vault", "uvx", ["mcp-obsidian"], {"OBSIDIAN_API_KEY": "YOUR_LOCAL_REST_KEY"}, "Search personal markdown notes, backlinks, and daily architecture logs via MCP."),
    ("airtable", "Airtable Bases", "npx", ["-y", "airtable-mcp-server"], {"AIRTABLE_API_KEY": "pat_YOUR_PERSONAL_ACCESS_TOKEN"}, "Query structured Airtable CRM, content calendars, and product roadmaps."),
]

AI_RULES_STACKS = [
    ("nextjs-app-router-typescript", "Next.js 15 App Router + TypeScript", "*.ts, *.tsx", "Server Components by default, 'use client' only at interactive leaves, Zod server-action validation, no raw process.env leaks to client bundles."),
    ("python-fastapi-pydantic", "Python 3.12+ FastAPI + Pydantic v2", "*.py", "Async SQLAlchemy 2.0 sessions, Pydantic v2 ConfigDict strict schemas, pytest + httpx async fixtures, Ruff formatting."),
    ("react-tailwind-shadcn", "React 19 + Tailwind CSS v4 + shadcn/ui", "*.tsx, *.css", "Accessible Radix primitives, semantic CSS variables, zero inline hex colors, keyboard navigation & ARIA compliance."),
    ("cloudflare-workers-hono", "Cloudflare Workers + Hono + D1/KV", "*.ts", "Web Standard Request/Response APIs only (no Node fs/net), parameterized D1 SQL bindings, wrangler.jsonc typed Env."),
    ("supabase-postgres-rls", "Supabase + PostgreSQL Row-Level Security", "*.sql, *.ts", "Mandatory RLS policies on every public table, indexed auth.uid() predicates, declarative SQL migrations."),
    ("rust-axum-tokio", "Rust + Tokio + Axum + SQLx", "*.rs", "Zero unwrap() in request handlers, thiserror domain errors, compile-time checked sqlx::query!, clippy::pedantic clean."),
    ("go-chi-sqlc", "Go 1.24 + Chi/Stdlib Mux + sqlc", "*.go, *.sql", "Explicit context.Context propagation, structured slog logging, table-driven tests, sqlc type-safe queries."),
    ("expo-react-native", "Expo SDK + React Native + TypeScript", "*.tsx, *.ts", "Expo Router file conventions, Reanimated 60fps worklets, safe-area insets, platform-specific haptic & keyboard handling."),
    ("sveltekit-typescript", "Svelte 5 Runes + SvelteKit + TypeScript", "*.svelte, *.ts", "Svelte 5 $state/$derived/$props runes only (no legacy export let), +page.server.ts form actions & progressive enhancement."),
    ("nuxt-vue-typescript", "Nuxt 4 + Vue 3 Composition API + TypeScript", "*.vue, *.ts", "<script setup lang='ts'>, Nitro typed server routes, Pinia/useState SSR hydration safety."),
    ("django-drf-celery", "Django 5 + DRF / Django Ninja + Celery", "*.py", "select_related/prefetch_related N+1 prevention, idempotent Celery tasks withacks_late, atomic transactions."),
    ("nodejs-monorepo-turborepo", "TypeScript Monorepo (Turborepo + Bun/pnpm)", "*.ts, package.json", "Strict workspace boundary imports, shared tsconfig base, deterministic build caching, zero circular package deps."),
]
