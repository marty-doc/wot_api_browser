# gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel runtime API

- Module: gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:12Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BattleEndWarningPanel", 
    "BattleEndWarningPanelMeta", 
    "IAbstractPeriodView", 
    "IBattleSessionProvider", 
    "ONE_MINUTE", 
    "WWISE", 
    "_CALLBACK_NAME", 
    "_SWF_FILE_NAME", 
    "_WARNING_TEXT_KEY", 
    "_WWISE_EVENTS", 
    "_ms", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattleEndWarningPanel__isAlertTimerInterval", 
    "_BattleEndWarningPanel__validateWarningTime", 
    "_callWWISE", 
    "_dispose", 
    "isLoaded", 
    "sessionProvider", 
    "setPeriod", 
    "setTotalTime"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleEndWarningPanelMeta.BattleEndWarningPanelMeta", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._BattleEndWarningPanel__isAlertTimerInterval

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._BattleEndWarningPanel__validateWarningTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._callWWISE

- Kind: method
- Signature: (self, wwiseEventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setStateS", 
    "as_setTextInfoS", 
    "as_setTotalTimeS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta.as_setStateS

- Kind: method
- Signature: (self, isShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta.as_setTextInfoS

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta.as_setTotalTimeS

- Kind: method
- Signature: (self, minutes, seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "hideCountdown", 
    "hideTotalTime", 
    "setAdditionalInfo", 
    "setCountdown", 
    "setPeriod", 
    "setState", 
    "setTotalTime", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setAdditionalInfo

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel._CALLBACK_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel._SWF_FILE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel._WARNING_TEXT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel._WWISE_EVENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "APPEAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel._ms

- Kind: function
- Signature: (key, *args, **kwargs)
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

- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta.as_setStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta.as_setTextInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta.as_setTotalTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._BattleEndWarningPanel__isAlertTimerInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._BattleEndWarningPanel__validateWarningTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._callWWISE (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel.isLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel — INHERITS → gui.Scaleform.daapi.view.meta.BattleEndWarningPanelMeta.BattleEndWarningPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView — INHERITS → gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel._WWISE_EVENTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel — IMPORTS → WWISE (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:12Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 61 relationships.
