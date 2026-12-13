# gui.prb_control.entities.base.unit.cooldown runtime API

- Module: gui.prb_control.entities.base.unit.cooldown
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:48Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.unit.cooldown

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "PrbCooldownManager", 
    "UnitCooldownManager"
  ]
}

### gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

### gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager"
}

### gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager"
}

### gui.prb_control.entities.base.unit.cooldown.UnitCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDefaultCoolDown"
  ], 
  "bases": [
    "gui.prb_control.entities.base.cooldown.PrbCooldownManager"
  ]
}

### gui.prb_control.entities.base.unit.cooldown.UnitCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.cooldown.UnitCooldownManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager — DECLARES_METHOD → gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager — DECLARES_METHOD → gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager.lookupName (Runtime class dictionary)
- gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.prb_control.entities.base.unit.cooldown.UnitCooldownManager — DECLARES_METHOD → gui.prb_control.entities.base.unit.cooldown.UnitCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.cooldown.UnitCooldownManager — INHERITS → gui.prb_control.entities.base.cooldown.PrbCooldownManager (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:48Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
