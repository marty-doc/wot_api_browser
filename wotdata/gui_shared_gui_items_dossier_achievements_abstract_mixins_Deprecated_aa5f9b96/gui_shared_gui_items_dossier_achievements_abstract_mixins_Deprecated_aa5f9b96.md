# gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated runtime API

- Module: gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:07Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Deprecated", 
    "absolute_import", 
    "validators"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "block", 
      "name", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/Deprecated.py", 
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

- gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated — IMPORTS → gui.shared.gui_items.dossier.achievements.validators (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:07Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
