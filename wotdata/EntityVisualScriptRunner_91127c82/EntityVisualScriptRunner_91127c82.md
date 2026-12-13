# EntityVisualScriptRunner runtime API

- Module: EntityVisualScriptRunner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:08Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### EntityVisualScriptRunner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "EntityContextClient", 
    "EntityVisualScriptRunner", 
    "VehicleContextClient", 
    "absolute_import", 
    "pickle", 
    "zlib"
  ]
}

### EntityVisualScriptRunner.DynamicScriptComponent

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

### EntityVisualScriptRunner.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

### EntityVisualScriptRunner.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

### EntityVisualScriptRunner.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

### EntityVisualScriptRunner.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

### EntityVisualScriptRunner.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

### EntityVisualScriptRunner.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

### EntityVisualScriptRunner.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

### EntityVisualScriptRunner.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

### EntityVisualScriptRunner.EntityContextClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "getSelf"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

### EntityVisualScriptRunner.EntityContextClient.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityVisualScriptRunner.EntityContextClient"
}

### EntityVisualScriptRunner.EntityContextClient.getSelf

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityVisualScriptRunner.EntityContextClient"
}

### EntityVisualScriptRunner.EntityVisualScriptRunner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### EntityVisualScriptRunner.EntityVisualScriptRunner._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityVisualScriptRunner.EntityVisualScriptRunner"
}

### EntityVisualScriptRunner.EntityVisualScriptRunner.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityVisualScriptRunner.EntityVisualScriptRunner"
}

### EntityVisualScriptRunner.VehicleContextClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "getSelf"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

### EntityVisualScriptRunner.VehicleContextClient.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityVisualScriptRunner.VehicleContextClient"
}

### EntityVisualScriptRunner.VehicleContextClient.getSelf

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityVisualScriptRunner.VehicleContextClient"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- EntityVisualScriptRunner.DynamicScriptComponent — DECLARES_METHOD → EntityVisualScriptRunner.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- EntityVisualScriptRunner.DynamicScriptComponent — DECLARES_METHOD → EntityVisualScriptRunner.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- EntityVisualScriptRunner.DynamicScriptComponent — DECLARES_METHOD → EntityVisualScriptRunner.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- EntityVisualScriptRunner.DynamicScriptComponent — DECLARES_METHOD → EntityVisualScriptRunner.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- EntityVisualScriptRunner.DynamicScriptComponent — DECLARES_PROPERTY → EntityVisualScriptRunner.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- EntityVisualScriptRunner.DynamicScriptComponent — DECLARES_PROPERTY → EntityVisualScriptRunner.DynamicScriptComponent._isValid (Runtime property descriptor)
- EntityVisualScriptRunner.DynamicScriptComponent — DECLARES_PROPERTY → EntityVisualScriptRunner.DynamicScriptComponent.keyName (Runtime property descriptor)
- EntityVisualScriptRunner.DynamicScriptComponent — DECLARES_PROPERTY → EntityVisualScriptRunner.DynamicScriptComponent.spaceID (Runtime property descriptor)
- EntityVisualScriptRunner.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- EntityVisualScriptRunner.EntityContextClient — DECLARES_METHOD → EntityVisualScriptRunner.EntityContextClient.destroy (Runtime class dictionary)
- EntityVisualScriptRunner.EntityContextClient — DECLARES_METHOD → EntityVisualScriptRunner.EntityContextClient.getSelf (Runtime class dictionary)
- EntityVisualScriptRunner.EntityContextClient — INHERITS → visual_script.context.VScriptContext (Runtime class __bases__)
- EntityVisualScriptRunner.EntityVisualScriptRunner — DECLARES_METHOD → EntityVisualScriptRunner.EntityVisualScriptRunner._onAvatarReady (Runtime class dictionary)
- EntityVisualScriptRunner.EntityVisualScriptRunner — DECLARES_METHOD → EntityVisualScriptRunner.EntityVisualScriptRunner.onDestroy (Runtime class dictionary)
- EntityVisualScriptRunner.EntityVisualScriptRunner — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- EntityVisualScriptRunner.VehicleContextClient — DECLARES_METHOD → EntityVisualScriptRunner.VehicleContextClient.destroy (Runtime class dictionary)
- EntityVisualScriptRunner.VehicleContextClient — DECLARES_METHOD → EntityVisualScriptRunner.VehicleContextClient.getSelf (Runtime class dictionary)
- EntityVisualScriptRunner.VehicleContextClient — INHERITS → visual_script.context.VScriptContext (Runtime class __bases__)
- EntityVisualScriptRunner — IMPORTS → BigWorld (Runtime module namespace reference)
- EntityVisualScriptRunner — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- EntityVisualScriptRunner — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:23Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 21 relationships.
