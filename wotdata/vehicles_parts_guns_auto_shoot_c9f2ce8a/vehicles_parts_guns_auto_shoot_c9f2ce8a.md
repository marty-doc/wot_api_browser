# vehicles.parts.guns.auto_shoot runtime API

- Module: vehicles.parts.guns.auto_shoot
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:49Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### vehicles.parts.guns.auto_shoot

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AutoShootCustomIntegrations", 
    "AutoShootingEvents", 
    "IAutoShootDispersionState", 
    "IAutoShootGunComponent", 
    "IAutoShootGunComponentState", 
    "IAutoShootingEvents", 
    "IAutoShootingListener", 
    "absolute_import", 
    "activateEventsContainer", 
    "createAutoShootingEvents", 
    "custom_integrations", 
    "guns_interfaces", 
    "shooting_events", 
    "typing"
  ]
}

### vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_AutoShootCustomIntegrations__processAvatarContinuousActivation", 
    "_AutoShootCustomIntegrations__processAvatarContinuousDeactivation", 
    "onContinuousBurstActivation", 
    "onContinuousBurstDeactivation", 
    "onContinuousBurstUpdate"
  ], 
  "bases": [
    "vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations", 
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic"
  ]
}

### vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations._AutoShootCustomIntegrations__processAvatarContinuousActivation

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations"
}

### vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations._AutoShootCustomIntegrations__processAvatarContinuousDeactivation

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations"
}

### vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations.onContinuousBurstActivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations"
}

### vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations.onContinuousBurstDeactivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations"
}

### vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations.onContinuousBurstUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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

### vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__activateBurst

- Kind: method
- Signature: (self, isContinuousBurst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__activateContinuousBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__deactivateBurst

- Kind: method
- Signature: (self, isContinuousInProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__deactivateContinuousBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__destroyBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__lateBurstActivation

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__lateContinuousBurstActivation

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__lateShotRateUpdate

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__needDelayContinuousBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__switchBurstPhase

- Kind: method
- Signature: (self, isContinuousBurst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__tryActivateContinuousBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__updateContinuousBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents._lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents.processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents.processDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.AutoShootingEvents.updateAutoShootingState

- Kind: method
- Signature: (self, componentState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.AutoShootingEvents"
}

### vehicles.parts.guns.auto_shoot.IAutoShootDispersionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getCurrentDispersionFactor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.auto_shoot.IAutoShootDispersionState.getCurrentDispersionFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.IAutoShootDispersionState"
}

### vehicles.parts.guns.auto_shoot.IAutoShootGunComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getComponentState", 
    "getDispersionState"
  ], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunComponent"
  ]
}

### vehicles.parts.guns.auto_shoot.IAutoShootGunComponent.getComponentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.IAutoShootGunComponent"
}

### vehicles.parts.guns.auto_shoot.IAutoShootGunComponent.getDispersionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.IAutoShootGunComponent"
}

### vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getDefaultShotRatePerSecond", 
    "getGroupShotInterval", 
    "getShotRatePerSecond", 
    "isContinuousShooting", 
    "isShooting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState.getDefaultShotRatePerSecond

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState"
}

### vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState.getGroupShotInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState"
}

### vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState.getShotRatePerSecond

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState"
}

### vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState.isContinuousShooting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState"
}

### vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState.isShooting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState"
}

### vehicles.parts.guns.auto_shoot.IAutoShootingEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents", 
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic"
  ]
}

### vehicles.parts.guns.auto_shoot.IAutoShootingListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListener", 
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic"
  ]
}

### vehicles.parts.guns.auto_shoot.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.parts.guns.auto_shoot.createAutoShootingEvents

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

- vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations._AutoShootCustomIntegrations__processAvatarContinuousActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations._AutoShootCustomIntegrations__processAvatarContinuousDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations.onContinuousBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations.onContinuousBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations.onContinuousBurstUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations — INHERITS → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.AutoShootCustomIntegrations — INHERITS → vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__activateBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__activateContinuousBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__deactivateBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__deactivateContinuousBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__destroyBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__lateBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__lateContinuousBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__lateShotRateUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__needDelayContinuousBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__switchBurstPhase (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__tryActivateContinuousBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents._AutoShootingEvents__updateContinuousBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents._lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents.destroy (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents.processAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.AutoShootingEvents.updateAutoShootingState (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — INHERITS → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.AutoShootingEvents — INHERITS → vehicles.parts.guns.common.shooting_events.GunShootingEvents (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.IAutoShootDispersionState — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.IAutoShootDispersionState.getCurrentDispersionFactor (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.IAutoShootDispersionState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState.getDefaultShotRatePerSecond (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState.getGroupShotInterval (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState.getShotRatePerSecond (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState.isContinuousShooting (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState.isShooting (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.IAutoShootGunComponentState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.IAutoShootGunComponent — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.IAutoShootGunComponent.getComponentState (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.IAutoShootGunComponent — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.IAutoShootGunComponent.getDispersionState (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.IAutoShootGunComponent — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunComponent (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.IAutoShootingEvents — INHERITS → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.IAutoShootingEvents — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.IAutoShootingListener — INHERITS → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.IAutoShootingListener — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingListener (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot — IMPORTS → typing (Runtime module namespace reference)
- vehicles.parts.guns.auto_shoot — IMPORTS → vehicles.parts.guns.auto_shoot.custom_integrations (Runtime module namespace reference)
- vehicles.parts.guns.auto_shoot — IMPORTS → vehicles.parts.guns.auto_shoot.guns_interfaces (Runtime module namespace reference)
- vehicles.parts.guns.auto_shoot — IMPORTS → vehicles.parts.guns.auto_shoot.shooting_events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:49Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 47 relationships.
