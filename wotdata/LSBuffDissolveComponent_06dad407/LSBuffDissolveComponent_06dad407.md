# LSBuffDissolveComponent runtime API

- Module: LSBuffDissolveComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:52Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### LSBuffDissolveComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "DissolveUpdater", 
    "DynamicScriptComponent", 
    "FloatParam", 
    "LSBuffDissolveComponent", 
    "absolute_import", 
    "clamp", 
    "clamp01", 
    "division", 
    "groupComponent", 
    "partial", 
    "weakref"
  ]
}

### LSBuffDissolveComponent.DissolveUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "UPDATE_RATE", 
    "_updateDissolve", 
    "appearanceRef", 
    "componentRef", 
    "dissolveFactor", 
    "dissolveFashions", 
    "dissolveHandler", 
    "entityRef", 
    "fadeInTime", 
    "fadeOutTime", 
    "maxDissolveFactor", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSBuffDissolveComponent.DissolveUpdater._updateDissolve

- Kind: method
- Signature: (cls, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDissolveComponent.DissolveUpdater"
}

### LSBuffDissolveComponent.DissolveUpdater.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDissolveComponent.DissolveUpdater"
}

### LSBuffDissolveComponent.DissolveUpdater.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDissolveComponent.DissolveUpdater"
}

### LSBuffDissolveComponent.DynamicScriptComponent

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

### LSBuffDissolveComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

### LSBuffDissolveComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

### LSBuffDissolveComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

### LSBuffDissolveComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

### LSBuffDissolveComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

### LSBuffDissolveComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

### LSBuffDissolveComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

### LSBuffDissolveComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

### LSBuffDissolveComponent.FloatParam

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

### LSBuffDissolveComponent.LSBuffDissolveComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSBuffDissolveComponent.LSBuffDissolveComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDissolveComponent.LSBuffDissolveComponent"
}

### LSBuffDissolveComponent.LSBuffDissolveComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDissolveComponent.LSBuffDissolveComponent"
}

### LSBuffDissolveComponent.LSBuffDissolveComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffDissolveComponent.LSBuffDissolveComponent"
}

### LSBuffDissolveComponent.clamp

- Kind: function
- Signature: (minVal, maxVal, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LSBuffDissolveComponent.clamp01

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LSBuffDissolveComponent.groupComponent

- Kind: function
- Signature: (**specs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LSBuffDissolveComponent.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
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

- LSBuffDissolveComponent.DissolveUpdater — DECLARES_METHOD → LSBuffDissolveComponent.DissolveUpdater._updateDissolve (Runtime class dictionary)
- LSBuffDissolveComponent.DissolveUpdater — DECLARES_METHOD → LSBuffDissolveComponent.DissolveUpdater.start (Runtime class dictionary)
- LSBuffDissolveComponent.DissolveUpdater — DECLARES_METHOD → LSBuffDissolveComponent.DissolveUpdater.stop (Runtime class dictionary)
- LSBuffDissolveComponent.DissolveUpdater — INHERITS → __builtin__.object (Runtime class __bases__)
- LSBuffDissolveComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDissolveComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffDissolveComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDissolveComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffDissolveComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDissolveComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffDissolveComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffDissolveComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffDissolveComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDissolveComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffDissolveComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDissolveComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffDissolveComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDissolveComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffDissolveComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffDissolveComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffDissolveComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffDissolveComponent.FloatParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffDissolveComponent.LSBuffDissolveComponent — DECLARES_METHOD → LSBuffDissolveComponent.LSBuffDissolveComponent._onAppearanceReady (Runtime class dictionary)
- LSBuffDissolveComponent.LSBuffDissolveComponent — DECLARES_METHOD → LSBuffDissolveComponent.LSBuffDissolveComponent._onAvatarReady (Runtime class dictionary)
- LSBuffDissolveComponent.LSBuffDissolveComponent — DECLARES_METHOD → LSBuffDissolveComponent.LSBuffDissolveComponent.onDestroy (Runtime class dictionary)
- LSBuffDissolveComponent.LSBuffDissolveComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffDissolveComponent.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- LSBuffDissolveComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- LSBuffDissolveComponent — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:52Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 21 relationships.
