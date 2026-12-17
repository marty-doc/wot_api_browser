# frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:51Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BigWorld", 
    "FrontlinePreBattleTimer", 
    "PreBattleTimerBase", 
    "R", 
    "absolute_import", 
    "backport", 
    "functions"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FrontlinePreBattleTimer__getTitle", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer._FrontlinePreBattleTimer__getTitle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_pre_battle_timer.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_pre_battle_timer.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_PreBattleTimerBase__setTimeShiftCallback", 
    "_PreBattleTimerBase__updateTimer", 
    "_clearTimeShiftCallback", 
    "_dispose", 
    "_getMessage", 
    "_isDisplayWinCondition", 
    "_onHideAll", 
    "_onPrebattleHighlightsClose", 
    "_onPrebattleHighlightsStart", 
    "_populate", 
    "getControllerID", 
    "hideCountdown", 
    "lobbyContext", 
    "sessionProvider", 
    "setCountdown", 
    "setPeriod", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.PrebattleTimerBaseMeta.PrebattleTimerBaseMeta", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._PreBattleTimerBase__setTimeShiftCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._PreBattleTimerBase__updateTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._clearTimeShiftCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._isDisplayWinCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._onHideAll

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._onPrebattleHighlightsClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._onPrebattleHighlightsStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "speed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer._FrontlinePreBattleTimer__getTitle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer.updateBattleCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer — INHERITS → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._PreBattleTimerBase__setTimeShiftCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._PreBattleTimerBase__updateTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._clearTimeShiftCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._getMessage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._isDisplayWinCondition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._onHideAll (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._onPrebattleHighlightsClose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._onPrebattleHighlightsStart (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.getControllerID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.hideCountdown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.setCountdown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.setPeriod (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.updateBattleCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — INHERITS → gui.Scaleform.daapi.view.meta.PrebattleTimerBaseMeta.PrebattleTimerBaseMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer — IMPORTS → gui.shared.utils.functions (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:51Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 24 relationships.
