# story_mode.cgf_components.bunkers runtime API

- Module: story_mode.cgf_components.bunkers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:55Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### story_mode.cgf_components.bunkers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BunkerLogicComponent", 
    "BunkersSystem", 
    "CGF", 
    "Union", 
    "absolute_import"
  ]
}

### story_mode.cgf_components.bunkers.BunkerLogicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_activateGameObject", 
    "_onBunkerDestroyed", 
    "_onVehicleFeedbackReceived", 
    "bunkerDestroyed", 
    "destroyedChild", 
    "destructibleEntityId", 
    "highlightBunker", 
    "markerDistance", 
    "resistAttackReasons", 
    "sessionProvider", 
    "startLogic", 
    "stopLogic", 
    "transitionChild"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor"
  ]
}

### story_mode.cgf_components.bunkers.BunkerLogicComponent._activateGameObject

- Kind: method
- Signature: (self, gameObjectID, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObjectID", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/BunkerLogicComponent.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.cgf_components.bunkers.BunkerLogicComponent._onBunkerDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/BunkerLogicComponent.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.cgf_components.bunkers.BunkerLogicComponent._onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, entityID, entityInFocusData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "entityID", 
      "entityInFocusData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/BunkerLogicComponent.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.cgf_components.bunkers.BunkerLogicComponent.bunkerDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/BunkerLogicComponent.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.cgf_components.bunkers.BunkerLogicComponent.highlightBunker

- Kind: method
- Signature: (self, isInFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInFocus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/BunkerLogicComponent.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.cgf_components.bunkers.BunkerLogicComponent.startLogic

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/BunkerLogicComponent.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.cgf_components.bunkers.BunkerLogicComponent.stopLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/BunkerLogicComponent.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.cgf_components.bunkers.BunkersSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BunkerLogicActivated", 
    "BunkerLogicDeactivated", 
    "BunkerLogicIterate", 
    "Reactions", 
    "activeBunkersDirect", 
    "findActiveBunkerDirect", 
    "findActiveBunkerLink", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### story_mode.cgf_components.bunkers.BunkersSystem.activeBunkersDirect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.cgf_components.bunkers.BunkersSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/cgf_components/bunkers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.cgf_components.bunkers.BunkersSystem.findActiveBunkerDirect

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.cgf_components.bunkers.BunkersSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/cgf_components/bunkers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.cgf_components.bunkers.BunkersSystem.findActiveBunkerLink

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.cgf_components.bunkers.BunkersSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/cgf_components/bunkers.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.cgf_components.bunkers.BunkersSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.cgf_components.bunkers.BunkersSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/cgf_components/bunkers.py", 
    "first_line": 19, 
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

- story_mode.cgf_components.bunkers.BunkerLogicComponent — DECLARES_METHOD → story_mode.cgf_components.bunkers.BunkerLogicComponent._activateGameObject (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkerLogicComponent — DECLARES_METHOD → story_mode.cgf_components.bunkers.BunkerLogicComponent._onBunkerDestroyed (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkerLogicComponent — DECLARES_METHOD → story_mode.cgf_components.bunkers.BunkerLogicComponent._onVehicleFeedbackReceived (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkerLogicComponent — DECLARES_METHOD → story_mode.cgf_components.bunkers.BunkerLogicComponent.bunkerDestroyed (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkerLogicComponent — DECLARES_METHOD → story_mode.cgf_components.bunkers.BunkerLogicComponent.highlightBunker (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkerLogicComponent — DECLARES_METHOD → story_mode.cgf_components.bunkers.BunkerLogicComponent.startLogic (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkerLogicComponent — DECLARES_METHOD → story_mode.cgf_components.bunkers.BunkerLogicComponent.stopLogic (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkerLogicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- story_mode.cgf_components.bunkers.BunkerLogicComponent — INHERITS → story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor (Runtime class __bases__)
- story_mode.cgf_components.bunkers.BunkersSystem — DECLARES_METHOD → story_mode.cgf_components.bunkers.BunkersSystem.activeBunkersDirect (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkersSystem — DECLARES_METHOD → story_mode.cgf_components.bunkers.BunkersSystem.findActiveBunkerDirect (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkersSystem — DECLARES_METHOD → story_mode.cgf_components.bunkers.BunkersSystem.findActiveBunkerLink (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkersSystem — DECLARES_METHOD → story_mode.cgf_components.bunkers.BunkersSystem.update (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkersSystem — INHERITS → CGF.System (Runtime class __bases__)
- story_mode.cgf_components.bunkers — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:55Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 15 relationships.
