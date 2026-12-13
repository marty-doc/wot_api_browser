# LSBuffLaserSightComponent runtime API

- Module: LSBuffLaserSightComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:53Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### LSBuffLaserSightComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "CollisionFlags", 
    "DynamicScriptComponent", 
    "FloatParam", 
    "LSBuffLaserSightComponent", 
    "Math", 
    "StrParam", 
    "_logger", 
    "absolute_import", 
    "groupComponent", 
    "isRendererPipelineDeferred", 
    "logging", 
    "makeCallbackWeak", 
    "old_div"
  ]
}

### LSBuffLaserSightComponent.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### LSBuffLaserSightComponent.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer"
}

### LSBuffLaserSightComponent.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer"
}

### LSBuffLaserSightComponent.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer"
}

### LSBuffLaserSightComponent.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer"
}

### LSBuffLaserSightComponent.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer"
}

### LSBuffLaserSightComponent.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer"
}

### LSBuffLaserSightComponent.CollisionFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "TRIANGLE_BLENDED", 
    "TRIANGLE_CAMERANOCOLLIDE", 
    "TRIANGLE_COLLISIONFLAG_MASK", 
    "TRIANGLE_DOUBLESIDED", 
    "TRIANGLE_MATERIALKIND_MASK", 
    "TRIANGLE_MATERIALKIND_SHIFT", 
    "TRIANGLE_NOCOLLIDE", 
    "TRIANGLE_NOT_IN_BSP", 
    "TRIANGLE_PROJECTILENOCOLLIDE", 
    "TRIANGLE_TERRAIN", 
    "TRIANGLE_TRANSPARENT", 
    "TRIANGLE_WATER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSBuffLaserSightComponent.DynamicScriptComponent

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

### LSBuffLaserSightComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

### LSBuffLaserSightComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

### LSBuffLaserSightComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

### LSBuffLaserSightComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

### LSBuffLaserSightComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

### LSBuffLaserSightComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

### LSBuffLaserSightComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

### LSBuffLaserSightComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent"
}

### LSBuffLaserSightComponent.FloatParam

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

### LSBuffLaserSightComponent.LSBuffLaserSightComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "UPDATE_RATE", 
    "_onAvatarReady", 
    "_onLoaded", 
    "_updateLaserPoint", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSBuffLaserSightComponent.LSBuffLaserSightComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.LSBuffLaserSightComponent"
}

### LSBuffLaserSightComponent.LSBuffLaserSightComponent._onLoaded

- Kind: method
- Signature: (self, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.LSBuffLaserSightComponent"
}

### LSBuffLaserSightComponent.LSBuffLaserSightComponent._updateLaserPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.LSBuffLaserSightComponent"
}

### LSBuffLaserSightComponent.LSBuffLaserSightComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.LSBuffLaserSightComponent"
}

### LSBuffLaserSightComponent.StrParam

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

### LSBuffLaserSightComponent._logger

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

### LSBuffLaserSightComponent.groupComponent

- Kind: function
- Signature: (**specs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LSBuffLaserSightComponent.isRendererPipelineDeferred

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LSBuffLaserSightComponent.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LSBuffLaserSightComponent.old_div

- Kind: function
- Signature: (a, b)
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

- LSBuffLaserSightComponent.CallbackDelayer — DECLARES_METHOD → LSBuffLaserSightComponent.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- LSBuffLaserSightComponent.CallbackDelayer — DECLARES_METHOD → LSBuffLaserSightComponent.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- LSBuffLaserSightComponent.CallbackDelayer — DECLARES_METHOD → LSBuffLaserSightComponent.CallbackDelayer.delayCallback (Runtime class dictionary)
- LSBuffLaserSightComponent.CallbackDelayer — DECLARES_METHOD → LSBuffLaserSightComponent.CallbackDelayer.destroy (Runtime class dictionary)
- LSBuffLaserSightComponent.CallbackDelayer — DECLARES_METHOD → LSBuffLaserSightComponent.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- LSBuffLaserSightComponent.CallbackDelayer — DECLARES_METHOD → LSBuffLaserSightComponent.CallbackDelayer.stopCallback (Runtime class dictionary)
- LSBuffLaserSightComponent.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- LSBuffLaserSightComponent.CollisionFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- LSBuffLaserSightComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffLaserSightComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffLaserSightComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffLaserSightComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffLaserSightComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffLaserSightComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffLaserSightComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffLaserSightComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffLaserSightComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffLaserSightComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffLaserSightComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffLaserSightComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffLaserSightComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffLaserSightComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffLaserSightComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffLaserSightComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffLaserSightComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffLaserSightComponent.FloatParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffLaserSightComponent.LSBuffLaserSightComponent — DECLARES_METHOD → LSBuffLaserSightComponent.LSBuffLaserSightComponent._onAvatarReady (Runtime class dictionary)
- LSBuffLaserSightComponent.LSBuffLaserSightComponent — DECLARES_METHOD → LSBuffLaserSightComponent.LSBuffLaserSightComponent._onLoaded (Runtime class dictionary)
- LSBuffLaserSightComponent.LSBuffLaserSightComponent — DECLARES_METHOD → LSBuffLaserSightComponent.LSBuffLaserSightComponent._updateLaserPoint (Runtime class dictionary)
- LSBuffLaserSightComponent.LSBuffLaserSightComponent — DECLARES_METHOD → LSBuffLaserSightComponent.LSBuffLaserSightComponent.onDestroy (Runtime class dictionary)
- LSBuffLaserSightComponent.LSBuffLaserSightComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffLaserSightComponent.StrParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffLaserSightComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- LSBuffLaserSightComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- LSBuffLaserSightComponent — IMPORTS → Math (Runtime module namespace reference)
- LSBuffLaserSightComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:53Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 28 relationships.
