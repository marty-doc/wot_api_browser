# vehicles.parts.guns.twin_shoot runtime API

- Module: vehicles.parts.guns.twin_shoot
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:50Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### vehicles.parts.guns.twin_shoot

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "attribute_count": 6, 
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
  "owner_class": "vehicles.parts.guns.twin_shoot.ITwinShootGunComponent"
}

### vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.getAfterShotDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.ITwinShootGunComponent"
}

### vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.getNextGunIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.ITwinShootGunComponent"
}

### vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.isDoubleBarrelMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.ITwinShootGunComponent"
}

### vehicles.parts.guns.twin_shoot.ITwinShootingEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "attribute_count": 2, 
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
  "attribute_count": 9, 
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
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations._processAvatarSingleDiscreteShot

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations"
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
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.onAnimatedGunsUpdate

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.TwinShootingEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__lateActiveGunsUpdate

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__lateAnimatedGunsUpdate

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__needDelayGunsAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

### vehicles.parts.guns.twin_shoot.TwinShootingEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

### vehicles.parts.guns.twin_shoot.TwinShootingEvents.processDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

### vehicles.parts.guns.twin_shoot.TwinShootingEvents.processMultiShot

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

### vehicles.parts.guns.twin_shoot.TwinShootingEvents.processNextGunsUpdate

- Kind: method
- Signature: (self, nextGunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

### vehicles.parts.guns.twin_shoot.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.parts.guns.twin_shoot.createTwinShootingEvents

- Kind: function
- Signature: (*args, **kwargs)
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

- 2026-12-13T12:37:50Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 34 relationships.
