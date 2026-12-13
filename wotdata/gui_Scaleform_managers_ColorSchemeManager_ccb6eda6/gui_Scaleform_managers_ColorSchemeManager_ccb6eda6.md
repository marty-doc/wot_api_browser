# gui.Scaleform.managers.ColorSchemeManager runtime API

- Module: gui.Scaleform.managers.ColorSchemeManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:41Z
- Symbols: 97
- Resources: 0

## Runtime symbols

### gui.Scaleform.managers.ColorSchemeManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BattleColorSchemeManager", 
    "BigWorld", 
    "ColorSchemeManager", 
    "ColorSchemeManagerMeta", 
    "GuiColorsLoader", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "absolute_import", 
    "dependency", 
    "division"
  ]
}

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleColorSchemeManager__onTeamChanged", 
    "_BattleColorSchemeManager__set3DFlagsColors", 
    "_BattleColorSchemeManager__set3DFlagsEmblem", 
    "_dispose", 
    "_populate", 
    "invalidateArenaInfo", 
    "sessionProvider", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._BattleColorSchemeManager__onTeamChanged

- Kind: method
- Signature: (self, teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsColors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsEmblem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ColorSchemeManager__onAccountSettingsChange", 
    "_dispose", 
    "_makeAdjustTuple", 
    "_makeRGB", 
    "_packRGB", 
    "_populate", 
    "getColorGroup", 
    "getColorScheme", 
    "getIsColorBlind", 
    "getRGBA", 
    "settingsCore", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ColorSchemeManagerMeta.ColorSchemeManagerMeta"
  ]
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._ColorSchemeManager__onAccountSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._makeAdjustTuple

- Kind: method
- Signature: (cls, subScheme)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._makeRGB

- Kind: method
- Signature: (cls, subScheme)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._packRGB

- Kind: method
- Signature: (cls, rgba)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getColorGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getColorScheme

- Kind: method
- Signature: (self, schemeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getIsColorBlind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getRGBA

- Kind: method
- Signature: (self, schemeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager"
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_updateS", 
    "getColorScheme", 
    "getIsColorBlind"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta.as_updateS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta"
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta.getColorScheme

- Kind: method
- Signature: (self, schemeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta"
}

### gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta.getIsColorBlind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta"
}

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController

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

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

### gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider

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

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

### gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.ColorSchemeManager.ISettingsCore"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._BattleColorSchemeManager__onTeamChanged (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsColors (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsEmblem (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._dispose (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager._populate (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager.update (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager — INHERITS → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager.BattleColorSchemeManager — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta.as_updateS (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta.getColorScheme (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta.getIsColorBlind (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._ColorSchemeManager__onAccountSettingsChange (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._dispose (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._makeAdjustTuple (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._makeRGB (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._packRGB (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager._populate (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getColorGroup (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getColorScheme (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getIsColorBlind (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.getRGBA (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager.update (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager — INHERITS → gui.Scaleform.framework.entities.abstract.ColorSchemeManagerMeta.ColorSchemeManagerMeta (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_METHOD → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.managers.ColorSchemeManager.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.managers.ColorSchemeManager.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.ColorSchemeManager — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.managers.ColorSchemeManager — IMPORTS → gui.doc_loaders.GuiColorsLoader (Runtime module namespace reference)
- gui.Scaleform.managers.ColorSchemeManager — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:41Z | runtime_introspection | Read-only REPL inventory: 97 symbols and 101 relationships.
