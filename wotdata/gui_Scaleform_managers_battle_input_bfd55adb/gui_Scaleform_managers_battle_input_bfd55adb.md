# gui.Scaleform.managers.battle_input runtime API

- Module: gui.Scaleform.managers.battle_input
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:41Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.Scaleform.managers.battle_input

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleGUIKeyHandler", 
    "BattleGameInputMgr", 
    "CTRL_MODE_NAME", 
    "CommandMapping", 
    "IBattleSessionProvider", 
    "ICommendationsController", 
    "Keys", 
    "SoftException", 
    "absolute_import", 
    "aih_global_binding", 
    "avatar_getter", 
    "dependency", 
    "event_dispatcher", 
    "isPlayerAvatar"
  ]
}

### gui.Scaleform.managers.battle_input.BattleGUIKeyHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "handleEscKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.battle_input.BattleGUIKeyHandler.handleEscKey

- Kind: method
- Signature: (self, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGUIKeyHandler"
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleGameInputMgr__consumers", 
    "_BattleGameInputMgr__ctrlModeName", 
    "_BattleGameInputMgr__keyHandlers", 
    "commendationsCtrl", 
    "enterGuiControlMode", 
    "guiSessionProvider", 
    "handleKey", 
    "hasGuiControlModeConsumers", 
    "leaveGuiControlMode", 
    "registerGuiKeyHandler", 
    "start", 
    "stop", 
    "unregisterGuiKeyHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.enterGuiControlMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.hasGuiControlModeConsumers

- Kind: method
- Signature: (self, *consumersIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.leaveGuiControlMode

- Kind: method
- Signature: (self, consumerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.registerGuiKeyHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.unregisterGuiKeyHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr"
}

### gui.Scaleform.managers.battle_input.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider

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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.ICommendationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isCommendationsEnabled", 
    "isLiveTagsEnabled", 
    "onSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.managers.battle_input.ICommendationsController.isCommendationsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.ICommendationsController"
}

### gui.Scaleform.managers.battle_input.ICommendationsController.isLiveTagsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.ICommendationsController"
}

### gui.Scaleform.managers.battle_input.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.managers.battle_input.isPlayerAvatar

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

- gui.Scaleform.managers.battle_input.BattleGUIKeyHandler — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGUIKeyHandler.handleEscKey (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGUIKeyHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.enterGuiControlMode (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.handleKey (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.hasGuiControlModeConsumers (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.leaveGuiControlMode (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.registerGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.start (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.stop (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.unregisterGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.battle_input.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.battle_input.ICommendationsController — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.ICommendationsController.isCommendationsEnabled (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.ICommendationsController — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.ICommendationsController.isLiveTagsEnabled (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.ICommendationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.managers.battle_input.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.managers.battle_input — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- gui.Scaleform.managers.battle_input — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.Scaleform.managers.battle_input — IMPORTS → Keys (Runtime module namespace reference)
- gui.Scaleform.managers.battle_input — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.managers.battle_input — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.managers.battle_input — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:41Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 58 relationships.
