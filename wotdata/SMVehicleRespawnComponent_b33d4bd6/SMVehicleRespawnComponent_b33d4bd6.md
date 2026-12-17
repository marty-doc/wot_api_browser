# SMVehicleRespawnComponent runtime API

- Module: SMVehicleRespawnComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:38Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### SMVehicleRespawnComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "SMVehicleRespawnComponent", 
    "VehicleRespawnComponent", 
    "absolute_import"
  ]
}

### SMVehicleRespawnComponent.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SMVehicleRespawnComponent.SMVehicleRespawnComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_explodeVehicleBeforeRespawn", 
    "_onVehicleAppeared"
  ], 
  "bases": [
    "VehicleRespawnComponent.VehicleRespawnComponent"
  ]
}

### SMVehicleRespawnComponent.SMVehicleRespawnComponent._explodeVehicleBeforeRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMVehicleRespawnComponent.SMVehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMVehicleRespawnComponent.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMVehicleRespawnComponent.SMVehicleRespawnComponent._onVehicleAppeared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMVehicleRespawnComponent.SMVehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMVehicleRespawnComponent.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMVehicleRespawnComponent.VehicleRespawnComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_explodeVehicleBeforeRespawn", 
    "_onVehicleAppeared", 
    "_respawnVehicle", 
    "chooseSpawnGroup", 
    "guiSessionProvider", 
    "onDestroy", 
    "onSetSpawnTime", 
    "onVehicleRespawned", 
    "set_respawnState", 
    "set_spawnTime", 
    "waitForRespawnReadiness"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### SMVehicleRespawnComponent.VehicleRespawnComponent._explodeVehicleBeforeRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMVehicleRespawnComponent.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMVehicleRespawnComponent.VehicleRespawnComponent._onVehicleAppeared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMVehicleRespawnComponent.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMVehicleRespawnComponent.VehicleRespawnComponent._respawnVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMVehicleRespawnComponent.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMVehicleRespawnComponent.VehicleRespawnComponent.chooseSpawnGroup

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMVehicleRespawnComponent.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMVehicleRespawnComponent.VehicleRespawnComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMVehicleRespawnComponent.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMVehicleRespawnComponent.VehicleRespawnComponent.set_respawnState

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMVehicleRespawnComponent.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMVehicleRespawnComponent.VehicleRespawnComponent.set_spawnTime

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMVehicleRespawnComponent.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMVehicleRespawnComponent.VehicleRespawnComponent.waitForRespawnReadiness

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMVehicleRespawnComponent.VehicleRespawnComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleRespawnComponent.py", 
    "first_line": 42, 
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

- SMVehicleRespawnComponent.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- SMVehicleRespawnComponent.SMVehicleRespawnComponent — DECLARES_METHOD → SMVehicleRespawnComponent.SMVehicleRespawnComponent._explodeVehicleBeforeRespawn (Runtime class dictionary)
- SMVehicleRespawnComponent.SMVehicleRespawnComponent — DECLARES_METHOD → SMVehicleRespawnComponent.SMVehicleRespawnComponent._onVehicleAppeared (Runtime class dictionary)
- SMVehicleRespawnComponent.SMVehicleRespawnComponent — INHERITS → VehicleRespawnComponent.VehicleRespawnComponent (Runtime class __bases__)
- SMVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → SMVehicleRespawnComponent.VehicleRespawnComponent._explodeVehicleBeforeRespawn (Runtime class dictionary)
- SMVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → SMVehicleRespawnComponent.VehicleRespawnComponent._onVehicleAppeared (Runtime class dictionary)
- SMVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → SMVehicleRespawnComponent.VehicleRespawnComponent._respawnVehicle (Runtime class dictionary)
- SMVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → SMVehicleRespawnComponent.VehicleRespawnComponent.chooseSpawnGroup (Runtime class dictionary)
- SMVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → SMVehicleRespawnComponent.VehicleRespawnComponent.onDestroy (Runtime class dictionary)
- SMVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → SMVehicleRespawnComponent.VehicleRespawnComponent.set_respawnState (Runtime class dictionary)
- SMVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → SMVehicleRespawnComponent.VehicleRespawnComponent.set_spawnTime (Runtime class dictionary)
- SMVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → SMVehicleRespawnComponent.VehicleRespawnComponent.waitForRespawnReadiness (Runtime class dictionary)
- SMVehicleRespawnComponent.VehicleRespawnComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMVehicleRespawnComponent — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:38Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 14 relationships.
