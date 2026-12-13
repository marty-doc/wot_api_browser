# gui.game_control.screencast_controller runtime API

- Module: gui.game_control.screencast_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:09Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### gui.game_control.screencast_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "IScreenCastController", 
    "ScreenCastController", 
    "absolute_import", 
    "dependency", 
    "getPlayerDatabaseID"
  ]
}

### gui.game_control.screencast_controller.IArenaVehiclesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

### gui.game_control.screencast_controller.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

### gui.game_control.screencast_controller.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

### gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

### gui.game_control.screencast_controller.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

### gui.game_control.screencast_controller.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

### gui.game_control.screencast_controller.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

### gui.game_control.screencast_controller.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IArenaVehiclesController"
}

### gui.game_control.screencast_controller.IBattleSessionProvider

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

### gui.game_control.screencast_controller.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.IBattleSessionProvider"
}

### gui.game_control.screencast_controller.IScreenCastController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.screencast_controller.ScreenCastController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ScreenCastController__checkDbID", 
    "_ScreenCastController__update", 
    "_dbID", 
    "_isBattleCtrlInit", 
    "_isSet", 
    "fini", 
    "invalidateArenaInfo", 
    "invalidateVehiclesInfo", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "sessionProvider"
  ], 
  "bases": [
    "skeletons.gui.game_control.IScreenCastController", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.game_control.screencast_controller.ScreenCastController._ScreenCastController__checkDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

### gui.game_control.screencast_controller.ScreenCastController._ScreenCastController__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

### gui.game_control.screencast_controller.ScreenCastController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

### gui.game_control.screencast_controller.ScreenCastController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

### gui.game_control.screencast_controller.ScreenCastController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

### gui.game_control.screencast_controller.ScreenCastController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

### gui.game_control.screencast_controller.ScreenCastController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

### gui.game_control.screencast_controller.ScreenCastController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

### gui.game_control.screencast_controller.ScreenCastController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.screencast_controller.ScreenCastController"
}

### gui.game_control.screencast_controller.getPlayerDatabaseID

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

- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — DECLARES_METHOD → gui.game_control.screencast_controller.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.game_control.screencast_controller.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.game_control.screencast_controller.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.start (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.screencast_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.screencast_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.screencast_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.screencast_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.screencast_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.screencast_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.screencast_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.game_control.screencast_controller.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.screencast_controller.IScreenCastController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController._ScreenCastController__checkDbID (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController._ScreenCastController__update (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController.fini (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController.invalidateArenaInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController.onDisconnected (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — DECLARES_METHOD → gui.game_control.screencast_controller.ScreenCastController.onLobbyInited (Runtime class dictionary)
- gui.game_control.screencast_controller.ScreenCastController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.game_control.screencast_controller.ScreenCastController — INHERITS → skeletons.gui.game_control.IScreenCastController (Runtime class __bases__)
- gui.game_control.screencast_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.screencast_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:53Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 65 relationships.
