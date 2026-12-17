# PoiCaptureBlockerComponent runtime API

- Module: PoiCaptureBlockerComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:23Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### PoiCaptureBlockerComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CGF", 
    "PoiBaseComponent", 
    "PoiBlockReasons", 
    "PoiCaptureBlockerComponent", 
    "PoiCaptureBlockerStateComponent", 
    "_logger", 
    "absolute_import", 
    "fixed_dict", 
    "logging"
  ]
}

### PoiCaptureBlockerComponent.PoiBaseComponent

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

### PoiCaptureBlockerComponent.PoiBaseComponent._PoiBaseComponent__getPoiGameObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiCaptureBlockerComponent.PoiBaseComponent", 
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

### PoiCaptureBlockerComponent.PoiBaseComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiCaptureBlockerComponent.PoiBaseComponent", 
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

### PoiCaptureBlockerComponent.PoiBlockReasons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DAMAGE", 
    "EQUIPMENT", 
    "OVERTURNED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### PoiCaptureBlockerComponent.PoiCaptureBlockerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PoiCaptureBlockerComponent__getBlockReasons", 
    "_onAvatarReady", 
    "onDestroy", 
    "set_blockReasons"
  ], 
  "bases": [
    "PoiBaseComponent.PoiBaseComponent"
  ]
}

### PoiCaptureBlockerComponent.PoiCaptureBlockerComponent._PoiCaptureBlockerComponent__getBlockReasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiCaptureBlockerComponent.PoiCaptureBlockerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PoiCaptureBlockerComponent.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PoiCaptureBlockerComponent.PoiCaptureBlockerComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiCaptureBlockerComponent.PoiCaptureBlockerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PoiCaptureBlockerComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PoiCaptureBlockerComponent.PoiCaptureBlockerComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiCaptureBlockerComponent.PoiCaptureBlockerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PoiCaptureBlockerComponent.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PoiCaptureBlockerComponent.PoiCaptureBlockerComponent.set_blockReasons

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiCaptureBlockerComponent.PoiCaptureBlockerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PoiCaptureBlockerComponent.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PoiCaptureBlockerComponent.PoiCaptureBlockerStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "blockReasons", 
    "id", 
    "poiState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### PoiCaptureBlockerComponent._logger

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
      "type": "logging.RootLogger"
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

- PoiCaptureBlockerComponent.PoiBaseComponent — DECLARES_METHOD → PoiCaptureBlockerComponent.PoiBaseComponent._PoiBaseComponent__getPoiGameObject (Runtime class dictionary)
- PoiCaptureBlockerComponent.PoiBaseComponent — DECLARES_METHOD → PoiCaptureBlockerComponent.PoiBaseComponent.onDestroy (Runtime class dictionary)
- PoiCaptureBlockerComponent.PoiBaseComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- PoiCaptureBlockerComponent.PoiBlockReasons — INHERITS → enum.IntEnum (Runtime class __bases__)
- PoiCaptureBlockerComponent.PoiCaptureBlockerComponent — DECLARES_METHOD → PoiCaptureBlockerComponent.PoiCaptureBlockerComponent._PoiCaptureBlockerComponent__getBlockReasons (Runtime class dictionary)
- PoiCaptureBlockerComponent.PoiCaptureBlockerComponent — DECLARES_METHOD → PoiCaptureBlockerComponent.PoiCaptureBlockerComponent._onAvatarReady (Runtime class dictionary)
- PoiCaptureBlockerComponent.PoiCaptureBlockerComponent — DECLARES_METHOD → PoiCaptureBlockerComponent.PoiCaptureBlockerComponent.onDestroy (Runtime class dictionary)
- PoiCaptureBlockerComponent.PoiCaptureBlockerComponent — DECLARES_METHOD → PoiCaptureBlockerComponent.PoiCaptureBlockerComponent.set_blockReasons (Runtime class dictionary)
- PoiCaptureBlockerComponent.PoiCaptureBlockerComponent — INHERITS → PoiBaseComponent.PoiBaseComponent (Runtime class __bases__)
- PoiCaptureBlockerComponent.PoiCaptureBlockerStateComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- PoiCaptureBlockerComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- PoiCaptureBlockerComponent — IMPORTS → CGF (Runtime module namespace reference)
- PoiCaptureBlockerComponent — IMPORTS → helpers.fixed_dict (Runtime module namespace reference)
- PoiCaptureBlockerComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:23Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 14 relationships.
