# gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:29Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BattleReplay", 
    "COUNTDOWN_STATE", 
    "IAbstractPeriodView", 
    "IBattleSessionProvider", 
    "IViewComponentsCtrlListener", 
    "StartCountdownSoundPlayer", 
    "WWISE", 
    "_RTPC", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.COUNTDOWN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "START", 
    "STOP", 
    "UNDEFINED", 
    "VISIBLE", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView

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

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.setAdditionalInfo

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IViewComponentsCtrlListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "detachedFromCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IViewComponentsCtrlListener.detachedFromCtrl

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IViewComponentsCtrlListener"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_StartCountdownSoundPlayer__checkNotReplay", 
    "_StartCountdownSoundPlayer__playSound", 
    "_StartCountdownSoundPlayer__updateSound", 
    "setCountdown"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__checkNotReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__playSound

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__updateSound

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player._RTPC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.COUNTDOWN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IAbstractPeriodView — INHERITS → gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IViewComponentsCtrlListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IViewComponentsCtrlListener.detachedFromCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.IViewComponentsCtrlListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__checkNotReplay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__updateSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer — INHERITS → gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player — IMPORTS → WWISE (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:29Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 59 relationships.
