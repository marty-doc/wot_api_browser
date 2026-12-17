# gui.impl.lobby.maps_training.maps_training_client_settings runtime API

- Module: gui.impl.lobby.maps_training.maps_training_client_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:06Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.impl.lobby.maps_training.maps_training_client_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MapsTrainingClientSettings", 
    "Settings", 
    "_INCOMPLETE_FILTER_KEY"
  ]
}

### gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "load", 
    "resetSessionFilters", 
    "save"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_client_settings.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings.resetSessionFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_client_settings.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_training/maps_training_client_settings.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_training.maps_training_client_settings._INCOMPLETE_FILTER_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings.load (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings.resetSessionFilters (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings.save (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_client_settings.MapsTrainingClientSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_client_settings — IMPORTS → Settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:06Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
