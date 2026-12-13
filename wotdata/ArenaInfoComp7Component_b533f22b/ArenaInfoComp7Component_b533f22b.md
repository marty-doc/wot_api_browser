# ArenaInfoComp7Component runtime API

- Module: ArenaInfoComp7Component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:11Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### ArenaInfoComp7Component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ArenaInfoComp7BaseComponent", 
    "ArenaInfoComp7Component", 
    "BATTLE_CTRL_ID", 
    "Comp7Keys", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "_SCOPE", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "viewitems"
  ]
}

### ArenaInfoComp7Component.ArenaInfoComp7BaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### ArenaInfoComp7Component.ArenaInfoComp7Component

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ArenaInfoComp7Component__invalidateRank", 
    "_ArenaInfoComp7Component__invalidateRanks", 
    "_ArenaInfoComp7Component__onNewVehicleListReceived", 
    "_ArenaInfoComp7Component__onVehicleAdded", 
    "_ArenaInfoComp7Component__sessionProvider", 
    "_ArenaInfoComp7Component__updateBannedVehicles", 
    "_ArenaInfoComp7Component__updateGameModeStats", 
    "_ArenaInfoComp7Component__updateVehicleBanList", 
    "_onAvatarReady", 
    "getCtrlScope", 
    "invalidateVehiclesInfo", 
    "onLeaveWorld", 
    "set_bannedVehicles", 
    "set_ranks", 
    "set_vehicleBanList"
  ], 
  "bases": [
    "ArenaInfoComp7BaseComponent.ArenaInfoComp7BaseComponent", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__invalidateRank

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__invalidateRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__onNewVehicleListReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__onVehicleAdded

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateBannedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateGameModeStats

- Kind: method
- Signature: (ranks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateVehicleBanList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

### ArenaInfoComp7Component.ArenaInfoComp7Component._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

### ArenaInfoComp7Component.ArenaInfoComp7Component.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

### ArenaInfoComp7Component.ArenaInfoComp7Component.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

### ArenaInfoComp7Component.ArenaInfoComp7Component.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

### ArenaInfoComp7Component.ArenaInfoComp7Component.set_bannedVehicles

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

### ArenaInfoComp7Component.ArenaInfoComp7Component.set_ranks

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

### ArenaInfoComp7Component.ArenaInfoComp7Component.set_vehicleBanList

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.ArenaInfoComp7Component"
}

### ArenaInfoComp7Component.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### ArenaInfoComp7Component.Comp7Keys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "IS_QUAL_ACTIVE", 
    "RANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### ArenaInfoComp7Component.Comp7Keys.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.Comp7Keys"
}

### ArenaInfoComp7Component.Comp7Keys.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.Comp7Keys"
}

### ArenaInfoComp7Component.IArenaVehiclesController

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

### ArenaInfoComp7Component.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

### ArenaInfoComp7Component.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

### ArenaInfoComp7Component.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

### ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

### ArenaInfoComp7Component.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

### ArenaInfoComp7Component.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

### ArenaInfoComp7Component.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

### ArenaInfoComp7Component.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IArenaVehiclesController"
}

### ArenaInfoComp7Component.IBattleSessionProvider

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

### ArenaInfoComp7Component.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoComp7Component.IBattleSessionProvider"
}

### ArenaInfoComp7Component._SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CONTACTS", 
    "INVITATIONS", 
    "LOAD", 
    "OVERRIDE_SETTINGS", 
    "PERIOD", 
    "POSITIONS", 
    "TEAMS_BASES", 
    "VEHICLES", 
    "VIEW_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaInfoComp7Component.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- ArenaInfoComp7Component.ArenaInfoComp7BaseComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__invalidateRank (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__invalidateRanks (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__onNewVehicleListReceived (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__onVehicleAdded (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateBannedVehicles (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateGameModeStats (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._ArenaInfoComp7Component__updateVehicleBanList (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component._onAvatarReady (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component.getCtrlScope (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component.invalidateVehiclesInfo (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component.onLeaveWorld (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component.set_bannedVehicles (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component.set_ranks (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — DECLARES_METHOD → ArenaInfoComp7Component.ArenaInfoComp7Component.set_vehicleBanList (Runtime class dictionary)
- ArenaInfoComp7Component.ArenaInfoComp7Component — INHERITS → ArenaInfoComp7BaseComponent.ArenaInfoComp7BaseComponent (Runtime class __bases__)
- ArenaInfoComp7Component.ArenaInfoComp7Component — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- ArenaInfoComp7Component.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- ArenaInfoComp7Component.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- ArenaInfoComp7Component.Comp7Keys — DECLARES_METHOD → ArenaInfoComp7Component.Comp7Keys.getKeys (Runtime class dictionary)
- ArenaInfoComp7Component.Comp7Keys — DECLARES_METHOD → ArenaInfoComp7Component.Comp7Keys.getSortingKeys (Runtime class dictionary)
- ArenaInfoComp7Component.Comp7Keys — INHERITS → enum.Enum (Runtime class __bases__)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — DECLARES_METHOD → ArenaInfoComp7Component.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- ArenaInfoComp7Component.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- ArenaInfoComp7Component.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.exit (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.start (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.stop (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoComp7Component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoComp7Component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoComp7Component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoComp7Component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoComp7Component.IBattleSessionProvider.invitations (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoComp7Component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoComp7Component.IBattleSessionProvider.shared (Runtime property descriptor)
- ArenaInfoComp7Component.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaInfoComp7Component._SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaInfoComp7Component — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- ArenaInfoComp7Component — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:30Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 76 relationships.
