# gui.prb_control.entities.battle_session.legacy.limits runtime API

- Module: gui.prb_control.entities.battle_session.legacy.limits
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:10Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.battle_session.legacy.limits

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 0, 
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
  "attribute_count": 6, 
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
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isMaxCountValid

- Kind: method
- Signature: (self, team, assigned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "assigned"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isTeamValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isTeamsValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isVehicleValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.limits.TeamIsValid

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.TeamIsValid", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rosters", 
      "team", 
      "teamLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.limits.VehicleIsValid

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.VehicleIsValid", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rosters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rosters", 
      "team", 
      "teamLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 245, 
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

- 2026-12-17T12:27:10Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
