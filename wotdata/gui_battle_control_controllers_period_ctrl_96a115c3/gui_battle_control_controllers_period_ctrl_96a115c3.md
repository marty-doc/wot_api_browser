# gui.battle_control.controllers.period_ctrl runtime API

- Module: gui.battle_control.controllers.period_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:23Z
- Symbols: 115
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.period_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ArenaPeriodController", 
    "ArenaPeriodPlayer", 
    "ArenaPeriodRecorder", 
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BigWorld", 
    "COUNTDOWN_STATE", 
    "IAbstractPeriodView", 
    "IArenaPeriodController", 
    "IConnectionManager", 
    "IGameplayLogic", 
    "IPlayersPanelsSwitcher", 
    "ITimersBar", 
    "PlayerEventID", 
    "ViewComponentsController", 
    "_COUNTDOWN_HIDE_SPEED", 
    "_PERIOD", 
    "_START_NOTIFICATION_TIME", 
    "absolute_import", 
    "createPeriodCtrl", 
    "dependency", 
    "event_dispatcher", 
    "weakref"
  ]
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "_ArenaPeriodController__clearCallback", 
    "_ArenaPeriodController__invokeAdditionInfoUpdate", 
    "_ArenaPeriodController__invokeViewPeriodUpdate", 
    "_ArenaPeriodController__setCallback", 
    "_ArenaPeriodController__tick", 
    "_arenaVisitor", 
    "_battleCtx", 
    "_calculate", 
    "_callbackID", 
    "_cdState", 
    "_countdown", 
    "_doNotify", 
    "_endTime", 
    "_gameplay", 
    "_getHideSpeed", 
    "_getTickInterval", 
    "_hideCountdown", 
    "_hideTotalTime", 
    "_isNotified", 
    "_length", 
    "_period", 
    "_playingTime", 
    "_setArenaWinStatus", 
    "_setCountdown", 
    "_setPlayingTimeOnArena", 
    "_setTotalTime", 
    "_switcherState", 
    "_timeNotifications", 
    "_totalTime", 
    "_ttState", 
    "_updateCountdown", 
    "addRemainingTimeNotification", 
    "getControllerID", 
    "getEndTime", 
    "getLength", 
    "getPeriod", 
    "invalidatePeriodInfo", 
    "setPeriodInfo", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__clearCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__invokeAdditionInfoUpdate

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__invokeViewPeriodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__setCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._calculate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._doNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._getHideSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._getTickInterval

- Kind: method
- Signature: (self, floatLength)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "floatLength"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "speed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setArenaWinStatus

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setCountdown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setPlayingTimeOnArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController._updateCountdown

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.addRemainingTimeNotification

- Kind: method
- Signature: (self, minutes, seconds, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "minutes", 
      "seconds", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.invalidatePeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "endTime", 
      "length", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.setPeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "endTime", 
      "length", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ArenaPeriodPlayer__replay", 
    "_calculate", 
    "_doNotify", 
    "_getHideSpeed", 
    "_getTickInterval", 
    "_setPlayingTimeOnArena", 
    "_setTotalTime", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
  ]
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._calculate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._doNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._getHideSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._getTickInterval

- Kind: method
- Signature: (self, floatLength)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "floatLength"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._setPlayingTimeOnArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ArenaPeriodRecorder__onDisconnected", 
    "_ArenaPeriodRecorder__onReplayStopped", 
    "_ArenaPeriodRecorder__recorder", 
    "_calculate", 
    "connectionMgr", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.ArenaPeriodController"
  ]
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder._ArenaPeriodRecorder__onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder._ArenaPeriodRecorder__onReplayStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder._calculate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.period_ctrl.COUNTDOWN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "speed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setAdditionalInfo

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IArenaPeriodController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidatePeriodInfo", 
    "setPeriodInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### gui.battle_control.controllers.period_ctrl.IArenaPeriodController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IArenaPeriodController.invalidatePeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IArenaPeriodController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "endTime", 
      "length", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IArenaPeriodController.setPeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IArenaPeriodController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "endTime", 
      "length", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.period_ctrl.IConnectionManager"
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameplayStateIDs", 
      "observerLifetimeObj", 
      "enterFn", 
      "exitFn"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "setInitialMode", 
    "setLargeMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher.setInitialMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher.setLargeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ITimersBar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "hideCountdown", 
    "hideTotalTime", 
    "setCountdown", 
    "setState", 
    "setTotalTime", 
    "updateBattleCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.period_ctrl.ITimersBar.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ITimersBar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "speed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ITimersBar.hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ITimersBar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ITimersBar.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ITimersBar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ITimersBar.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ITimersBar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ITimersBar.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ITimersBar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ITimersBar.updateBattleCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ITimersBar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.PlayerEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACCOUNT_BECOME_NON_PLAYER", 
    "ACCOUNT_BECOME_PLAYER", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ARENA_LOADING", 
    "AVATAR_BECOME_NON_PLAYER", 
    "AVATAR_BECOME_PLAYER", 
    "AVATAR_SHOW_GUI", 
    "BATTLE_START", 
    "NON_PLAYER_BECOME_PLAYER", 
    "PREBATTLE_HIGHLIGHTS_START", 
    "PREBATTLE_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.period_ctrl.ViewComponentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

### gui.battle_control.controllers.period_ctrl.ViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl.ViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.period_ctrl.ViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.period_ctrl._COUNTDOWN_HIDE_SPEED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.period_ctrl._PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### gui.battle_control.controllers.period_ctrl._START_NOTIFICATION_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.period_ctrl.createPeriodCtrl

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 496, 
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

- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__clearCallback (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__invokeAdditionInfoUpdate (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__invokeViewPeriodUpdate (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__setCallback (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._ArenaPeriodController__tick (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._calculate (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._doNotify (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._getHideSpeed (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._getTickInterval (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._hideCountdown (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._hideTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setArenaWinStatus (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setCountdown (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setPlayingTimeOnArena (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._setTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController._updateCountdown (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController.addRemainingTimeNotification (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getEndTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getLength (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController.getPeriod (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController.setPeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._calculate (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._doNotify (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._getHideSpeed (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._getTickInterval (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._setPlayingTimeOnArena (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer._setTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer.startControl (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodPlayer — INHERITS → gui.battle_control.controllers.period_ctrl.ArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder._ArenaPeriodRecorder__onDisconnected (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder._ArenaPeriodRecorder__onReplayStopped (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder._calculate (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder.startControl (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ArenaPeriodRecorder — INHERITS → gui.battle_control.controllers.period_ctrl.ArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.COUNTDOWN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IAbstractPeriodView — INHERITS → gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.IArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IArenaPeriodController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IArenaPeriodController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IArenaPeriodController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IArenaPeriodController.setPeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IArenaPeriodController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IConnectionManager.disconnect (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IConnectionManager.isConnected (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_PROPERTY → gui.battle_control.controllers.period_ctrl.IConnectionManager.areaID (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_PROPERTY → gui.battle_control.controllers.period_ctrl.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_PROPERTY → gui.battle_control.controllers.period_ctrl.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_PROPERTY → gui.battle_control.controllers.period_ctrl.IConnectionManager.databaseID (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_PROPERTY → gui.battle_control.controllers.period_ctrl.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_PROPERTY → gui.battle_control.controllers.period_ctrl.IConnectionManager.loginName (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_PROPERTY → gui.battle_control.controllers.period_ctrl.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_PROPERTY → gui.battle_control.controllers.period_ctrl.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_PROPERTY → gui.battle_control.controllers.period_ctrl.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_PROPERTY → gui.battle_control.controllers.period_ctrl.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — DECLARES_PROPERTY → gui.battle_control.controllers.period_ctrl.IConnectionManager.url (Runtime property descriptor)
- gui.battle_control.controllers.period_ctrl.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IGameplayLogic.start (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IGameplayLogic.stop (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IGameplayLogic.tick (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher.setInitialMode (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher.setLargeMode (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.ITimersBar — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ITimersBar.hideCountdown (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ITimersBar — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ITimersBar.hideTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ITimersBar — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ITimersBar.setCountdown (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ITimersBar — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ITimersBar.setState (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ITimersBar — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ITimersBar.setTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ITimersBar — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ITimersBar.updateBattleCtx (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ITimersBar — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.PlayerEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl.ViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.period_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.period_ctrl.ViewComponentsController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.period_ctrl — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.period_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.period_ctrl — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- gui.battle_control.controllers.period_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.period_ctrl — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:23Z | runtime_introspection | Read-only REPL inventory: 115 symbols and 116 relationships.
