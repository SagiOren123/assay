# Subsume map — after swap (this workspace only)

The skill **specs are standalone** — they do not require this map, thermos, sniff, or any catalog row to run. Lanes and rubrics are **inlined** in the specs. This file is only for a future *dotclaude* catalog install.

When the new `code-review` / `pr-review` skills ship into **this** catalog, this is what happens to the current stack. **Do not apply until ship phase is approved.**

Legend: **replace** = flip old off / uninstall; **keep** = separate job (not invoked by the new skills); **ignore** = leave disabled/cached.

---

## code-review (new) absorbs

| Current item | Fate | Notes |
|---|---|---|
| mattpocock `code-review` (live) | **replace** | Dual-axis + full lanes (no depth dial) |
| `ce-code-review` (catalog false) | **replace** (as primary intent) | Ideas stolen into inlined lanes; don’t install both |
| addyosmani `code-review-and-quality` | **replace** (as primary intent) | Axes folded into mid/high checklists in-spec |
| Claude `code-review` plugin | **ignore** | Stay disabled |

## code-review does **not** absorb (remain independent tools)

| Item | Fate | Why |
|---|---|---|
| thermo-nuclear-code-quality-review | **inlined** | Decision lens in `code-review`: patch vs the abstraction the codebase already has, code judo, 1k-line, spaghetti branches, boundary leaks. Skill stays on disk; `code-review` does not invoke it |
| thermo-nuclear-review (bugs) | **keep** | Defect lens covers the overlap; the bug-audit agent stays a separate tool |
| cold-warm-review | **keep** | Optional technique remains separate; high lane has a thin inlined cold/warm |
| OMC / ECC `code-reviewer`, Bugbot, review-security | **keep** | Specialists stay optional; not wired in |
| sniff-detective / minimalist | **keep** | Waste/sufficiency agents stay separate; high has thin inlined triggers |
| verify / verify-this | **keep** | “Does it work?” ≠ review |
| shell-script-review / security-review (deep) | **keep** | Specialists |
| improve-codebase-architecture / deslop | **keep** | Adjacent |

---

## pr-review (new) absorbs

| Current item | Fate | Notes |
|---|---|---|
| Claude `pr-review-toolkit` / ECC `review-pr` | **replace** (as primary intent) | Depth lanes + gh-native threads |
| Claude `code-review` plugin (always-post) | **ignore** | pr-review posts only on ask |

## pr-review does **not** absorb

| Item | Fate | Why |
|---|---|---|
| `make-pr-easy-to-review` | **keep** | History rewrite / heavy tidy stays separate; skim is inlined |
| `get-pr-comments` | **keep** | pr-review uses `gh` directly |
| mattpocock `pr` (body authoring) | **keep** | Authoring ≠ reviewing |
| ce-babysit / ce-resolve-pr-feedback | **keep** | Lifecycle jobs |
| pr-review-canvas / review-and-ship | **keep** | Presentation / pipeline |
| pr-agent / open-code-review / fallow / skylos | **ignore** as installs | Not required; not cited unless user pastes output |

## Pairing

| Concern | Owner |
|---|---|
| Diff quality | Companion **`code-review`**, or pr-review’s **Embedded diff review** |
| CI | `gh pr checks` only |
| History rewrite | Out of scope for pr-review |

---

## Catalog sketch (ship phase only)

1. Add standalone `custom/skills/code-review/SKILL.md` and `custom/skills/pr-review/SKILL.md` (single file each).
2. Point tracker rows at custom sources; `installed: true`.
3. Flip mattpocock `code-review` to `installed: false` (defer old path at bottom).
4. Leave Claude PR plugins disabled; leave thermos/sniff/etc. as independent tools.
5. Do **not** wire the new skills to dispatch those tools.

---

## Naming collision note

Live Claude skill path is `skills/code-review`. The replacement keeps that **name**. During ship, sync overwrites from the new custom source — one identity, new standalone body.
