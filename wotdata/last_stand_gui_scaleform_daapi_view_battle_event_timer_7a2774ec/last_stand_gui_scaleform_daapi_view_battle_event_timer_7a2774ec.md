# last_stand.gui.scaleform.daapi.view.battle.event_timer runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.event_timer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:26Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.event_timer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "EventTimer", 
    "EventTimerMeta", 
    "IBattleSessionProvider", 
    "IntEnum", 
    "_AlarmTime", 
    "_AlertState", 
    "absolute_import", 
    "dependency"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ALERT_STATE_DISABLED", 
    "_ALERT_STATE_ENABLED", 
    "_COLOR", 
    "_HTML_TEMPLATE_PATH", 
    "_ONE_MINUTE_SECONDS", 
    "_dispose", 
    "_hideTimer", 
    "_onTimerUpdated", 
    "_populate", 
    "lsBattleGuiCtrl", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.EventTimerMeta.EventTimerMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._hideTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._onTimerUpdated

- Kind: method
- Signature: (self, seconds, prev, lastPhase, isTimerAlarmEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_playFxS", 
    "as_setTimerStateS", 
    "as_updateProgressBarS", 
    "as_updateTimeS", 
    "as_updateTitleS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_playFxS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_setTimerStateS

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_updateProgressBarS

- Kind: method
- Signature: (self, value, vis)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_updateTimeS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_updateTitleS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider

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

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer._AlarmTime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "FIRST", 
    "LAST", 
    "SECOND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer._AlertState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.event_timer.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_playFxS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_setTimerStateS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_updateProgressBarS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_updateTimeS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_updateTitleS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._hideTimer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._onTimerUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer — INHERITS → gui.Scaleform.daapi.view.meta.EventTimerMeta.EventTimerMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer._AlarmTime — INHERITS → enum.IntEnum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer._AlertState — INHERITS → enum.IntEnum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:26Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 55 relationships.
