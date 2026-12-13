# LSBuffNitroComponent runtime API

- Module: LSBuffNitroComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:53Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### LSBuffNitroComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 13, 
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
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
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
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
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
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
}

### LSBuffNitroComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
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
  "attribute_count": 4, 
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
  "attribute_count": 8, 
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
  "owner_class": "LSBuffNitroComponent.LSBuffNitroComponent"
}

### LSBuffNitroComponent.LSBuffNitroComponent._setType

- Kind: method
- Signature: (self, nitro)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNitroComponent.LSBuffNitroComponent"
}

### LSBuffNitroComponent.LSBuffNitroComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNitroComponent.LSBuffNitroComponent"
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
  "callable": true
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

- 2026-12-13T12:33:53Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 15 relationships.
