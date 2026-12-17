# gui.Scaleform.daapi.view.meta.PrebattleTimerMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.PrebattleTimerMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:39:19Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "PreBattleTimerBase", 
    "PrebattleTimerMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase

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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._PreBattleTimerBase__setTimeShiftCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase", 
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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._PreBattleTimerBase__updateTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase", 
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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._clearTimeShiftCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase", 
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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase", 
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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase", 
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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._isDisplayWinCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase", 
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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._onHideAll

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase", 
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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._onPrebattleHighlightsClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase", 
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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._onPrebattleHighlightsStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase", 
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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase", 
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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase", 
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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase", 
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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase", 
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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase", 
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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase", 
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

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_addInfoS", 
    "as_setInfoHintS", 
    "as_showInfoS", 
    "onHideInfo", 
    "onShowInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
  ]
}

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta.as_addInfoS

- Kind: method
- Signature: (self, linkage, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "linkage", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PrebattleTimerMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta.as_setInfoHintS

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PrebattleTimerMeta.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta.as_showInfoS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PrebattleTimerMeta.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta.onHideInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PrebattleTimerMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta.onShowInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PrebattleTimerMeta.py", 
    "first_line": 11, 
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

- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._PreBattleTimerBase__setTimeShiftCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._PreBattleTimerBase__updateTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._clearTimeShiftCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._getMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._isDisplayWinCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._onHideAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._onPrebattleHighlightsClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._onPrebattleHighlightsStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase.getControllerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — INHERITS → gui.Scaleform.daapi.view.meta.PrebattleTimerBaseMeta.PrebattleTimerBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PreBattleTimerBase — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta.as_addInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta.as_setInfoHintS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta.as_showInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta.onHideInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta.onShowInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:39:19Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 24 relationships.
