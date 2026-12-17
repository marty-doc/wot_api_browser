# cgf_components.rocket_acceleration_component runtime API

- Module: cgf_components.rocket_acceleration_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:47Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### cgf_components.rocket_acceleration_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "DebugTextComponent", 
    "HAS_DEV_RESOURCES", 
    "IS_CLIENT", 
    "ROCKET_ACCELERATION_STATE", 
    "RocketAccelerationController", 
    "RocketAccelerationStateListener", 
    "RocketAccelerationSystem", 
    "RocketAccelerationTerrainEffect", 
    "SoundEvents", 
    "VSEComponent", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "partial", 
    "registerComponent"
  ]
}

### cgf_components.rocket_acceleration_component.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.rocket_acceleration_component.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rocket_acceleration_component.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rocket_acceleration_component.ComponentProperty"
}

### cgf_components.rocket_acceleration_component.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rocket_acceleration_component.ComponentProperty"
}

### cgf_components.rocket_acceleration_component.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.rocket_acceleration_component.ComponentProperty"
}

### cgf_components.rocket_acceleration_component.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.rocket_acceleration_component.ComponentProperty"
}

### cgf_components.rocket_acceleration_component.DebugTextComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "addFrameText", 
    "setText"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.rocket_acceleration_component.DebugTextComponent.addFrameText

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addFrameText(self: GameplayDebug.DebugTextComponent, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.DebugTextComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addFrameText(self: GameplayDebug.DebugTextComponent, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.rocket_acceleration_component.DebugTextComponent.setText

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setText(self: GameplayDebug.DebugTextComponent, arg0: unicode, arg1: Vector3, arg2: Vector4) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.DebugTextComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setText(self: GameplayDebug.DebugTextComponent, arg0: unicode, arg1: Vector3, arg2: Vector4) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.rocket_acceleration_component.HAS_DEV_RESOURCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.rocket_acceleration_component.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.rocket_acceleration_component.ROCKET_ACCELERATION_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "DEPLOYING", 
    "DISABLED", 
    "EMPTY", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

### cgf_components.rocket_acceleration_component.ROCKET_ACCELERATION_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.ROCKET_ACCELERATION_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rocket_acceleration_component.RocketAccelerationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_RocketAccelerationController__initAppearance", 
    "_RocketAccelerationController__onLoaded", 
    "_RocketAccelerationController__tryUpdatePrefab", 
    "cleanup", 
    "lifeCycleEvents", 
    "onDestroy", 
    "onLeaveWorld", 
    "sendStateToAllSubscribers", 
    "set_stateStatus", 
    "subscribe", 
    "tryActivate", 
    "unsubscribe", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent"
  ]
}

### cgf_components.rocket_acceleration_component.RocketAccelerationController._RocketAccelerationController__initAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rocket_acceleration_component.RocketAccelerationController._RocketAccelerationController__onLoaded

- Kind: method
- Signature: (self, path, root, _, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "path", 
      "root", 
      "_", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rocket_acceleration_component.RocketAccelerationController._RocketAccelerationController__tryUpdatePrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rocket_acceleration_component.RocketAccelerationController.cleanup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rocket_acceleration_component.RocketAccelerationController.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController"
}

### cgf_components.rocket_acceleration_component.RocketAccelerationController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rocket_acceleration_component.RocketAccelerationController.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rocket_acceleration_component.RocketAccelerationController.sendStateToAllSubscribers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rocket_acceleration_component.RocketAccelerationController.set_stateStatus

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.rocket_acceleration_component.RocketAccelerationController.subscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "tryActivateCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rocket_acceleration_component.RocketAccelerationController.tryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rocket_acceleration_component.RocketAccelerationController.unsubscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "tryActivateCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rocket_acceleration_component.RocketAccelerationController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController"
}

### cgf_components.rocket_acceleration_component.RocketAccelerationStateListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "end", 
    "endDuration", 
    "idle", 
    "soundActiveNPC", 
    "soundActivePC", 
    "soundDisable", 
    "soundEmpty", 
    "soundReady", 
    "soundStopNPC", 
    "soundStopPC", 
    "sound_l", 
    "sound_r", 
    "start", 
    "startDuration", 
    "vseComponent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.rocket_acceleration_component.RocketAccelerationSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AccelerationActivated", 
    "AccelerationDeactivated", 
    "Reactions", 
    "RocketAccelerationControllerAccess", 
    "VSEComponentAccess", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.rocket_acceleration_component.RocketAccelerationSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rocket_acceleration_component.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rocket_acceleration_component.RocketAccelerationTerrainEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "ground", 
    "sand", 
    "snow", 
    "stone"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.rocket_acceleration_component.SoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ROCKET_ACCELERATION_ACTIVE_NPC", 
    "ROCKET_ACCELERATION_ACTIVE_PC", 
    "ROCKET_ACCELERATION_DISABLE", 
    "ROCKET_ACCELERATION_EMPTY", 
    "ROCKET_ACCELERATION_READY", 
    "ROCKET_ACCELERATION_STOP_NPC", 
    "ROCKET_ACCELERATION_STOP_PC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.rocket_acceleration_component.VSEComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "context", 
    "setInputParameter", 
    "setOptionalInputParam", 
    "setVariables", 
    "start", 
    "stop", 
    "triggerEvent"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.rocket_acceleration_component.VSEComponent.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rocket_acceleration_component.VSEComponent"
}

### cgf_components.rocket_acceleration_component.VSEComponent.setInputParameter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setInputParameter(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setInputParameter(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.rocket_acceleration_component.VSEComponent.setOptionalInputParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setOptionalInputParam(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setOptionalInputParam(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_components.rocket_acceleration_component.VSEComponent.setVariables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVariables(self: GenericComponents.VSEComponent, arg0: BW::ScriptDict) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVariables(self: GenericComponents.VSEComponent, arg0: BW::ScriptDict) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_components.rocket_acceleration_component.VSEComponent.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.VSEComponent) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: GenericComponents.VSEComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.rocket_acceleration_component.VSEComponent.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.VSEComponent) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: GenericComponents.VSEComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.rocket_acceleration_component.VSEComponent.triggerEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

triggerEvent(self: GenericComponents.VSEComponent, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.rocket_acceleration_component.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "triggerEvent(self: GenericComponents.VSEComponent, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_components.rocket_acceleration_component._logger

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

### cgf_components.rocket_acceleration_component.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.rocket_acceleration_component.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- cgf_components.rocket_acceleration_component.ComponentProperty — DECLARES_METHOD → cgf_components.rocket_acceleration_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.rocket_acceleration_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.rocket_acceleration_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.rocket_acceleration_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.rocket_acceleration_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.rocket_acceleration_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.rocket_acceleration_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.rocket_acceleration_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.rocket_acceleration_component.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.DebugTextComponent — DECLARES_METHOD → cgf_components.rocket_acceleration_component.DebugTextComponent.addFrameText (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.DebugTextComponent — DECLARES_METHOD → cgf_components.rocket_acceleration_component.DebugTextComponent.setText (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.DebugTextComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.ROCKET_ACCELERATION_STATE — DECLARES_METHOD → cgf_components.rocket_acceleration_component.ROCKET_ACCELERATION_STATE.toString (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — DECLARES_METHOD → cgf_components.rocket_acceleration_component.RocketAccelerationController._RocketAccelerationController__initAppearance (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — DECLARES_METHOD → cgf_components.rocket_acceleration_component.RocketAccelerationController._RocketAccelerationController__onLoaded (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — DECLARES_METHOD → cgf_components.rocket_acceleration_component.RocketAccelerationController._RocketAccelerationController__tryUpdatePrefab (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — DECLARES_METHOD → cgf_components.rocket_acceleration_component.RocketAccelerationController.cleanup (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — DECLARES_METHOD → cgf_components.rocket_acceleration_component.RocketAccelerationController.onDestroy (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — DECLARES_METHOD → cgf_components.rocket_acceleration_component.RocketAccelerationController.onLeaveWorld (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — DECLARES_METHOD → cgf_components.rocket_acceleration_component.RocketAccelerationController.sendStateToAllSubscribers (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — DECLARES_METHOD → cgf_components.rocket_acceleration_component.RocketAccelerationController.set_stateStatus (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — DECLARES_METHOD → cgf_components.rocket_acceleration_component.RocketAccelerationController.subscribe (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — DECLARES_METHOD → cgf_components.rocket_acceleration_component.RocketAccelerationController.tryActivate (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — DECLARES_METHOD → cgf_components.rocket_acceleration_component.RocketAccelerationController.unsubscribe (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — DECLARES_PROPERTY → cgf_components.rocket_acceleration_component.RocketAccelerationController.lifeCycleEvents (Runtime property descriptor)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — DECLARES_PROPERTY → cgf_components.rocket_acceleration_component.RocketAccelerationController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.RocketAccelerationController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.RocketAccelerationStateListener — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.RocketAccelerationSystem — DECLARES_METHOD → cgf_components.rocket_acceleration_component.RocketAccelerationSystem.update (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.RocketAccelerationTerrainEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.SoundEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.VSEComponent — DECLARES_METHOD → cgf_components.rocket_acceleration_component.VSEComponent.setInputParameter (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.VSEComponent — DECLARES_METHOD → cgf_components.rocket_acceleration_component.VSEComponent.setOptionalInputParam (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.VSEComponent — DECLARES_METHOD → cgf_components.rocket_acceleration_component.VSEComponent.setVariables (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.VSEComponent — DECLARES_METHOD → cgf_components.rocket_acceleration_component.VSEComponent.start (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.VSEComponent — DECLARES_METHOD → cgf_components.rocket_acceleration_component.VSEComponent.stop (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.VSEComponent — DECLARES_METHOD → cgf_components.rocket_acceleration_component.VSEComponent.triggerEvent (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.VSEComponent — DECLARES_PROPERTY → cgf_components.rocket_acceleration_component.VSEComponent.context (Runtime property descriptor)
- cgf_components.rocket_acceleration_component.VSEComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.rocket_acceleration_component — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.rocket_acceleration_component — IMPORTS → BigWorld (Runtime module namespace reference)
- cgf_components.rocket_acceleration_component — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.rocket_acceleration_component — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:47Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 44 relationships.
