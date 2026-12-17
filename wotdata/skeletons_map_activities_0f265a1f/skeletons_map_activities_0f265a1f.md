# skeletons.map_activities runtime API

- Module: skeletons.map_activities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:34Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### skeletons.map_activities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "IMapActivities"
  ]
}

### skeletons.map_activities.IMapActivities

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "generateOfflineActivities", 
    "setPauseVisuals", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.map_activities.IMapActivities.generateOfflineActivities

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.map_activities.IMapActivities", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "spacePath", 
      "usePossibility"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/map_activities.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.map_activities.IMapActivities.setPauseVisuals

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.map_activities.IMapActivities", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPause"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/map_activities.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.map_activities.IMapActivities.start

- Kind: method
- Signature: (self, name, targetTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.map_activities.IMapActivities", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "targetTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/map_activities.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.map_activities.IMapActivities.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.map_activities.IMapActivities", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/map_activities.py", 
    "first_line": 8, 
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

- skeletons.map_activities.IMapActivities — DECLARES_METHOD → skeletons.map_activities.IMapActivities.generateOfflineActivities (Runtime class dictionary)
- skeletons.map_activities.IMapActivities — DECLARES_METHOD → skeletons.map_activities.IMapActivities.setPauseVisuals (Runtime class dictionary)
- skeletons.map_activities.IMapActivities — DECLARES_METHOD → skeletons.map_activities.IMapActivities.start (Runtime class dictionary)
- skeletons.map_activities.IMapActivities — DECLARES_METHOD → skeletons.map_activities.IMapActivities.stop (Runtime class dictionary)
- skeletons.map_activities.IMapActivities — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:34Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
