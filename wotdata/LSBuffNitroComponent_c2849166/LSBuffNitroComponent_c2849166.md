# LSBuffNitroComponent runtime API

- Module: LSBuffNitroComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:03Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### LSBuffNitroComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "IntParam", 
    "LSBuffNitroComponent", 
    "_NITRO_APPEARED", 
    "_NITRO_HIDDEN", 
    "absolute_import", 
    "groupComponent", 
    "weakref"
  ]
}

### LSBuffNitroComponent.DynamicScriptComponent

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

### LSBuffNitroComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent", 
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

### LSBuffNitroComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
}

### LSBuffNitroComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
}

### LSBuffNitroComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent", 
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

### LSBuffNitroComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
}

### LSBuffNitroComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent", 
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

### LSBuffNitroComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent", 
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

### LSBuffNitroComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
}

### LSBuffNitroComponent.IntParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### LSBuffNitroComponent.LSBuffNitroComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onAvatarReady", 
    "_setType", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSBuffNitroComponent.LSBuffNitroComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNitroComponent.LSBuffNitroComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffNitroComponent.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffNitroComponent.LSBuffNitroComponent._setType

- Kind: method
- Signature: (self, nitro)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNitroComponent.LSBuffNitroComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nitro"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffNitroComponent.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffNitroComponent.LSBuffNitroComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNitroComponent.LSBuffNitroComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffNitroComponent.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffNitroComponent._NITRO_APPEARED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### LSBuffNitroComponent._NITRO_HIDDEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### LSBuffNitroComponent.groupComponent

- Kind: function
- Signature: (**specs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16395, 
    "defaults": [], 
    "filename": "scripts/common/dyn_components_groups.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- LSBuffNitroComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffNitroComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffNitroComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffNitroComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffNitroComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffNitroComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffNitroComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffNitroComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffNitroComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffNitroComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffNitroComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffNitroComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffNitroComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffNitroComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffNitroComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffNitroComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffNitroComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffNitroComponent.IntParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffNitroComponent.LSBuffNitroComponent — DECLARES_METHOD → LSBuffNitroComponent.LSBuffNitroComponent._onAvatarReady (Runtime class dictionary)
- LSBuffNitroComponent.LSBuffNitroComponent — DECLARES_METHOD → LSBuffNitroComponent.LSBuffNitroComponent._setType (Runtime class dictionary)
- LSBuffNitroComponent.LSBuffNitroComponent — DECLARES_METHOD → LSBuffNitroComponent.LSBuffNitroComponent.onDestroy (Runtime class dictionary)
- LSBuffNitroComponent.LSBuffNitroComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffNitroComponent — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:03Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 15 relationships.
