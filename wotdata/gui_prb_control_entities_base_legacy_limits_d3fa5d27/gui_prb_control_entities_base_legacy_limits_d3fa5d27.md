# gui.prb_control.entities.base.legacy.limits runtime API

- Module: gui.prb_control.entities.base.legacy.limits
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:44Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.legacy.limits

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "LegacyLimits", 
    "LimitsCollection", 
    "TeamIsValid", 
    "VehicleIsValid"
  ]
}

### gui.prb_control.entities.base.legacy.limits.LegacyLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.limits.LimitsCollection"
  ]
}

### gui.prb_control.entities.base.legacy.limits.LimitsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getEntity", 
    "clear", 
    "isMaxCountValid", 
    "isTeamValid", 
    "isTeamsValid", 
    "isVehicleValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.legacy.limits.LimitsCollection._getEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.LimitsCollection"
}

### gui.prb_control.entities.base.legacy.limits.LimitsCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.LimitsCollection"
}

### gui.prb_control.entities.base.legacy.limits.LimitsCollection.isMaxCountValid

- Kind: method
- Signature: (self, team, assigned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.LimitsCollection"
}

### gui.prb_control.entities.base.legacy.limits.LimitsCollection.isTeamValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.LimitsCollection"
}

### gui.prb_control.entities.base.legacy.limits.LimitsCollection.isTeamsValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.LimitsCollection"
}

### gui.prb_control.entities.base.legacy.limits.LimitsCollection.isVehicleValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.LimitsCollection"
}

### gui.prb_control.entities.base.legacy.limits.TeamIsValid

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.AbstractTeamIsValid"
  ]
}

### gui.prb_control.entities.base.legacy.limits.TeamIsValid.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.TeamIsValid"
}

### gui.prb_control.entities.base.legacy.limits.VehicleIsValid

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.IVehicleLimit"
  ]
}

### gui.prb_control.entities.base.legacy.limits.VehicleIsValid.check

- Kind: method
- Signature: (self, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.VehicleIsValid"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.legacy.limits.LegacyLimits — INHERITS → gui.prb_control.entities.base.limits.LimitsCollection (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.limits.LimitsCollection._getEntity (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.limits.LimitsCollection.clear (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.limits.LimitsCollection.isMaxCountValid (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.limits.LimitsCollection.isTeamValid (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.limits.LimitsCollection.isTeamsValid (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.limits.LimitsCollection.isVehicleValid (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.limits.LimitsCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.limits.TeamIsValid — DECLARES_METHOD → gui.prb_control.entities.base.legacy.limits.TeamIsValid.check (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.limits.TeamIsValid — INHERITS → gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.limits.VehicleIsValid — DECLARES_METHOD → gui.prb_control.entities.base.legacy.limits.VehicleIsValid.check (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.limits.VehicleIsValid — INHERITS → gui.prb_control.entities.base.limits.IVehicleLimit (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:44Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
