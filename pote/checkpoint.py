"""Checkpoint a dialog section for learning flow and dialog maintenance: review, clean up, re-verify. Read before checkpointing a section; the invoking prompt names it.

notation: /why

### Scope
- unit: one section (heading and its subsections), rarely several; whole dialog: refactoring, other rules, not this skill
- purpose: keep structure, reading order and the context model and user need to follow the section; drop conversational residue
- boundary: from the named section heading(s) down to the invoking prompt; unclear: ask before anything
- start: clean git status, so changes revert; ask user to commit, wait for confirmation before proposing
- commits: user's, unless you're authorized

### Plan, then batches
- plan first: one table (linked message, action) plus design decisions; apply after approval
- batches, stop after each for review: in-place fixes; splits, new cells, exports; notes, headings; deletions    /replacement notes must exist first

### Cleanup
- steps keep their iterations, superseded versions included    /learning flow
- plain fix: fold into the cell it fixes, not a corrected copy below
- prompts and replies: delete; keep decisions, constraints, open questions as short notes in their place; resolved questions → their decision or verification note
- delete duplicates, transient inspection cells, commented-out code; keep doc dumps of unfamiliar APIs    /model's in-context reference
- dojos are katas: keep code and user's prose; fix factual errors only
- output-based checks → `fastcore.test` assertions
- cells needing external resources (browser, extension): `#|eval: false`
- stored outputs exposing personal data: clear
- headings: remove or merge those no longer marking real sections; promote durable conceptual boundaries; repair accidental nesting; keep explanation, implementation, local tests together
- top-to-bottom execution: before deleting, moving or renaming a definition, check later uses; before deleting or replacing a message, check `#_id` links to it

### Template and exports
- dialogs follow `~/prj/TEMPLATE.ipynb`: leave dev-imports cell and final `# export -` section (`ctxusage`, `show_flakes`, `dlg_export`) as they are
- export final versions only; split cells mixing final and superseded code; imports: left to `show_flakes`

### Completion
- report: what changed, link to section, what was and wasn't verified, what Run all needs (free ports, servers, connections)
- done when user runs dialog top to bottom to boundary without errors
"""
