# avatar_components.visual_script_controller runtime API

- Module: avatar_components.visual_script_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:47Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### avatar_components.visual_script_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "VSE", 
    "VisualScriptController", 
    "absolute_import", 
    "pickle"
  ]
}

### avatar_components.visual_script_controller.VisualScriptController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "handleKey", 
    "handleScriptEventFromServer", 
    "onBecomeNonPlayer", 
    "onBecomePlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.visual_script_controller.VisualScriptController.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.visual_script_controller.VisualScriptController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/visual_script_controller.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.visual_script_controller.VisualScriptController.handleScriptEventFromServer

- Kind: method
- Signature: (self, eventName, params, targetAspects, eventScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.visual_script_controller.VisualScriptController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventName", 
      "params", 
      "targetAspects", 
      "eventScope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/visual_script_controller.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.visual_script_controller.VisualScriptController.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.visual_script_controller.VisualScriptController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/visual_script_controller.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.visual_script_controller.VisualScriptController.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.visual_script_controller.VisualScriptController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/visual_script_controller.py", 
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

- avatar_components.visual_script_controller.VisualScriptController — DECLARES_METHOD → avatar_components.visual_script_controller.VisualScriptController.handleKey (Runtime class dictionary)
- avatar_components.visual_script_controller.VisualScriptController — DECLARES_METHOD → avatar_components.visual_script_controller.VisualScriptController.handleScriptEventFromServer (Runtime class dictionary)
- avatar_components.visual_script_controller.VisualScriptController — DECLARES_METHOD → avatar_components.visual_script_controller.VisualScriptController.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.visual_script_controller.VisualScriptController — DECLARES_METHOD → avatar_components.visual_script_controller.VisualScriptController.onBecomePlayer (Runtime class dictionary)
- avatar_components.visual_script_controller.VisualScriptController — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.visual_script_controller — IMPORTS → VSE (Runtime module namespace reference)
- avatar_components.visual_script_controller — IMPORTS → future.moves.pickle (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:47Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 7 relationships.
