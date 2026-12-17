# LSBuffLaserSightComponent runtime API

- Module: LSBuffLaserSightComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:01Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### LSBuffLaserSightComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "attribute_count": 6, 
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
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### LSBuffLaserSightComponent.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffLaserSightComponent.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### LSBuffLaserSightComponent.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffLaserSightComponent.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffLaserSightComponent.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffLaserSightComponent.CollisionFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### LSBuffLaserSightComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent", 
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
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent", 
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
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent", 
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

### LSBuffLaserSightComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.DynamicScriptComponent", 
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
  "attribute_count": 2, 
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
  "attribute_count": 7, 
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
  "owner_class": "LSBuffLaserSightComponent.LSBuffLaserSightComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffLaserSightComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffLaserSightComponent.LSBuffLaserSightComponent._onLoaded

- Kind: method
- Signature: (self, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.LSBuffLaserSightComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceRefs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffLaserSightComponent.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffLaserSightComponent.LSBuffLaserSightComponent._updateLaserPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.LSBuffLaserSightComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffLaserSightComponent.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffLaserSightComponent.LSBuffLaserSightComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffLaserSightComponent.LSBuffLaserSightComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffLaserSightComponent.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffLaserSightComponent.StrParam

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

### LSBuffLaserSightComponent.isRendererPipelineDeferred

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffLaserSightComponent.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### LSBuffLaserSightComponent.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/past/utils/__init__.py", 
    "first_line": 85, 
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

- 2026-12-17T13:04:01Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 28 relationships.
