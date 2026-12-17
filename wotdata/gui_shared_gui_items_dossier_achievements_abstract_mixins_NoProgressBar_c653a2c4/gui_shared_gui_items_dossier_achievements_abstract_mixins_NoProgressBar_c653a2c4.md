# gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar runtime API

- Module: gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:09Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "NoProgressBar"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_readLevelUpTotalValue", 
    "_readLevelUpValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/NoProgressBar.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/NoProgressBar.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:09Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
