# gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest runtime API

- Module: gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:07Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Quest", 
    "absolute_import", 
    "validators"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest — IMPORTS → gui.shared.gui_items.dossier.achievements.validators (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:07Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
