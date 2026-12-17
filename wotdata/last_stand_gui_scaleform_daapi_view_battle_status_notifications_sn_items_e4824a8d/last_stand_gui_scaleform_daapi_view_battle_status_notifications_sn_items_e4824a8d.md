# last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:09Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "CallbackDelayer", 
    "HalfOverturnedSN", 
    "LSHalfOverturnedSN", 
    "LSPersonalDeathZoneSN", 
    "LSStaticDeathZoneSN", 
    "R", 
    "ShieldBuffSN", 
    "StaticDeathZoneSN", 
    "TimerSN", 
    "VEHICLE_VIEW_STATE", 
    "_BaseBuffSN", 
    "_DestroyTimerSN", 
    "_LSLocalizationProvider", 
    "_LSTYPES", 
    "absolute_import", 
    "backport", 
    "sn_items", 
    "typing"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getSupportedLevel", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN._getSupportedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSHalfOverturnedSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getDescription"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSHalfOverturnedSN._getDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSHalfOverturnedSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LSPersonalDeathZoneSN__hideTimer", 
    "_getDescription", 
    "_update", 
    "destroy", 
    "getItemID", 
    "getViewTypeID"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN._LSPersonalDeathZoneSN__hideTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN._getDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSStaticDeathZoneSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSStaticDeathZoneSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSStaticDeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BUFF_KEY", 
    "_getTitle", 
    "getViewTypeID"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN._getTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_getSupportedLevel", 
    "_update", 
    "getItemID", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN._getDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN._getSupportedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TimerSN__applySnapshot", 
    "_TimerSN__destroyHandler", 
    "_updateTimeParams", 
    "destroy", 
    "getVO", 
    "setTimeHandler"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN._TimerSN__applySnapshot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currTime", 
      "totalTime", 
      "isUpdateRequired"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN._TimerSN__destroyHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN._updateTimeParams

- Kind: method
- Signature: (self, totalTime, finishTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "totalTime", 
      "finishTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN.setTimeHandler

- Kind: method
- Signature: (self, clazz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clazz"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.VEHICLE_VIEW_STATE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BUFF_KEY", 
    "_canActivate", 
    "_hideTimer", 
    "_onBuffUpdate", 
    "_showWithTimer", 
    "_update", 
    "_updateLogic", 
    "destroy", 
    "getItemID", 
    "lsBattleGuiCtrl", 
    "start"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._canActivate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._hideTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._onBuffUpdate

- Kind: method
- Signature: (self, isActvie, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isActvie", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._showWithTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "duration", 
      "finishTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._updateLogic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ANY_SUPPORTED_LEVEL", 
    "_getSupportedLevel", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN._getSupportedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_stringResource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider._stringResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSTYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_DEATH_ZONE", 
    "LS_PERSONAL_DEATH_ZONE", 
    "LS_SHIELD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.delayCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer.stopCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN._getSupportedLevel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN.getViewTypeID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.HalfOverturnedSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._OverturnedBaseSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSHalfOverturnedSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSHalfOverturnedSN._getDescription (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSHalfOverturnedSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HalfOverturnedSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSHalfOverturnedSN — INHERITS → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN._LSPersonalDeathZoneSN__hideTimer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN._getDescription (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN._update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN.getItemID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN.getViewTypeID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSPersonalDeathZoneSN — INHERITS → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSStaticDeathZoneSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSStaticDeathZoneSN.getViewTypeID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.LSStaticDeathZoneSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.StaticDeathZoneSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN._getTitle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN.getViewTypeID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.ShieldBuffSN — INHERITS → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN._getDescription (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN._getSupportedLevel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN._update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN.getItemID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN.getViewTypeID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.StaticDeathZoneSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN._TimerSN__applySnapshot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN._TimerSN__destroyHandler (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN._updateTimeParams (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN.getVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN.setTimeHandler (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.TimerSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.VEHICLE_VIEW_STATE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items.VEHICLE_VIEW_STATE — INHERITS → gui.battle_control.battle_constants.VEHICLE_VIEW_STATE (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._canActivate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._hideTimer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._onBuffUpdate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._showWithTimer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN._updateLogic (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.getItemID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items._DestroyTimerSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._BaseBuffSN — INHERITS → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN._getSupportedLevel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._DestroyTimerSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider._stringResource (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSLocalizationProvider — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items._LSTYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items — IMPORTS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:09Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 65 relationships.
