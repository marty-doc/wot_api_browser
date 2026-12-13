# grinch.gui.Scaleform.daapi.view.battle.ingame_menu runtime API

- Module: grinch.gui.Scaleform.daapi.view.battle.ingame_menu
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:11Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "AsyncReturn", 
    "BattleExitResult", 
    "DialogButtons", 
    "EVENT_BUS_SCOPE", 
    "GrinchIngameMenu", 
    "IBattleSessionProvider", 
    "IngameMenu", 
    "LoadViewEvent", 
    "R", 
    "SFViewLoadParams", 
    "VIEW_ALIAS", 
    "_DIMMER_ALPHA", 
    "_PREMATURE_LEAVE_DIALOG_ID", 
    "_showLeaverAliveWindow", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "wg_async", 
    "wg_await"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleExitResult(isDeserter, playerInfo)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isDeserter", 
    "playerInfo"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleExitResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleExitResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult.isDeserter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult.playerInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getExitResult", 
    "_showLeaverAliveWindow", 
    "sessionProvider", 
    "settingsClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu._getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu._showLeaverAliveWindow

- Kind: method
- Signature: (self, isPlayerIGR)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu.settingsClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider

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

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_IngameMenu__doLeaveTutorial", 
    "_IngameMenu__isPlayerIGR", 
    "_IngameMenu__onViewLoaded", 
    "_IngameMenu__updateNewSettingsCount", 
    "_dispose", 
    "_doExit", 
    "_doLeaveArena", 
    "_getExitResult", 
    "_populate", 
    "_setMenuButtons", 
    "_setMenuButtonsLabels", 
    "_setServerSettings", 
    "_setServerStats", 
    "_showLeaverAliveWindow", 
    "cancelClick", 
    "connectionMgr", 
    "handleEscKey", 
    "helpClick", 
    "onCounterNeedUpdate", 
    "onWindowClose", 
    "quitBattleClick", 
    "serverStats", 
    "sessionProvider", 
    "settingsClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta", 
    "gui.Scaleform.managers.battle_input.BattleGUIKeyHandler"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__doLeaveTutorial

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__isPlayerIGR

- Kind: method
- Signature: (playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__onViewLoaded

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__updateNewSettingsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._doExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._doLeaveArena

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setMenuButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setMenuButtonsLabels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setServerStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._showLeaverAliveWindow

- Kind: method
- Signature: (isPlayerIGR)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.cancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.handleEscKey

- Kind: method
- Signature: (self, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.helpClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.onCounterNeedUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.quitBattleClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.settingsClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.LoadViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.SFViewLoadParams"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu._DIMMER_ALPHA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu._PREMATURE_LEAVE_DIALOG_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu._showLeaverAliveWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.wg_await

- Kind: function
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

- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult._asdict (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult._make (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult._replace (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult.isDeserter (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult.playerInfo (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu._getExitResult (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu._showLeaverAliveWindow (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu.settingsClick (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu — INHERITS → gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__doLeaveTutorial (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__isPlayerIGR (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__onViewLoaded (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__updateNewSettingsCount (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._doExit (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._doLeaveArena (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._getExitResult (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setMenuButtons (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setMenuButtonsLabels (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setServerSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setServerStats (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._showLeaverAliveWindow (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.cancelClick (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.handleEscKey (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.helpClick (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.onCounterNeedUpdate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.onWindowClose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.quitBattleClick (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.settingsClick (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — INHERITS → gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu — INHERITS → gui.Scaleform.managers.battle_input.BattleGUIKeyHandler (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.LoadViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.SFViewLoadParams — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.ingame_menu.SFViewLoadParams.uiImpl (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:11Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 78 relationships.
