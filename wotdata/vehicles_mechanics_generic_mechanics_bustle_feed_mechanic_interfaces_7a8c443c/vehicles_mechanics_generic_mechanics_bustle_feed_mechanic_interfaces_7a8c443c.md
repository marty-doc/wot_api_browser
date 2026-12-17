# vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces runtime API

- Module: vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:38Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IBustleFeedEventsLogic", 
    "IBustleFeedListenerLogic", 
    "absolute_import"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onReloadTriggered", 
    "processReloadTriggered"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic.processReloadTriggered

- Kind: method
- Signature: (self, shell, side, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shell", 
      "side", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_interfaces.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onReloadTriggered"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedListenerLogic.onReloadTriggered

- Kind: method
- Signature: (self, shell, side, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedListenerLogic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shell", 
      "side", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_interfaces.py", 
    "first_line": 14, 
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

- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic.processReloadTriggered (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedListenerLogic — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedListenerLogic.onReloadTriggered (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:38Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
