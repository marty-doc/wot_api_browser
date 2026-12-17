# vehicles.parts.guns.twin_shoot.shooting_events runtime API

- Module: vehicles.parts.guns.twin_shoot.shooting_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:55Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### vehicles.parts.guns.twin_shoot.shooting_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "GunShootingCoreIntegration", 
    "GunShootingEvents", 
    "GunShootingEventsDebugger", 
    "ITwinShootingEventsLogic", 
    "ITwinShootingListenerLogic", 
    "TwinShootingCoreIntegration", 
    "TwinShootingEvents", 
    "TwinShootingEventsDebugger", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration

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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration.onDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration", 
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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration.onMultiShot

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration", 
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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents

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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._GunShootingEvents__lateAppearanceReady

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processMultiShot

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEventsDebugger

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

### vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingEventsLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onActiveGunsUpdate", 
    "onAnimatedGunsUpdate", 
    "processNextGunsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingEventsLogic.processNextGunsUpdate

- Kind: method
- Signature: (self, nextGunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingEventsLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextGunIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/guns_interfaces.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onActiveGunsUpdate", 
    "onAnimatedGunsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic.onActiveGunsUpdate

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/guns_interfaces.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic.onAnimatedGunsUpdate

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/guns_interfaces.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingCoreIntegration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic"
  ]
}

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_TwinShootingEvents__getAnimatedGunIndexes", 
    "_TwinShootingEvents__lateActiveGunsUpdate", 
    "_TwinShootingEvents__lateAnimatedGunsUpdate", 
    "_TwinShootingEvents__needDelayGunsAnimation", 
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "_lateSubscribe", 
    "destroy", 
    "processDiscreteShot", 
    "processMultiShot", 
    "processNextGunsUpdate"
  ], 
  "bases": [
    "vehicles.parts.guns.common.shooting_events.GunShootingEvents", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic"
  ]
}

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__getAnimatedGunIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunIndexes", 
      "nextGunIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/shooting_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__lateActiveGunsUpdate

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/shooting_events.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__lateAnimatedGunsUpdate

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/shooting_events.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__needDelayGunsAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/shooting_events.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/shooting_events.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/shooting_events.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/shooting_events.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/shooting_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.processDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/shooting_events.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.processMultiShot

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/shooting_events.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.processNextGunsUpdate

- Kind: method
- Signature: (self, nextGunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextGunIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/shooting_events.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_EVENTS_DEBUG_PREFIX"
  ], 
  "bases": [
    "vehicles.parts.guns.common.shooting_events.GunShootingEventsDebugger"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration — INHERITS → vehicles.components.component_events.VehicleComponentEventsCoreIntegration (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEventsDebugger — INHERITS → events_containers.components.common.events.ClientComponentEventsDebugger (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._GunShootingEvents__lateAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._getComponent (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.destroy (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processAppearanceReset (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingEventsLogic — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingEventsLogic.processNextGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic.onActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic.onAnimatedGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingCoreIntegration — INHERITS → vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingCoreIntegration — INHERITS → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEventsDebugger — INHERITS → vehicles.parts.guns.common.shooting_events.GunShootingEventsDebugger (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__getAnimatedGunIndexes (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__lateActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__lateAnimatedGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__needDelayGunsAnimation (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.destroy (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.processNextGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents — INHERITS → vehicles.parts.guns.common.shooting_events.GunShootingEvents (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents — INHERITS → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicles.parts.guns.twin_shoot.shooting_events — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:55Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 41 relationships.
