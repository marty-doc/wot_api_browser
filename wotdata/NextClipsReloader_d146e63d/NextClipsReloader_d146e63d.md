# NextClipsReloader runtime API

- Module: NextClipsReloader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:27Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### NextClipsReloader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "GunReloadBoost", 
    "NextClipsReloader", 
    "absolute_import"
  ]
}

### NextClipsReloader.GunReloadBoost

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_sessionProvider", 
    "onReloadBoost"
  ], 
  "bases": [
    "view_state_component.ViewStateComponent"
  ]
}

### NextClipsReloader.GunReloadBoost.onReloadBoost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NextClipsReloader.GunReloadBoost", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/GunReloadBoost.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NextClipsReloader.NextClipsReloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "GunReloadBoost.GunReloadBoost"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- NextClipsReloader.GunReloadBoost — DECLARES_METHOD → NextClipsReloader.GunReloadBoost.onReloadBoost (Runtime class dictionary)
- NextClipsReloader.GunReloadBoost — INHERITS → view_state_component.ViewStateComponent (Runtime class __bases__)
- NextClipsReloader.NextClipsReloader — INHERITS → GunReloadBoost.GunReloadBoost (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:27Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
