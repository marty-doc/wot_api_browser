# grinch.gui.Scaleform.daapi.view.battle.settings_window runtime API

- Module: grinch.gui.Scaleform.daapi.view.battle.settings_window
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:12Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.battle.settings_window

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "GrinchSettingsWindow", 
    "IBattleSessionProvider", 
    "R", 
    "SETTINGS_GROUP", 
    "SettingsTabIndex", 
    "SettingsWindow", 
    "absolute_import", 
    "backport", 
    "dependency"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_GrinchSettingsWindow__sessionProvider", 
    "_TAB_NAME_TO_INDEX", 
    "_populate", 
    "as_setCountersDataS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow.as_setCountersDataS

- Kind: method
- Signature: (self, countersData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider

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

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SETTINGS_GROUP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AIM_SETTINGS", 
    "CONTROLS_SETTINGS", 
    "FEEDBACK_SETTINGS", 
    "GAME_SETTINGS", 
    "GRAPHICS_SETTINGS", 
    "MARKERS_SETTINGS", 
    "SOUND_SETTINGS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsTabIndex

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AIM", 
    "CONTROL", 
    "FEEDBACK", 
    "GAME", 
    "GRAPHICS", 
    "MARKERS", 
    "SOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "_SettingsWindow__apply", 
    "_SettingsWindow__applyLimitedUISetting", 
    "_SettingsWindow__commitSettings", 
    "_SettingsWindow__getSettings", 
    "_SettingsWindow__getSettingsParam", 
    "_SettingsWindow__isGraphicsPresetApplied", 
    "_SettingsWindow__onServerSettingChanged", 
    "_SettingsWindow__onSettingsChanged", 
    "_SettingsWindow__refreshSettings", 
    "_SettingsWindow__restartGame", 
    "_SettingsWindow__setColorGradingTechnique", 
    "_SettingsWindow__setLimitedUISettingVisibility", 
    "_SettingsWindow__setPhysicsSoundVisibility", 
    "_SettingsWindow__updateInterfaceScale", 
    "_SettingsWindow__updateNewSettingsCounters", 
    "_applySettings", 
    "_dispose", 
    "_populate", 
    "_update", 
    "altBulbPreview", 
    "altVoicesPreview", 
    "anonymizerController", 
    "applySettings", 
    "artyBulbPreview", 
    "autodetectAcousticType", 
    "autodetectPhysicsSoundQuality", 
    "autodetectQuality", 
    "bwProto", 
    "canSelectAcousticType", 
    "canSelectPhysicsSoundQuality", 
    "isSoundModeValid", 
    "limitedUIController", 
    "lobbyContext", 
    "onCounterTargetVisited", 
    "onRecreateDevice", 
    "onSettingsChange", 
    "onTabSelected", 
    "onWindowClose", 
    "openColorSettings", 
    "openGammaWizard", 
    "restartNewbieBattleHints", 
    "settingsCore", 
    "showWarningDialog", 
    "startVOIPTest", 
    "stopAltBulbPreview", 
    "stopArtyBulbPreview", 
    "stopVoicesPreview", 
    "updateCaptureDevices"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SettingsWindowMeta.SettingsWindowMeta"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__apply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__applyLimitedUISetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__commitSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__getSettingsParam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__isGraphicsPresetApplied

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__refreshSettings

- Kind: method
- Signature: (self, **_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__restartGame

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__setColorGradingTechnique

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__setLimitedUISettingVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__setPhysicsSoundVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__updateInterfaceScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__updateNewSettingsCounters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._applySettings

- Kind: method
- Signature: (self, settings, isCloseWnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.altBulbPreview

- Kind: method
- Signature: (self, sampleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.altVoicesPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.applySettings

- Kind: method
- Signature: (self, settings, isCloseWnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.artyBulbPreview

- Kind: method
- Signature: (self, sampleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.autodetectAcousticType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.autodetectPhysicsSoundQuality

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.autodetectQuality

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.canSelectAcousticType

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.canSelectPhysicsSoundQuality

- Kind: method
- Signature: (self, optionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.isSoundModeValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onCounterTargetVisited

- Kind: method
- Signature: (self, tabName, subTabName, controlsIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onSettingsChange

- Kind: method
- Signature: (self, settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onTabSelected

- Kind: method
- Signature: (self, tabId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.openColorSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.openGammaWizard

- Kind: method
- Signature: (self, x, y, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.restartNewbieBattleHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.showWarningDialog

- Kind: method
- Signature: (self, dialogID, settings, isCloseWnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.startVOIPTest

- Kind: method
- Signature: (self, isVoiceTestStarted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.stopAltBulbPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.stopArtyBulbPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.stopVoicesPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.updateCaptureDevices

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow.as_setCountersDataS (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow — INHERITS → gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SETTINGS_GROUP — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsTabIndex — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__apply (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__applyLimitedUISetting (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__commitSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__getSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__getSettingsParam (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__isGraphicsPresetApplied (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__onServerSettingChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__onSettingsChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__refreshSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__restartGame (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__setColorGradingTechnique (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__setLimitedUISettingVisibility (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__setPhysicsSoundVisibility (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__updateInterfaceScale (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__updateNewSettingsCounters (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._applySettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._update (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.altBulbPreview (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.altVoicesPreview (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.applySettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.artyBulbPreview (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.autodetectAcousticType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.autodetectPhysicsSoundQuality (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.autodetectQuality (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.canSelectAcousticType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.canSelectPhysicsSoundQuality (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.isSoundModeValid (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onCounterTargetVisited (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onRecreateDevice (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onSettingsChange (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onTabSelected (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onWindowClose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.openColorSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.openGammaWizard (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.restartNewbieBattleHints (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.showWarningDialog (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.startVOIPTest (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.stopAltBulbPreview (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.stopArtyBulbPreview (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.stopVoicesPreview (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.updateCaptureDevices (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow — INHERITS → gui.Scaleform.daapi.view.meta.SettingsWindowMeta.SettingsWindowMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.settings_window — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.settings_window — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:12Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 87 relationships.
