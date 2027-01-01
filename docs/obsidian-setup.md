# Obsidian setup checklist

## 1. Install and create a local vault

1. Install Obsidian from [obsidian.md](https://obsidian.md/).
2. Choose **Create new vault** and select a local folder.
3. Copy the contents of `obsidian-vault/` from this repository into that folder.
4. Open the copied folder as the vault in Obsidian.

Do not open the public repository itself as the working vault if it will contain
private scans. Use a separate local copy and keep `Scans/` and `Attachments/`
outside version control.

## 2. Enable core plugins first

In **Settings → Core plugins**, enable only what you need:

- **Properties** — inspect and edit YAML fields;
- **Templates** — insert the Markdown templates;
- **Search** and **Bookmarks** — find evidence and pin dashboards;
- **Canvas** — map a source/operation/year chain visually;
- **Bases** — make table views from properties where available.

The vault is usable without community plugins.

## 3. Add community plugins only when useful

Install from **Settings → Community plugins → Browse**:

| Plugin | ID | Role | Required? |
|---|---|---|---|
| Dataview | `dataview` | read-only tables and grouped totals | recommended |
| Templater | `templater-obsidian` | dates and stable IDs in templates | optional |
| PDF++ | verify current store ID | page/selection links and PDF annotations | optional |

For Templater, trust only templates you understand: its documentation warns that
arbitrary JavaScript or system commands can be dangerous. For PDF++ verify the
current Community Plugins entry before installing because plugin IDs and release
channels can change.

## 4. Configure the workflow

1. Set `Templates/` as the Templates folder for the core Templates plugin.
2. If using Templater, point it to the same folder and disable automatic scripts
   until the templates have been reviewed.
3. Open `Dashboard/Research Dashboard.md` and confirm that Dataview renders the
   three query blocks.
4. Create new source notes from `Templates/Source.md`, then operation notes from
   `Templates/Operation.md`.
5. Do not mark an operation `approved` until the PDF page, amount, unit and
   duplicate relationship have been checked by a person.

## 5. Connect an AI assistant safely

Give the assistant the prompt pack and a copy of the note schema, not automatic
write access to the whole vault. If using the local MCP adapter, set
`ARCHIVE_EVIDENCE_ROOT` to a dedicated project folder. Export or copy only the
notes you want the assistant to inspect. The assistant may draft a note, but the
human remains responsible for saving, reviewing and approving it.
