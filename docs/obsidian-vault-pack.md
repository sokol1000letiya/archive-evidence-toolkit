# Obsidian Research Vault Pack

This pack turns the toolkit's evidence model into a local Obsidian vault. It
keeps the same separation used by the CLI:

```mermaid
flowchart LR
  S[Source note\nletter / ledger / scan] --> O[Operation note\none historical event]
  O --> Y[Year summary\napproved totals]
  S --> R[Review queue\nuncertainty and checks]
```

The vault is plain Markdown first. Community plugins add convenience; they are
not the source of truth. A user can open, search and edit the notes even when
Dataview, Templater or PDF++ are disabled.

## Folder contract

```text
00_Inbox/                 unclassified incoming notes
Sources/                  one note per archival source or letter
Evidence/Operations/      one note per historical operation
Summaries/Years/          annual totals and interpretation
Reviews/                  unresolved readings and verification decisions
Templates/                note templates
Dashboard/                Dataview/Bases views
Scans/                    local PDFs; never commit unpublished scans
Attachments/              local images and supporting files
```

## Naming and links

- Use stable IDs: `SRC-I47-0001`, `OP-1812-04-001`, `YEAR-1812`.
- Keep the original PDF filename unchanged.
- Put page-level locators in every evidence row, for example
  `[PDF p. 12](../Scans/<original-filename>.pdf#page=12)` after copying the
  user's local scan into the vault.
- Link a source note to an operation with `operation_id` and an Obsidian link;
  do not merge repeated copies into one source note.
- A year summary may aggregate only `review_status: approved` operations and
  must state its aggregation rule.

## Plugin tiers

### No plugin required

Enable Obsidian core **Properties**, **Templates**, **Bookmarks**, **Canvas**,
**Search**, and **Bases** as needed. The vault remains readable without them.

### Recommended community plugins

- **Dataview** (`dataview`) — generates tables and grouped lists from YAML
  properties. Use read-only queries for dashboards.
- **Templater** (`templater-obsidian`) — inserts IDs and dates into templates.
  Keep JavaScript execution disabled unless the user trusts the template.
- **PDF++** (`pdf-plus` / plugin name may vary in the Community Plugins store) —
  improves page/selection links and PDF annotations. Treat it as optional and
  verify the plugin ID in the current store before installation.

Do not make the vault depend on an AI plugin. ChatGPT/MCP may generate a draft
outside the vault, but a human must save, review and approve the Markdown note.

## Safe onboarding

1. Install Obsidian and create a new local vault.
2. Copy the contents of `obsidian-vault/` from this repository into that vault.
3. Keep `Scans/` outside Git or add it to `.gitignore`.
4. Enable core plugins first; add Dataview/Templater/PDF++ only if needed.
5. Test the dashboard on the included synthetic notes.
6. Replace synthetic notes with the user's own records only after checking the
   naming and locator conventions.

Obsidian is the user's local evidence workspace. The toolkit does not upload or
publish a vault, and the MCP adapter is not allowed to traverse outside its
configured local root.

## Official references

- [Obsidian Properties](https://obsidian.md/help/properties)
- [Obsidian core plugins](https://obsidian.md/help/plugins)
- [Dataview](https://github.com/blacksmithgu/obsidian-dataview)
- [Templater](https://github.com/SilentVoid13/Templater)
- [PDF++ documentation](https://ryotaushio.github.io/obsidian-pdf-plus/)
