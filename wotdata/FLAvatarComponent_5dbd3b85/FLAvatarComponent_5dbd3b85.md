# FLAvatarComponent runtime API

- Module: FLAvatarComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:29Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### FLAvatarComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleReplay", 
    "CallbackDataNames", 
    "DynamicScriptComponent", 
    "FLAvatarComponent", 
    "FLReplayController", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "dependency", 
    "randomReservesEvents"
  ]
}

### FLAvatarComponent.CallbackDataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FL_MODIFIER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### FLAvatarComponent.DynamicScriptComponent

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

### FLAvatarComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

### FLAvatarComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

### FLAvatarComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

### FLAvatarComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

### FLAvatarComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

### FLAvatarComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

### FLAvatarComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

### FLAvatarComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

### FLAvatarComponent.FLAvatarComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_FLAvatarComponent__guiSessionProvider", 
    "_onAvatarReady", 
    "callCtrl", 
    "onDestroy", 
    "onTeamLivesRestored", 
    "updatePlayerLives", 
    "updateRespawnCooldowns", 
    "updateRespawnInfo", 
    "updateRespawnVehicles", 
    "updateVehicleLimits"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### FLAvatarComponent.FLAvatarComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

### FLAvatarComponent.FLAvatarComponent.callCtrl

- Kind: method
- Signature: (self, func, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

### FLAvatarComponent.FLAvatarComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

### FLAvatarComponent.FLAvatarComponent.onTeamLivesRestored

- Kind: method
- Signature: (self, teams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

### FLAvatarComponent.FLAvatarComponent.updatePlayerLives

- Kind: method
- Signature: (self, lives)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

### FLAvatarComponent.FLAvatarComponent.updateRespawnCooldowns

- Kind: method
- Signature: (self, cooldowns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

### FLAvatarComponent.FLAvatarComponent.updateRespawnInfo

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

### FLAvatarComponent.FLAvatarComponent.updateRespawnVehicles

- Kind: method
- Signature: (self, vehsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

### FLAvatarComponent.FLAvatarComponent.updateVehicleLimits

- Kind: method
- Signature: (self, respawnLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

### FLAvatarComponent.FLReplayController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "delDataCallback", 
    "serializeCallbackData", 
    "setDataCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### FLAvatarComponent.FLReplayController.delDataCallback

- Kind: method
- Signature: (eventName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLReplayController"
}

### FLAvatarComponent.FLReplayController.serializeCallbackData

- Kind: method
- Signature: (eventName, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLReplayController"
}

### FLAvatarComponent.FLReplayController.setDataCallback

- Kind: method
- Signature: (eventName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLReplayController"
}

### FLAvatarComponent.IBattleSessionProvider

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

### FLAvatarComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.randomReservesEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onUpdate", 
      "type": "Event.Event"
    }, 
    {
      "name": "onSelectedReserve", 
      "type": "Event.Event"
    }, 
    {
      "name": "onChangedReservesModifier", 
      "type": "Event.Event"
    }, 
    {
      "name": "hidePanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShownPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShowPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "showPanel", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReservesEvents.ReservesEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- FLAvatarComponent.CallbackDataNames — INHERITS → __builtin__.object (Runtime class __bases__)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_METHOD → FLAvatarComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_METHOD → FLAvatarComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_METHOD → FLAvatarComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_METHOD → FLAvatarComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_PROPERTY → FLAvatarComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_PROPERTY → FLAvatarComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_PROPERTY → FLAvatarComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_PROPERTY → FLAvatarComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- FLAvatarComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent._onAvatarReady (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.callCtrl (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.onDestroy (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.onTeamLivesRestored (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.updatePlayerLives (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.updateRespawnCooldowns (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.updateRespawnInfo (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.updateRespawnVehicles (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.updateVehicleLimits (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- FLAvatarComponent.FLReplayController — DECLARES_METHOD → FLAvatarComponent.FLReplayController.delDataCallback (Runtime class dictionary)
- FLAvatarComponent.FLReplayController — DECLARES_METHOD → FLAvatarComponent.FLReplayController.serializeCallbackData (Runtime class dictionary)
- FLAvatarComponent.FLReplayController — DECLARES_METHOD → FLAvatarComponent.FLReplayController.setDataCallback (Runtime class dictionary)
- FLAvatarComponent.FLReplayController — INHERITS → __builtin__.object (Runtime class __bases__)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.start (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_PROPERTY → FLAvatarComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_PROPERTY → FLAvatarComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_PROPERTY → FLAvatarComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_PROPERTY → FLAvatarComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_PROPERTY → FLAvatarComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_PROPERTY → FLAvatarComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- FLAvatarComponent — EXPOSES_RUNTIME_INSTANCE → ReservesEvents.ReservesEvents (Instance found in module global namespace)
- FLAvatarComponent — IMPORTS → BattleReplay (Runtime module namespace reference)
- FLAvatarComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:29Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 63 relationships.
