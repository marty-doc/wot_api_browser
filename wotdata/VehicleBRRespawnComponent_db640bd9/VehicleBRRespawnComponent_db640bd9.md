# VehicleBRRespawnComponent runtime API

- Module: VehicleBRRespawnComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:29Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### VehicleBRRespawnComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "VehicleBRRespawnComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

### VehicleBRRespawnComponent.DynamicScriptComponent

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

### VehicleBRRespawnComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

### VehicleBRRespawnComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

### VehicleBRRespawnComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

### VehicleBRRespawnComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

### VehicleBRRespawnComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

### VehicleBRRespawnComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

### VehicleBRRespawnComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

### VehicleBRRespawnComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

### VehicleBRRespawnComponent.IBattleSessionProvider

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

### VehicleBRRespawnComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

### VehicleBRRespawnComponent.VehicleBRRespawnComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehicleBRRespawnComponent__updateLives", 
    "_VehicleBRRespawnComponent__updateResurrectTime", 
    "_VehicleBRRespawnComponent__updateTeammateResurrectTime", 
    "_VehicleBRRespawnComponent__updateTimeBlockToResurrect", 
    "_onAvatarReady", 
    "checkCurrentVehicle", 
    "componentChanged", 
    "sessionProvider", 
    "set_lives", 
    "set_resurrectTime", 
    "set_teammateResurrectTime", 
    "set_timeBlockToResurrect"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateLives

- Kind: method
- Signature: (self, lives, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

### VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateResurrectTime

- Kind: method
- Signature: (self, resurrectTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

### VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateTeammateResurrectTime

- Kind: method
- Signature: (self, teammateResurrectTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

### VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateTimeBlockToResurrect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

### VehicleBRRespawnComponent.VehicleBRRespawnComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

### VehicleBRRespawnComponent.VehicleBRRespawnComponent.checkCurrentVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

### VehicleBRRespawnComponent.VehicleBRRespawnComponent.componentChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

### VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_lives

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

### VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_resurrectTime

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

### VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_teammateResurrectTime

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

### VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_timeBlockToResurrect

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

### VehicleBRRespawnComponent._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleBRRespawnComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleBRRespawnComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleBRRespawnComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleBRRespawnComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleBRRespawnComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleBRRespawnComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleBRRespawnComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleBRRespawnComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleBRRespawnComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleBRRespawnComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleBRRespawnComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleBRRespawnComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleBRRespawnComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleBRRespawnComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleBRRespawnComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleBRRespawnComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleBRRespawnComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.start (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleBRRespawnComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleBRRespawnComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleBRRespawnComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleBRRespawnComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleBRRespawnComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleBRRespawnComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- VehicleBRRespawnComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleBRRespawnComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- VehicleBRRespawnComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent — DECLARES_METHOD → VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateLives (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent — DECLARES_METHOD → VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateResurrectTime (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent — DECLARES_METHOD → VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateTeammateResurrectTime (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent — DECLARES_METHOD → VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateTimeBlockToResurrect (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent — DECLARES_METHOD → VehicleBRRespawnComponent.VehicleBRRespawnComponent._onAvatarReady (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent — DECLARES_METHOD → VehicleBRRespawnComponent.VehicleBRRespawnComponent.checkCurrentVehicle (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent — DECLARES_METHOD → VehicleBRRespawnComponent.VehicleBRRespawnComponent.componentChanged (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent — DECLARES_METHOD → VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_lives (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent — DECLARES_METHOD → VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_resurrectTime (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent — DECLARES_METHOD → VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_teammateResurrectTime (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent — DECLARES_METHOD → VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_timeBlockToResurrect (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleBRRespawnComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- VehicleBRRespawnComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- VehicleBRRespawnComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- VehicleBRRespawnComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:29Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 61 relationships.
