# comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier runtime API

- Module: comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:21Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "IAbstractPeriodView", 
    "LobbyNotifier", 
    "_NOTIFICATION_TIME", 
    "absolute_import"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.ARENA_PERIOD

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

### comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView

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

### comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView"
}

### comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView"
}

### comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.setAdditionalInfo

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView"
}

### comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView"
}

### comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView"
}

### comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView"
}

### comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView"
}

### comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView"
}

### comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.LobbyNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LobbyNotifier__doNotify", 
    "setCountdown"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.LobbyNotifier._LobbyNotifier__doNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.LobbyNotifier"
}

### comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.LobbyNotifier.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.LobbyNotifier"
}

### comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier._NOTIFICATION_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.setState (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.IAbstractPeriodView — INHERITS → gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.LobbyNotifier — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.LobbyNotifier._LobbyNotifier__doNotify (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.LobbyNotifier — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.LobbyNotifier.setCountdown (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier.LobbyNotifier — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.lobby_notifier — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:26Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 13 relationships.
