# PoiVehicleComponent runtime API

- Module: PoiVehicleComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:25Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### PoiVehicleComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CGF", 
    "PoiBaseComponent", 
    "PoiVehicleComponent", 
    "PoiVehicleStateComponent", 
    "absolute_import"
  ]
}

### PoiVehicleComponent.PoiBaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_POI_GO_NAME", 
    "_PoiBaseComponent__getPoiGameObject", 
    "_PoiBaseComponent__sessionProvider", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### PoiVehicleComponent.PoiBaseComponent._PoiBaseComponent__getPoiGameObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiVehicleComponent.PoiBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PoiBaseComponent.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PoiVehicleComponent.PoiBaseComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiVehicleComponent.PoiBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PoiBaseComponent.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PoiVehicleComponent.PoiVehicleComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "PoiBaseComponent.PoiBaseComponent"
  ]
}

### PoiVehicleComponent.PoiVehicleComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiVehicleComponent.PoiVehicleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PoiVehicleComponent.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PoiVehicleComponent.PoiVehicleComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiVehicleComponent.PoiVehicleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PoiVehicleComponent.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PoiVehicleComponent.PoiVehicleStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "id"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- PoiVehicleComponent.PoiBaseComponent — DECLARES_METHOD → PoiVehicleComponent.PoiBaseComponent._PoiBaseComponent__getPoiGameObject (Runtime class dictionary)
- PoiVehicleComponent.PoiBaseComponent — DECLARES_METHOD → PoiVehicleComponent.PoiBaseComponent.onDestroy (Runtime class dictionary)
- PoiVehicleComponent.PoiBaseComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- PoiVehicleComponent.PoiVehicleComponent — DECLARES_METHOD → PoiVehicleComponent.PoiVehicleComponent._onAvatarReady (Runtime class dictionary)
- PoiVehicleComponent.PoiVehicleComponent — DECLARES_METHOD → PoiVehicleComponent.PoiVehicleComponent.onDestroy (Runtime class dictionary)
- PoiVehicleComponent.PoiVehicleComponent — INHERITS → PoiBaseComponent.PoiBaseComponent (Runtime class __bases__)
- PoiVehicleComponent.PoiVehicleStateComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- PoiVehicleComponent — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:25Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 8 relationships.
