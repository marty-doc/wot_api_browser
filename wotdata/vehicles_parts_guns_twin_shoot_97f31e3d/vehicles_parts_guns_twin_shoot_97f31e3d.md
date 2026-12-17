# vehicles.parts.guns.twin_shoot runtime API

- Module: vehicles.parts.guns.twin_shoot
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:54Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### vehicles.parts.guns.twin_shoot

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ITwinShootGunComponent", 
    "ITwinShootingEvents", 
    "ITwinShootingListener", 
    "TwinShootCustomIntegrations", 
    "TwinShootingEvents", 
    "absolute_import", 
    "activateEventsContainer", 
    "createTwinShootingEvents", 
    "custom_integrations", 
    "guns_interfaces", 
    "shooting_events", 
    "typing"
  ]
}

### vehicles.parts.guns.twin_shoot.ITwinShootGunComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getActiveGunIndexes", 
    "getAfterShotDelay", 
    "getNextGunIndexes", 
    "isDoubleBarrelMode"
  ], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunComponent"
  ]
}

### vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.getActiveGunIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.ITwinShootGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/guns_interfaces.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.getAfterShotDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.ITwinShootGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/guns_interfaces.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.getNextGunIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.ITwinShootGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/guns_interfaces.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.isDoubleBarrelMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.ITwinShootGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/guns_interfaces.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.ITwinShootingEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic"
  ]
}

### vehicles.parts.guns.twin_shoot.ITwinShootingListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListener", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic"
  ]
}

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TwinShootCustomIntegrations__processAvatarActiveGunsUpdate", 
    "_processAvatarSingleDiscreteShot", 
    "detailedGunState", 
    "onActiveGunsUpdate", 
    "onAnimatedGunsUpdate", 
    "onAppearanceReady"
  ], 
  "bases": [
    "vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic"
  ]
}

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations._TwinShootCustomIntegrations__processAvatarActiveGunsUpdate

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations._processAvatarSingleDiscreteShot

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.detailedGunState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.onActiveGunsUpdate

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/custom_integrations.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.onAnimatedGunsUpdate

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/custom_integrations.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/twin_shoot/custom_integrations.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.TwinShootingEvents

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

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__getAnimatedGunIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__lateActiveGunsUpdate

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__lateAnimatedGunsUpdate

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__needDelayGunsAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.TwinShootingEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.TwinShootingEvents.processDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.TwinShootingEvents.processMultiShot

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.TwinShootingEvents.processNextGunsUpdate

- Kind: method
- Signature: (self, nextGunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents", 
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

### vehicles.parts.guns.twin_shoot.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "withDebug", 
      "withCGF"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.twin_shoot.createTwinShootingEvents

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
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.parts.guns.twin_shoot.ITwinShootGunComponent — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.getActiveGunIndexes (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.ITwinShootGunComponent — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.getAfterShotDelay (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.ITwinShootGunComponent — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.getNextGunIndexes (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.ITwinShootGunComponent — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.isDoubleBarrelMode (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.ITwinShootGunComponent — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunComponent (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.ITwinShootingEvents — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.ITwinShootingEvents — INHERITS → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.ITwinShootingListener — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingListener (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.ITwinShootingListener — INHERITS → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations._TwinShootCustomIntegrations__processAvatarActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations._processAvatarSingleDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.onActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.onAnimatedGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations — DECLARES_PROPERTY → vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.detailedGunState (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations — INHERITS → vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations — INHERITS → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__getAnimatedGunIndexes (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__lateActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__lateAnimatedGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__needDelayGunsAnimation (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootingEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootingEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootingEvents._lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootingEvents.destroy (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootingEvents.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootingEvents.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.TwinShootingEvents.processNextGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents — INHERITS → vehicles.parts.guns.common.shooting_events.GunShootingEvents (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents — INHERITS → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot — IMPORTS → typing (Runtime module namespace reference)
- vehicles.parts.guns.twin_shoot — IMPORTS → vehicles.parts.guns.twin_shoot.custom_integrations (Runtime module namespace reference)
- vehicles.parts.guns.twin_shoot — IMPORTS → vehicles.parts.guns.twin_shoot.guns_interfaces (Runtime module namespace reference)
- vehicles.parts.guns.twin_shoot — IMPORTS → vehicles.parts.guns.twin_shoot.shooting_events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:54Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 34 relationships.
