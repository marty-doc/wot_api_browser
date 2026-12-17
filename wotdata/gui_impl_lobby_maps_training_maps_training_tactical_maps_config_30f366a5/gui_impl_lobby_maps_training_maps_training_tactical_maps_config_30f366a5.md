# gui.impl.lobby.maps_training.maps_training_tactical_maps_config runtime API

- Module: gui.impl.lobby.maps_training.maps_training_tactical_maps_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:08Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "MapConfig", 
    "Point", 
    "ResMgr", 
    "Scenario", 
    "TacticalMapsConfig", 
    "TacticalMapsConfigReader", 
    "Team", 
    "VEHICLE_CLASSES_ORDER", 
    "_BASE_OFFSET", 
    "_POINT_OFFSET", 
    "namedtuple"
  ]
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MapConfig(teams, scenarios)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "scenarios", 
    "teams"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MapConfig object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MapConfig object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig.scenarios

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig"
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig.teams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig"
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Point(id, textKeys, position, tooltipImage, isLeft)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "isLeft", 
    "position", 
    "textKeys", 
    "tooltipImage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Point object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Point object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point"
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.isLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point"
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point"
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.textKeys

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point"
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.tooltipImage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point"
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Scenario(team, vehicleType)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "team", 
    "vehicleType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Scenario object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Scenario object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario.team

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario"
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario.vehicleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario"
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getMapConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfig.getMapConfig

- Kind: method
- Signature: (self, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "geometryName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_tactical_maps_config.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "readXml"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfigReader.readXml

- Kind: method
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfigReader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_tactical_maps_config.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Team(position, tooltipImage, isLeft, scenarioPoints)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isLeft", 
    "position", 
    "scenarioPoints", 
    "tooltipImage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Team object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Team object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.isLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team"
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team"
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.scenarioPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team"
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.tooltipImage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team"
}

### gui.impl.lobby.maps_training.maps_training_tactical_maps_config.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig._asdict (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig._make (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig._replace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig.scenarios (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig.teams (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.MapConfig — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point._asdict (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point._make (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point._replace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.id (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.isLeft (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.position (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.textKeys (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point.tooltipImage (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Point — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario._asdict (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario._make (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario._replace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario.team (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario.vehicleType (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Scenario — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfigReader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfigReader.readXml (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfig — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfig.getMapConfig (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.TacticalMapsConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team._asdict (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team._make (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team._replace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.isLeft (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.position (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.scenarioPoints (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team.tooltipImage (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config.Team — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_tactical_maps_config — IMPORTS → ResMgr (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:08Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 34 relationships.
