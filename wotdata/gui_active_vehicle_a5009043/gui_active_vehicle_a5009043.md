# gui.active_vehicle runtime API

- Module: gui.active_vehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:38Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.active_vehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AccountCommands", 
    "ActiveVehicleSeasonType", 
    "BigWorld", 
    "SeasonType", 
    "SoftException", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### gui.active_vehicle.ActiveVehicleSeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ActiveVehicleSeasonType__onSetActiveVehSeason", 
    "_ActiveVehicleSeasonType__updateServer", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.active_vehicle.ActiveVehicleSeasonType._ActiveVehicleSeasonType__onSetActiveVehSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.active_vehicle.ActiveVehicleSeasonType", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "requestID", 
      "resultID", 
      "errorStr", 
      "ext"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/active_vehicle.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.active_vehicle.ActiveVehicleSeasonType._ActiveVehicleSeasonType__updateServer

- Kind: method
- Signature: (self, vehTypeDescr, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.active_vehicle.ActiveVehicleSeasonType", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeDescr", 
      "seasonType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/active_vehicle.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.active_vehicle.ActiveVehicleSeasonType.get

- Kind: method
- Signature: (self, vehTypeDescr, defaultSeasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.active_vehicle.ActiveVehicleSeasonType", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeDescr", 
      "defaultSeasonType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/active_vehicle.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.active_vehicle.SeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.active_vehicle.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.active_vehicle.SeasonType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaKind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_constants.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.active_vehicle.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.active_vehicle.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.active_vehicle._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.active_vehicle.ActiveVehicleSeasonType — DECLARES_METHOD → gui.active_vehicle.ActiveVehicleSeasonType._ActiveVehicleSeasonType__onSetActiveVehSeason (Runtime class dictionary)
- gui.active_vehicle.ActiveVehicleSeasonType — DECLARES_METHOD → gui.active_vehicle.ActiveVehicleSeasonType._ActiveVehicleSeasonType__updateServer (Runtime class dictionary)
- gui.active_vehicle.ActiveVehicleSeasonType — DECLARES_METHOD → gui.active_vehicle.ActiveVehicleSeasonType.get (Runtime class dictionary)
- gui.active_vehicle.ActiveVehicleSeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.active_vehicle.SeasonType — DECLARES_METHOD → gui.active_vehicle.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.active_vehicle.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.active_vehicle.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.active_vehicle — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.active_vehicle — IMPORTS → AccountCommands (Runtime module namespace reference)
- gui.active_vehicle — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.active_vehicle — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:38Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 11 relationships.
