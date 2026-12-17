# LSBeamTargetComponent runtime API

- Module: LSBeamTargetComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:50Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### LSBeamTargetComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BeamParam", 
    "BeamRibbonComponent", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "DynamicScriptComponent", 
    "GenericComponents", 
    "HierarchyComponent", 
    "LSBeamTargetComponent", 
    "LSPrefabs", 
    "Math", 
    "TYPE_CHECKING", 
    "TimeInterval", 
    "_BEAM_NAME_TO_PREFAB_KEY", 
    "_logger", 
    "absolute_import", 
    "functools", 
    "getPrefabPath", 
    "listvalues", 
    "logging"
  ]
}

### LSBeamTargetComponent.BeamParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSBeamTargetComponent.BeamRibbonComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "lifetime", 
    "prevUpdateTime", 
    "target"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### LSBeamTargetComponent.BeamRibbonComponent.lifetime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBeamTargetComponent.BeamRibbonComponent"
}

### LSBeamTargetComponent.BeamRibbonComponent.prevUpdateTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "LSBeamTargetComponent.BeamRibbonComponent"
}

### LSBeamTargetComponent.BeamRibbonComponent.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "LSBeamTargetComponent.BeamRibbonComponent"
}

### LSBeamTargetComponent.CallbackDelayer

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

### LSBeamTargetComponent.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.CallbackDelayer", 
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

### LSBeamTargetComponent.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.CallbackDelayer", 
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

### LSBeamTargetComponent.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.CallbackDelayer", 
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

### LSBeamTargetComponent.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.CallbackDelayer", 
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

### LSBeamTargetComponent.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.CallbackDelayer", 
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

### LSBeamTargetComponent.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.CallbackDelayer", 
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

### LSBeamTargetComponent.DynamicScriptComponent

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

### LSBeamTargetComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent", 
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

### LSBeamTargetComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent"
}

### LSBeamTargetComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent"
}

### LSBeamTargetComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent", 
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

### LSBeamTargetComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent"
}

### LSBeamTargetComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent", 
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

### LSBeamTargetComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent", 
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

### LSBeamTargetComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBeamTargetComponent.DynamicScriptComponent"
}

### LSBeamTargetComponent.HierarchyComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "parent", 
    "reset"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### LSBeamTargetComponent.HierarchyComponent.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "LSBeamTargetComponent.HierarchyComponent"
}

### LSBeamTargetComponent.HierarchyComponent.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: CGF.HierarchyComponent) -> None


Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.HierarchyComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: CGF.HierarchyComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### LSBeamTargetComponent.LSBeamTargetComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_DMG_BEAM_Y_OFFSET", 
    "_UPDATE_TICK_LENGTH", 
    "_applyEffect", 
    "_beamVisibilityUpdate", 
    "_onAvatarReady", 
    "_onDmgGameObjectLoaded", 
    "_onGameObjectLoaded", 
    "_removeDMGEffect", 
    "_safeActivate", 
    "_safeDeactivate", 
    "_safeRemove", 
    "_setBeamActive", 
    "applyEffects", 
    "onDestroy", 
    "removeEffects", 
    "showDamage"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSBeamTargetComponent.LSBeamTargetComponent._applyEffect

- Kind: method
- Signature: (self, entityId, beamParam, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entityId", 
      "beamParam", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBeamTargetComponent.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.LSBeamTargetComponent._beamVisibilityUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBeamTargetComponent.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.LSBeamTargetComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBeamTargetComponent.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.LSBeamTargetComponent._onDmgGameObjectLoaded

- Kind: method
- Signature: (self, entityId, beamName, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "entityId", 
      "beamName", 
      "objects", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBeamTargetComponent.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.LSBeamTargetComponent._onGameObjectLoaded

- Kind: method
- Signature: (self, entity, beamName, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "entity", 
      "beamName", 
      "objects", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBeamTargetComponent.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.LSBeamTargetComponent._removeDMGEffect

- Kind: method
- Signature: (self, entityId, beamName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityId", 
      "beamName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBeamTargetComponent.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.LSBeamTargetComponent._safeActivate

- Kind: method
- Signature: (queue, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "queue", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBeamTargetComponent.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.LSBeamTargetComponent._safeDeactivate

- Kind: method
- Signature: (queue, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "queue", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBeamTargetComponent.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.LSBeamTargetComponent._safeRemove

- Kind: method
- Signature: (queue, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "queue", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBeamTargetComponent.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.LSBeamTargetComponent._setBeamActive

- Kind: method
- Signature: (self, entityId, isActive, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entityId", 
      "isActive", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBeamTargetComponent.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.LSBeamTargetComponent.applyEffects

- Kind: method
- Signature: (self, beamName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "beamName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBeamTargetComponent.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.LSBeamTargetComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBeamTargetComponent.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.LSBeamTargetComponent.removeEffects

- Kind: method
- Signature: (self, vehiclesIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehiclesIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBeamTargetComponent.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.LSBeamTargetComponent.showDamage

- Kind: method
- Signature: (self, entityId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.LSBeamTargetComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBeamTargetComponent.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.LSPrefabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "BEAM_DAMAGE", 
    "BEAM_IDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSBeamTargetComponent.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### LSBeamTargetComponent.TimeInterval

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_TimeInterval__callbackID", 
    "_TimeInterval__interval", 
    "_TimeInterval__invoke", 
    "_TimeInterval__name", 
    "_TimeInterval__obj", 
    "isStarted", 
    "restart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSBeamTargetComponent.TimeInterval._TimeInterval__invoke

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.TimeInterval.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.TimeInterval.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.TimeInterval.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent.TimeInterval.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBeamTargetComponent.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBeamTargetComponent._logger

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

### LSBeamTargetComponent.getPrefabPath

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### LSBeamTargetComponent.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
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

- LSBeamTargetComponent.BeamParam — INHERITS → __builtin__.object (Runtime class __bases__)
- LSBeamTargetComponent.BeamRibbonComponent — DECLARES_PROPERTY → LSBeamTargetComponent.BeamRibbonComponent.lifetime (Runtime property descriptor)
- LSBeamTargetComponent.BeamRibbonComponent — DECLARES_PROPERTY → LSBeamTargetComponent.BeamRibbonComponent.prevUpdateTime (Runtime property descriptor)
- LSBeamTargetComponent.BeamRibbonComponent — DECLARES_PROPERTY → LSBeamTargetComponent.BeamRibbonComponent.target (Runtime property descriptor)
- LSBeamTargetComponent.BeamRibbonComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- LSBeamTargetComponent.CallbackDelayer — DECLARES_METHOD → LSBeamTargetComponent.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- LSBeamTargetComponent.CallbackDelayer — DECLARES_METHOD → LSBeamTargetComponent.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- LSBeamTargetComponent.CallbackDelayer — DECLARES_METHOD → LSBeamTargetComponent.CallbackDelayer.delayCallback (Runtime class dictionary)
- LSBeamTargetComponent.CallbackDelayer — DECLARES_METHOD → LSBeamTargetComponent.CallbackDelayer.destroy (Runtime class dictionary)
- LSBeamTargetComponent.CallbackDelayer — DECLARES_METHOD → LSBeamTargetComponent.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- LSBeamTargetComponent.CallbackDelayer — DECLARES_METHOD → LSBeamTargetComponent.CallbackDelayer.stopCallback (Runtime class dictionary)
- LSBeamTargetComponent.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- LSBeamTargetComponent.DynamicScriptComponent — DECLARES_METHOD → LSBeamTargetComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBeamTargetComponent.DynamicScriptComponent — DECLARES_METHOD → LSBeamTargetComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBeamTargetComponent.DynamicScriptComponent — DECLARES_METHOD → LSBeamTargetComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBeamTargetComponent.DynamicScriptComponent — DECLARES_METHOD → LSBeamTargetComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBeamTargetComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBeamTargetComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBeamTargetComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBeamTargetComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBeamTargetComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBeamTargetComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBeamTargetComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBeamTargetComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBeamTargetComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBeamTargetComponent.HierarchyComponent — DECLARES_METHOD → LSBeamTargetComponent.HierarchyComponent.reset (Runtime class dictionary)
- LSBeamTargetComponent.HierarchyComponent — DECLARES_PROPERTY → LSBeamTargetComponent.HierarchyComponent.parent (Runtime property descriptor)
- LSBeamTargetComponent.HierarchyComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- LSBeamTargetComponent.LSBeamTargetComponent — DECLARES_METHOD → LSBeamTargetComponent.LSBeamTargetComponent._applyEffect (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent — DECLARES_METHOD → LSBeamTargetComponent.LSBeamTargetComponent._beamVisibilityUpdate (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent — DECLARES_METHOD → LSBeamTargetComponent.LSBeamTargetComponent._onAvatarReady (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent — DECLARES_METHOD → LSBeamTargetComponent.LSBeamTargetComponent._onDmgGameObjectLoaded (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent — DECLARES_METHOD → LSBeamTargetComponent.LSBeamTargetComponent._onGameObjectLoaded (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent — DECLARES_METHOD → LSBeamTargetComponent.LSBeamTargetComponent._removeDMGEffect (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent — DECLARES_METHOD → LSBeamTargetComponent.LSBeamTargetComponent._safeActivate (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent — DECLARES_METHOD → LSBeamTargetComponent.LSBeamTargetComponent._safeDeactivate (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent — DECLARES_METHOD → LSBeamTargetComponent.LSBeamTargetComponent._safeRemove (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent — DECLARES_METHOD → LSBeamTargetComponent.LSBeamTargetComponent._setBeamActive (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent — DECLARES_METHOD → LSBeamTargetComponent.LSBeamTargetComponent.applyEffects (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent — DECLARES_METHOD → LSBeamTargetComponent.LSBeamTargetComponent.onDestroy (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent — DECLARES_METHOD → LSBeamTargetComponent.LSBeamTargetComponent.removeEffects (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent — DECLARES_METHOD → LSBeamTargetComponent.LSBeamTargetComponent.showDamage (Runtime class dictionary)
- LSBeamTargetComponent.LSBeamTargetComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBeamTargetComponent.LSPrefabs — INHERITS → __builtin__.object (Runtime class __bases__)
- LSBeamTargetComponent.TimeInterval — DECLARES_METHOD → LSBeamTargetComponent.TimeInterval._TimeInterval__invoke (Runtime class dictionary)
- LSBeamTargetComponent.TimeInterval — DECLARES_METHOD → LSBeamTargetComponent.TimeInterval.isStarted (Runtime class dictionary)
- LSBeamTargetComponent.TimeInterval — DECLARES_METHOD → LSBeamTargetComponent.TimeInterval.restart (Runtime class dictionary)
- LSBeamTargetComponent.TimeInterval — DECLARES_METHOD → LSBeamTargetComponent.TimeInterval.start (Runtime class dictionary)
- LSBeamTargetComponent.TimeInterval — DECLARES_METHOD → LSBeamTargetComponent.TimeInterval.stop (Runtime class dictionary)
- LSBeamTargetComponent.TimeInterval — INHERITS → __builtin__.object (Runtime class __bases__)
- LSBeamTargetComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- LSBeamTargetComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- LSBeamTargetComponent — IMPORTS → CGF (Runtime module namespace reference)
- LSBeamTargetComponent — IMPORTS → GenericComponents (Runtime module namespace reference)
- LSBeamTargetComponent — IMPORTS → Math (Runtime module namespace reference)
- LSBeamTargetComponent — IMPORTS → functools (Runtime module namespace reference)
- LSBeamTargetComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:50Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 53 relationships.
