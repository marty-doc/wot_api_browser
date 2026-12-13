# TeamInfoPBHComponent runtime API

- Module: TeamInfoPBHComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:53Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### TeamInfoPBHComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "TeamInfoPBHComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "isPlayerAvatar", 
    "logging"
  ]
}

### TeamInfoPBHComponent.DynamicScriptComponent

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

### TeamInfoPBHComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

### TeamInfoPBHComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

### TeamInfoPBHComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

### TeamInfoPBHComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

### TeamInfoPBHComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

### TeamInfoPBHComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

### TeamInfoPBHComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

### TeamInfoPBHComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

### TeamInfoPBHComponent.IBattleSessionProvider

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

### TeamInfoPBHComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.TeamInfoPBHComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_TeamInfoPBHComponent__convertWinnerToDict", 
    "_TeamInfoPBHComponent__sessionProvider", 
    "_TeamInfoPBHComponent__updateWinnersInfo", 
    "_onAvatarReady", 
    "getInstance", 
    "set_winners"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### TeamInfoPBHComponent.TeamInfoPBHComponent._TeamInfoPBHComponent__convertWinnerToDict

- Kind: method
- Signature: (self, winner)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.TeamInfoPBHComponent"
}

### TeamInfoPBHComponent.TeamInfoPBHComponent._TeamInfoPBHComponent__updateWinnersInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.TeamInfoPBHComponent"
}

### TeamInfoPBHComponent.TeamInfoPBHComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.TeamInfoPBHComponent"
}

### TeamInfoPBHComponent.TeamInfoPBHComponent.getInstance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.TeamInfoPBHComponent"
}

### TeamInfoPBHComponent.TeamInfoPBHComponent.set_winners

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.TeamInfoPBHComponent"
}

### TeamInfoPBHComponent._logger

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

### TeamInfoPBHComponent.isPlayerAvatar

- Kind: function
- Signature: ()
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

- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_METHOD → TeamInfoPBHComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_METHOD → TeamInfoPBHComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_METHOD → TeamInfoPBHComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_METHOD → TeamInfoPBHComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoPBHComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoPBHComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoPBHComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoPBHComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- TeamInfoPBHComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.start (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoPBHComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoPBHComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoPBHComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoPBHComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoPBHComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoPBHComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- TeamInfoPBHComponent.TeamInfoPBHComponent — DECLARES_METHOD → TeamInfoPBHComponent.TeamInfoPBHComponent._TeamInfoPBHComponent__convertWinnerToDict (Runtime class dictionary)
- TeamInfoPBHComponent.TeamInfoPBHComponent — DECLARES_METHOD → TeamInfoPBHComponent.TeamInfoPBHComponent._TeamInfoPBHComponent__updateWinnersInfo (Runtime class dictionary)
- TeamInfoPBHComponent.TeamInfoPBHComponent — DECLARES_METHOD → TeamInfoPBHComponent.TeamInfoPBHComponent._onAvatarReady (Runtime class dictionary)
- TeamInfoPBHComponent.TeamInfoPBHComponent — DECLARES_METHOD → TeamInfoPBHComponent.TeamInfoPBHComponent.getInstance (Runtime class dictionary)
- TeamInfoPBHComponent.TeamInfoPBHComponent — DECLARES_METHOD → TeamInfoPBHComponent.TeamInfoPBHComponent.set_winners (Runtime class dictionary)
- TeamInfoPBHComponent.TeamInfoPBHComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- TeamInfoPBHComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- TeamInfoPBHComponent — IMPORTS → BattleReplay (Runtime module namespace reference)
- TeamInfoPBHComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- TeamInfoPBHComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- TeamInfoPBHComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:53Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 56 relationships.
