# gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification runtime API

- Module: gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:08Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Fortification", 
    "absolute_import", 
    "validators"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification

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

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification", 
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
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/Fortification.py", 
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

- gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification — IMPORTS → gui.shared.gui_items.dossier.achievements.validators (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:08Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
