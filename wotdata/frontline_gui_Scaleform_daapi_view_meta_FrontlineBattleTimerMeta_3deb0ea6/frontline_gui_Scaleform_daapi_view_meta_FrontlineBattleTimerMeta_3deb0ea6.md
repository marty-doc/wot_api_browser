# frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta runtime API

- Module: frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:00Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BattleTimer", 
    "FrontlineBattleTimerMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_BattleTimer__checkEndWarningStatus", 
    "_BattleTimer__onShowDeathScreen", 
    "_BattleTimer__onVehicleLeaveWorld", 
    "_BattleTimer__stopTicking", 
    "_BattleTimer__validateEndingSoonTime", 
    "_callWWISE", 
    "_dispose", 
    "_populate", 
    "_sendTime", 
    "_setColor", 
    "_startTicking", 
    "arenaVisitor", 
    "destroy", 
    "getRoundLength", 
    "hideTotalTime", 
    "sessionProvider", 
    "setState", 
    "setTotalTime", 
    "showTotalTime"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleTimerMeta.BattleTimerMeta", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._BattleTimer__checkEndWarningStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._BattleTimer__onShowDeathScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._BattleTimer__onVehicleLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._BattleTimer__stopTicking

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._BattleTimer__validateEndingSoonTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._callWWISE

- Kind: method
- Signature: (self, wwiseEventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wwiseEventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._sendTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._setColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._startTicking

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer.getRoundLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer.hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer.showTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.FrontlineBattleTimerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_enableOvertimeS", 
    "as_setTotalTimeWithSecondsS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.FrontlineBattleTimerMeta.as_enableOvertimeS

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.FrontlineBattleTimerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleTimerMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.FrontlineBattleTimerMeta.as_setTotalTimeWithSecondsS

- Kind: method
- Signature: (self, minutes, seconds, timeFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.FrontlineBattleTimerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "minutes", 
      "seconds", 
      "timeFactor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleTimerMeta.py", 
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

- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._BattleTimer__checkEndWarningStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._BattleTimer__onShowDeathScreen (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._BattleTimer__onVehicleLeaveWorld (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._BattleTimer__stopTicking (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._BattleTimer__validateEndingSoonTime (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._callWWISE (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._sendTime (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._setColor (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer._startTicking (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer.destroy (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer.getRoundLength (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer.hideTotalTime (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer.setState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer.setTotalTime (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer.showTotalTime (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — INHERITS → gui.Scaleform.daapi.view.meta.BattleTimerMeta.BattleTimerMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.BattleTimer — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.FrontlineBattleTimerMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.FrontlineBattleTimerMeta.as_enableOvertimeS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.FrontlineBattleTimerMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.FrontlineBattleTimerMeta.as_setTotalTimeWithSecondsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.FrontlineBattleTimerMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:00Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 23 relationships.
