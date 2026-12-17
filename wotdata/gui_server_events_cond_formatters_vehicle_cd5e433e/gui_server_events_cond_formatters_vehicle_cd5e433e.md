# gui.server_events.cond_formatters.vehicle runtime API

- Module: gui.server_events.cond_formatters.vehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:06Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.server_events.cond_formatters.vehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "EmptyMissionsFormatter", 
    "MissionsBattleConditionsFormatter", 
    "MissionsVehicleConditionsFormatter", 
    "_CustomizationFormatter"
  ]
}

### gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey", 
    "_getTitle"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter"
  ]
}

### gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter._getDescription

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter._getTitle

- Kind: method
- Signature: (cls, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "format", 
    "getConditionFormatter"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

### gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter._getFormattedField

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter._packCondition

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter._packConditions

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter.format

- Kind: method
- Signature: (self, conditions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "conditions", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter.getConditionFormatter

- Kind: method
- Signature: (self, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.vehicle.MissionsVehicleConditionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter"
  ]
}

### gui.server_events.cond_formatters.vehicle._CustomizationFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter — INHERITS → gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter.getConditionFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter — INHERITS → gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.vehicle.MissionsVehicleConditionsFormatter — INHERITS → gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.vehicle._CustomizationFormatter — INHERITS → gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:06Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
