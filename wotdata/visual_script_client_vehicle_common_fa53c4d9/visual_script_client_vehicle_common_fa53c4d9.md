# visual_script_client.vehicle_common runtime API

- Module: visual_script_client.vehicle_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:03Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### visual_script_client.vehicle_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "TriggerListener", 
    "TriggersManager", 
    "TunableEventBlock", 
    "TunablePlayerVehicleEventBlock", 
    "absolute_import", 
    "dependencyImporter", 
    "edgeCases", 
    "getPartName", 
    "getPartNames", 
    "getPartState"
  ]
}

### visual_script_client.vehicle_common.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.vehicle_common.DEFAULT_GUN_INSTALLATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### visual_script_client.vehicle_common.TriggerListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "destroy", 
    "onAutoAim", 
    "onPlayerContinuousBurstStart", 
    "onPlayerContinuousBurstStop", 
    "onPlayerDetectEnemy", 
    "onPlayerDetected", 
    "onPlayerDiscreteShoot", 
    "onPlayerEnterTrigger", 
    "onPlayerMove", 
    "onPlayerShotHit", 
    "onPlayerShotMissed", 
    "onPlayerUsedAoEEquipment", 
    "onPlayerVehicleDeviceEvent", 
    "onPlayerVehicleFireEvent", 
    "onPlayerVehicleTankmanEvent", 
    "onShowTracer", 
    "onSixthSenceActivated", 
    "onStunInfoUpdated", 
    "onTriggerActivated", 
    "onTriggerDeactivated", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "TriggersManager.ITriggerListener"
  ]
}

### visual_script_client.vehicle_common.TriggerListener.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onAutoAim

- Kind: method
- Signature: (self, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onPlayerContinuousBurstStart

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onPlayerContinuousBurstStop

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onPlayerDetectEnemy

- Kind: method
- Signature: (self, new, lost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onPlayerDetected

- Kind: method
- Signature: (self, isDetected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onPlayerDiscreteShoot

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onPlayerEnterTrigger

- Kind: method
- Signature: (self, trigger, enter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onPlayerMove

- Kind: method
- Signature: (self, moveCommands)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onPlayerShotHit

- Kind: method
- Signature: (self, target, flags, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onPlayerShotMissed

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onPlayerUsedAoEEquipment

- Kind: method
- Signature: (self, name, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onPlayerVehicleDeviceEvent

- Kind: method
- Signature: (self, deviceName, isCritical, isHit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onPlayerVehicleFireEvent

- Kind: method
- Signature: (self, isStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onPlayerVehicleTankmanEvent

- Kind: method
- Signature: (self, tankmanName, isHit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onShowTracer

- Kind: method
- Signature: (self, attacker, isRicochet, startPoint, velocity, gravity, maxShotDist, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onSixthSenceActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onStunInfoUpdated

- Kind: method
- Signature: (self, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onTriggerActivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.onTriggerDeactivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TriggerListener.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

### visual_script_client.vehicle_common.TunableEventBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_isReady", 
    "_push", 
    "eventProcessor", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

### visual_script_client.vehicle_common.TunableEventBlock._isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TunableEventBlock"
}

### visual_script_client.vehicle_common.TunableEventBlock._push

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TunableEventBlock"
}

### visual_script_client.vehicle_common.TunableEventBlock.eventProcessor

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TunableEventBlock"
}

### visual_script_client.vehicle_common.TunableEventBlock.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TunableEventBlock"
}

### visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "blockAspects", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

### visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock"
}

### visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock"
}

### visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock"
}

### visual_script_client.vehicle_common.dependencyImporter

- Kind: function
- Signature: (*modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.vehicle_common.getPartName

- Kind: function
- Signature: (originalPartName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.vehicle_common.getPartNames

- Kind: function
- Signature: (originalPartName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.vehicle_common.getPartState

- Kind: function
- Signature: (originalPartName)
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

- visual_script_client.vehicle_common.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.destroy (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onAutoAim (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onPlayerContinuousBurstStart (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onPlayerContinuousBurstStop (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onPlayerDetectEnemy (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onPlayerDetected (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onPlayerDiscreteShoot (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onPlayerEnterTrigger (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onPlayerMove (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onPlayerShotHit (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onPlayerShotMissed (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onPlayerUsedAoEEquipment (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onPlayerVehicleDeviceEvent (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onPlayerVehicleFireEvent (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onPlayerVehicleTankmanEvent (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onShowTracer (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onSixthSenceActivated (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onStunInfoUpdated (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onTriggerActivated (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.onTriggerDeactivated (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.subscribe (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — DECLARES_METHOD → visual_script_client.vehicle_common.TriggerListener.unsubscribe (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener — INHERITS → TriggersManager.ITriggerListener (Runtime class __bases__)
- visual_script_client.vehicle_common.TunableEventBlock — DECLARES_METHOD → visual_script_client.vehicle_common.TunableEventBlock._isReady (Runtime class dictionary)
- visual_script_client.vehicle_common.TunableEventBlock — DECLARES_METHOD → visual_script_client.vehicle_common.TunableEventBlock._push (Runtime class dictionary)
- visual_script_client.vehicle_common.TunableEventBlock — DECLARES_METHOD → visual_script_client.vehicle_common.TunableEventBlock.eventProcessor (Runtime class dictionary)
- visual_script_client.vehicle_common.TunableEventBlock — DECLARES_METHOD → visual_script_client.vehicle_common.TunableEventBlock.validate (Runtime class dictionary)
- visual_script_client.vehicle_common.TunableEventBlock — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock — DECLARES_METHOD → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock — DECLARES_METHOD → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock — DECLARES_METHOD → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock — INHERITS → visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.vehicle_common — IMPORTS → BigWorld (Runtime module namespace reference)
- visual_script_client.vehicle_common — IMPORTS → TriggersManager (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:03Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 36 relationships.
