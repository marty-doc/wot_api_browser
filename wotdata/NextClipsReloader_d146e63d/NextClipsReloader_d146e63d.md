# NextClipsReloader runtime API

- Module: NextClipsReloader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:42Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### NextClipsReloader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 4, 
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
  "owner_class": "NextClipsReloader.GunReloadBoost"
}

### NextClipsReloader.NextClipsReloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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

- 2026-12-13T12:34:42Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
