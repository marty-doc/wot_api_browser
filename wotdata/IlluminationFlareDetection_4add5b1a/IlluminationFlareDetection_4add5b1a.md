# IlluminationFlareDetection runtime API

- Module: IlluminationFlareDetection
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:26Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### IlluminationFlareDetection

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "IlluminationFlareDetection", 
    "absolute_import"
  ]
}

### IlluminationFlareDetection.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### IlluminationFlareDetection.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareDetection.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### IlluminationFlareDetection.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareDetection.DynamicScriptComponent"
}

### IlluminationFlareDetection.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareDetection.DynamicScriptComponent"
}

### IlluminationFlareDetection.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareDetection.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### IlluminationFlareDetection.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareDetection.DynamicScriptComponent"
}

### IlluminationFlareDetection.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareDetection.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### IlluminationFlareDetection.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IlluminationFlareDetection.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### IlluminationFlareDetection.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareDetection.DynamicScriptComponent"
}

### IlluminationFlareDetection.IlluminationFlareDetection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- IlluminationFlareDetection.DynamicScriptComponent — DECLARES_METHOD → IlluminationFlareDetection.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- IlluminationFlareDetection.DynamicScriptComponent — DECLARES_METHOD → IlluminationFlareDetection.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- IlluminationFlareDetection.DynamicScriptComponent — DECLARES_METHOD → IlluminationFlareDetection.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- IlluminationFlareDetection.DynamicScriptComponent — DECLARES_METHOD → IlluminationFlareDetection.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- IlluminationFlareDetection.DynamicScriptComponent — DECLARES_PROPERTY → IlluminationFlareDetection.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- IlluminationFlareDetection.DynamicScriptComponent — DECLARES_PROPERTY → IlluminationFlareDetection.DynamicScriptComponent._isValid (Runtime property descriptor)
- IlluminationFlareDetection.DynamicScriptComponent — DECLARES_PROPERTY → IlluminationFlareDetection.DynamicScriptComponent.keyName (Runtime property descriptor)
- IlluminationFlareDetection.DynamicScriptComponent — DECLARES_PROPERTY → IlluminationFlareDetection.DynamicScriptComponent.spaceID (Runtime property descriptor)
- IlluminationFlareDetection.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- IlluminationFlareDetection.IlluminationFlareDetection — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:26Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
