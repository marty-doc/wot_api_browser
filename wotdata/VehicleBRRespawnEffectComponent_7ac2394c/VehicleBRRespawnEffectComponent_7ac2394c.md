# VehicleBRRespawnEffectComponent runtime API

- Module: VehicleBRRespawnEffectComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:31Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### VehicleBRRespawnEffectComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CGF", 
    "DynamicScriptComponent", 
    "Event", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "VehicleBRRespawnEffectComponent", 
    "absolute_import", 
    "dependency"
  ]
}

### VehicleBRRespawnEffectComponent.DynamicScriptComponent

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

### VehicleBRRespawnEffectComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.DynamicScriptComponent"
}

### VehicleBRRespawnEffectComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnEffectComponent.DynamicScriptComponent"
}

### VehicleBRRespawnEffectComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnEffectComponent.DynamicScriptComponent"
}

### VehicleBRRespawnEffectComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.DynamicScriptComponent"
}

### VehicleBRRespawnEffectComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnEffectComponent.DynamicScriptComponent"
}

### VehicleBRRespawnEffectComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.DynamicScriptComponent"
}

### VehicleBRRespawnEffectComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.DynamicScriptComponent"
}

### VehicleBRRespawnEffectComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnEffectComponent.DynamicScriptComponent"
}

### VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache"
}

### VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache"
}

### VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache"
}

### VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.IBattleSessionProvider"
}

### VehicleBRRespawnEffectComponent.VehicleBRRespawnEffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleBRRespawnEffectComponent__dynObjectsCache", 
    "_VehicleBRRespawnEffectComponent__playEffect", 
    "_VehicleBRRespawnEffectComponent__sessionProvider", 
    "_onAvatarReady", 
    "onRespawned"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### VehicleBRRespawnEffectComponent.VehicleBRRespawnEffectComponent._VehicleBRRespawnEffectComponent__playEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.VehicleBRRespawnEffectComponent"
}

### VehicleBRRespawnEffectComponent.VehicleBRRespawnEffectComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnEffectComponent.VehicleBRRespawnEffectComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleBRRespawnEffectComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleBRRespawnEffectComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleBRRespawnEffectComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleBRRespawnEffectComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleBRRespawnEffectComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleBRRespawnEffectComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleBRRespawnEffectComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleBRRespawnEffectComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleBRRespawnEffectComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleBRRespawnEffectComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleBRRespawnEffectComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleBRRespawnEffectComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleBRRespawnEffectComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.start (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnEffectComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleBRRespawnEffectComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleBRRespawnEffectComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleBRRespawnEffectComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleBRRespawnEffectComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleBRRespawnEffectComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleBRRespawnEffectComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- VehicleBRRespawnEffectComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleBRRespawnEffectComponent.VehicleBRRespawnEffectComponent — DECLARES_METHOD → VehicleBRRespawnEffectComponent.VehicleBRRespawnEffectComponent._VehicleBRRespawnEffectComponent__playEffect (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.VehicleBRRespawnEffectComponent — DECLARES_METHOD → VehicleBRRespawnEffectComponent.VehicleBRRespawnEffectComponent._onAvatarReady (Runtime class dictionary)
- VehicleBRRespawnEffectComponent.VehicleBRRespawnEffectComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleBRRespawnEffectComponent — IMPORTS → CGF (Runtime module namespace reference)
- VehicleBRRespawnEffectComponent — IMPORTS → Event (Runtime module namespace reference)
- VehicleBRRespawnEffectComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:31Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 56 relationships.
