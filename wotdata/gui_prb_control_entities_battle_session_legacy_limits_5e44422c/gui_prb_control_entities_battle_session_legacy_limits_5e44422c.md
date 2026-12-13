# gui.prb_control.entities.battle_session.legacy.limits runtime API

- Module: gui.prb_control.entities.battle_session.legacy.limits
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:50Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.battle_session.legacy.limits

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BattleSessionLimits", 
    "LimitsCollection", 
    "TeamIsValid", 
    "VehicleIsValid", 
    "VehiclesLevelLimit"
  ]
}

### gui.prb_control.entities.battle_session.legacy.limits.BattleSessionLimits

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

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection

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

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection._getEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection"
}

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection"
}

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isMaxCountValid

- Kind: method
- Signature: (self, team, assigned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection"
}

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isTeamValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection"
}

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isTeamsValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection"
}

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isVehicleValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection"
}

### gui.prb_control.entities.battle_session.legacy.limits.TeamIsValid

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

### gui.prb_control.entities.battle_session.legacy.limits.TeamIsValid.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.TeamIsValid"
}

### gui.prb_control.entities.battle_session.legacy.limits.VehicleIsValid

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

### gui.prb_control.entities.battle_session.legacy.limits.VehicleIsValid.check

- Kind: method
- Signature: (self, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.VehicleIsValid"
}

### gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VehiclesLevelLimit__calculate", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

### gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit._VehiclesLevelLimit__calculate

- Kind: method
- Signature: (self, rosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit"
}

### gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.battle_session.legacy.limits.BattleSessionLimits — INHERITS → gui.prb_control.entities.base.limits.LimitsCollection (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection._getEntity (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.clear (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isMaxCountValid (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isTeamValid (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isTeamsValid (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isVehicleValid (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.limits.TeamIsValid — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.limits.TeamIsValid.check (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.TeamIsValid — INHERITS → gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.limits.VehicleIsValid — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.limits.VehicleIsValid.check (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.VehicleIsValid — INHERITS → gui.prb_control.entities.base.limits.IVehicleLimit (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit._VehiclesLevelLimit__calculate (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit.check (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit — INHERITS → gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:50Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
