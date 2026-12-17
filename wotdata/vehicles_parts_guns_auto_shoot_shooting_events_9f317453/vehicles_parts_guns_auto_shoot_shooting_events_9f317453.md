# vehicles.parts.guns.auto_shoot.shooting_events runtime API

- Module: vehicles.parts.guns.auto_shoot.shooting_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:53Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### vehicles.parts.guns.auto_shoot.shooting_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AutoShootingCoreIntegration", 
    "AutoShootingEvents", 
    "AutoShootingEventsDebugger", 
    "BigWorld", 
    "CONTINUOUS_ACTIVATION_DELTA", 
    "CallbackDelayer", 
    "GunShootingCoreIntegration", 
    "GunShootingEvents", 
    "GunShootingEventsDebugger", 
    "IAutoShootingEventsLogic", 
    "IAutoShootingListenerLogic", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "eventHandler", 
    "gun_events", 
    "math_utils", 
    "typing"
  ]
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onContinuousBurstActivation", 
    "onContinuousBurstDeactivation", 
    "onShotRateUpdate"
  ], 
  "bases": [
    "vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration", 
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic"
  ]
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration.onContinuousBurstActivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration.onContinuousBurstDeactivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration.onShotRateUpdate

- Kind: method
- Signature: (self, rate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_AutoShootingEvents__activateBurst", 
    "_AutoShootingEvents__activateContinuousBurst", 
    "_AutoShootingEvents__deactivateBurst", 
    "_AutoShootingEvents__deactivateContinuousBurst", 
    "_AutoShootingEvents__destroyBurst", 
    "_AutoShootingEvents__lateBurstActivation", 
    "_AutoShootingEvents__lateContinuousBurstActivation", 
    "_AutoShootingEvents__lateShotRateUpdate", 
    "_AutoShootingEvents__needDelayContinuousBurst", 
    "_AutoShootingEvents__switchBurstPhase", 
    "_AutoShootingEvents__tryActivateContinuousBurst", 
    "_AutoShootingEvents__updateContinuousBurst", 
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "_lateSubscribe", 
    "destroy", 
    "processAppearanceReady", 
    "processDiscreteShot", 
    "updateAutoShootingState"
  ], 
  "bases": [
    "vehicles.parts.guns.common.shooting_events.GunShootingEvents", 
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic"
  ]
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__activateBurst

- Kind: method
- Signature: (self, isContinuousBurst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isContinuousBurst"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__activateContinuousBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__deactivateBurst

- Kind: method
- Signature: (self, isContinuousInProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isContinuousInProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__deactivateContinuousBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__destroyBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__lateBurstActivation

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__lateContinuousBurstActivation

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__lateShotRateUpdate

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__needDelayContinuousBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__switchBurstPhase

- Kind: method
- Signature: (self, isContinuousBurst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isContinuousBurst"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__tryActivateContinuousBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__updateContinuousBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.processDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.updateAutoShootingState

- Kind: method
- Signature: (self, componentState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_EVENTS_DEBUG_PREFIX"
  ], 
  "bases": [
    "vehicles.parts.guns.common.shooting_events.GunShootingEventsDebugger"
  ]
}

### vehicles.parts.guns.auto_shoot.shooting_events.CONTINUOUS_ACTIVATION_DELTA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer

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

### vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer", 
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

### vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer", 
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

### vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer", 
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

### vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer", 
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

### vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer", 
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

### vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer", 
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

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onDiscreteShot", 
    "onMultiShot"
  ], 
  "bases": [
    "vehicles.components.component_events.VehicleComponentEventsCoreIntegration", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
  ]
}

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration.onDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/shooting_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration.onMultiShot

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/shooting_events.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_GunShootingEvents__lateAppearanceReady", 
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "_getComponent", 
    "_lateSubscribe", 
    "destroy", 
    "lateSubscribe", 
    "processAppearanceReady", 
    "processAppearanceReset", 
    "processDiscreteShot", 
    "processMultiShot"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic"
  ]
}

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._GunShootingEvents__lateAppearanceReady

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/shooting_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/shooting_events.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/shooting_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/shooting_events.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/shooting_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/shooting_events.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/shooting_events.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/shooting_events.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/shooting_events.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/shooting_events.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processMultiShot

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/shooting_events.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_EVENTS_DEBUG_PREFIX"
  ], 
  "bases": [
    "events_containers.components.common.events.ClientComponentEventsDebugger"
  ]
}

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingEventsLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "onBurstActivation", 
    "onBurstDeactivation", 
    "onContinuousBurstActivation", 
    "onContinuousBurstDeactivation", 
    "onContinuousBurstUpdate", 
    "onShotRateUpdate", 
    "updateAutoShootingState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingEventsLogic.updateAutoShootingState

- Kind: method
- Signature: (self, componentState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingEventsLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onBurstActivation", 
    "onBurstDeactivation", 
    "onContinuousBurstActivation", 
    "onContinuousBurstDeactivation", 
    "onContinuousBurstUpdate", 
    "onShotRateUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onBurstActivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onBurstDeactivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onContinuousBurstActivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onContinuousBurstDeactivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onContinuousBurstUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onShotRateUpdate

- Kind: method
- Signature: (self, rate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.shooting_events.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicles.parts.guns.auto_shoot.shooting_events.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 12, 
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

- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration.onContinuousBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration.onContinuousBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration.onShotRateUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration — INHERITS → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration — INHERITS → vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEventsDebugger — INHERITS → vehicles.parts.guns.common.shooting_events.GunShootingEventsDebugger (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__activateBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__activateContinuousBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__deactivateBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__deactivateContinuousBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__destroyBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__lateBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__lateContinuousBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__lateShotRateUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__needDelayContinuousBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__switchBurstPhase (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__tryActivateContinuousBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__updateContinuousBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.destroy (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.processAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.updateAutoShootingState (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — INHERITS → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents — INHERITS → vehicles.parts.guns.common.shooting_events.GunShootingEvents (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.delayCallback (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.destroy (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.stopCallback (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration — INHERITS → vehicles.components.component_events.VehicleComponentEventsCoreIntegration (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEventsDebugger — INHERITS → events_containers.components.common.events.ClientComponentEventsDebugger (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._GunShootingEvents__lateAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._getComponent (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.destroy (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processAppearanceReset (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingEventsLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingEventsLogic.updateAutoShootingState (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onContinuousBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onContinuousBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onContinuousBurstUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onShotRateUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicles.parts.guns.auto_shoot.shooting_events — IMPORTS → cgf_events.gun_events (Runtime module namespace reference)
- vehicles.parts.guns.auto_shoot.shooting_events — IMPORTS → math_utils (Runtime module namespace reference)
- vehicles.parts.guns.auto_shoot.shooting_events — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:53Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 65 relationships.
