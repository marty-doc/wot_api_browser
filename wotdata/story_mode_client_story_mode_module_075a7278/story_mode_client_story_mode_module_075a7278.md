# story_mode.client_story_mode_module runtime API

- Module: story_mode.client_story_mode_module
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:55Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### story_mode.client_story_mode_module

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BunkerLogicComponent", 
    "BunkersSystem", 
    "CGF", 
    "ClientStoryModeModule", 
    "absolute_import", 
    "registerModule"
  ]
}

### story_mode.client_story_mode_module.BunkerLogicComponent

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

### story_mode.client_story_mode_module.BunkerLogicComponent._activateGameObject

- Kind: method
- Signature: (self, gameObjectID, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent", 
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

### story_mode.client_story_mode_module.BunkerLogicComponent._onBunkerDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent", 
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

### story_mode.client_story_mode_module.BunkerLogicComponent._onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, entityID, entityInFocusData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent", 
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

### story_mode.client_story_mode_module.BunkerLogicComponent.bunkerDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent", 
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

### story_mode.client_story_mode_module.BunkerLogicComponent.highlightBunker

- Kind: method
- Signature: (self, isInFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent", 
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

### story_mode.client_story_mode_module.BunkerLogicComponent.startLogic

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent", 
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

### story_mode.client_story_mode_module.BunkerLogicComponent.stopLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent", 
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

### story_mode.client_story_mode_module.BunkersSystem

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

### story_mode.client_story_mode_module.BunkersSystem.activeBunkersDirect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.client_story_mode_module.BunkersSystem", 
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

### story_mode.client_story_mode_module.BunkersSystem.findActiveBunkerDirect

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.client_story_mode_module.BunkersSystem", 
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

### story_mode.client_story_mode_module.BunkersSystem.findActiveBunkerLink

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.client_story_mode_module.BunkersSystem", 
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

### story_mode.client_story_mode_module.BunkersSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.client_story_mode_module.BunkersSystem", 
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

### story_mode.client_story_mode_module.ClientStoryModeModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.client_story_mode_module.registerModule

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 144, 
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

- story_mode.client_story_mode_module.BunkerLogicComponent — DECLARES_METHOD → story_mode.client_story_mode_module.BunkerLogicComponent._activateGameObject (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkerLogicComponent — DECLARES_METHOD → story_mode.client_story_mode_module.BunkerLogicComponent._onBunkerDestroyed (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkerLogicComponent — DECLARES_METHOD → story_mode.client_story_mode_module.BunkerLogicComponent._onVehicleFeedbackReceived (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkerLogicComponent — DECLARES_METHOD → story_mode.client_story_mode_module.BunkerLogicComponent.bunkerDestroyed (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkerLogicComponent — DECLARES_METHOD → story_mode.client_story_mode_module.BunkerLogicComponent.highlightBunker (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkerLogicComponent — DECLARES_METHOD → story_mode.client_story_mode_module.BunkerLogicComponent.startLogic (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkerLogicComponent — DECLARES_METHOD → story_mode.client_story_mode_module.BunkerLogicComponent.stopLogic (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkerLogicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- story_mode.client_story_mode_module.BunkerLogicComponent — INHERITS → story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor (Runtime class __bases__)
- story_mode.client_story_mode_module.BunkersSystem — DECLARES_METHOD → story_mode.client_story_mode_module.BunkersSystem.activeBunkersDirect (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkersSystem — DECLARES_METHOD → story_mode.client_story_mode_module.BunkersSystem.findActiveBunkerDirect (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkersSystem — DECLARES_METHOD → story_mode.client_story_mode_module.BunkersSystem.findActiveBunkerLink (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkersSystem — DECLARES_METHOD → story_mode.client_story_mode_module.BunkersSystem.update (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkersSystem — INHERITS → CGF.System (Runtime class __bases__)
- story_mode.client_story_mode_module.ClientStoryModeModule — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.client_story_mode_module — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:55Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 16 relationships.
