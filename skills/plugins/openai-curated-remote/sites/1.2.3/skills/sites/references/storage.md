# Storage

Check which storage the Site supports before adding a binding. Preserve existing bindings and migrations. Browser storage works for device-local preferences.

## Bindings

Omit unused bindings on new Sites. On an existing Site, omitting a binding preserves it, including on rollback. Set it to `null` only to detach it.

For Cloudflare storage, set only the needed fields in `.openai/hosting.json`. For example, `"d1": "DB"` binds a database and `"r2": "BUCKET"` binds an object bucket. Sites provisions hosted resources. In server code, read the matching binding from `env` in `cloudflare:workers`.

For local Vinext preview, add only the matching entries to the Cloudflare plugin's `config` in `vite.config.ts`. Match the names in the hosting manifest.

```ts
d1_databases: [{ binding: "DB", database_name: "local", database_id: "00000000-0000-4000-8000-000000000000" }],
r2_buckets: [{ binding: "BUCKET", bucket_name: "local" }],
```

For TypeScript, declare the corresponding fields on `Cloudflare.Env` in a project `.d.ts` file, such as `declare namespace Cloudflare { interface Env { DB: D1Database } }`. Use `R2Bucket` for buckets. Restart preview and rebuild after binding changes.

## Schema Changes

1. Add ordered SQL migrations under `drizzle/`, keeping one statement per file or separating statements with `--> statement-breakpoint`. If the Site already uses a migration generator, follow its workflow. Inspect and commit migrations with the source. For a new Vinext Site with migrations, add `await cp(resolve(root, "drizzle"), resolve(outputDirectory, "drizzle"), { recursive: true })` after the manifest copy in `scripts/vite/sites-vite-plugin.ts`. This includes the SQL in source builds.
2. Keep migrations schema-only and bounded. Backfills and seed datasets belong outside migrations. For an ordinary added column, any provided default must be constant; `NOT NULL` requires a non-null constant default. Added references must be nullable with an implicit or explicit null default.
3. After building, apply pending migrations in order to the local preview. Substitute the binding name and SQL path in `node --import ./scripts/sites-env.mjs ./node_modules/wrangler/bin/wrangler.js d1 execute DB --local --config dist/server/wrangler.json --persist-to .wrangler/state --file drizzle/0000_example.sql`. Local and hosted databases are separate.
4. Publish through the shared [workflow](../SKILL.md#workflow). Sites applies hosted migrations before uploading the Worker.

Applied SQL, snapshots, and journal entries are immutable; append new migrations for later changes. A failed deployment can still have applied migrations. Repair an identified failed, unapplied migration before publishing a new version; resolve uncertain migration state before changing history.

Use one statement per D1 `prepare()` call and `batch()` for multiple statements. Do not create or alter migration-owned tables during request handling.
