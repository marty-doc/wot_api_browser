# gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:31Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleReplay", 
    "CallbackPrecisePythonTimer", 
    "CallbackTruePythonTimer", 
    "PrecisePythonTimer", 
    "ReplayStatusNotificationContainer", 
    "StatusNotificationContainer", 
    "StatusNotificationsGroup", 
    "TimeSnapshotHandler", 
    "TimerSN", 
    "_ReplaySnapshotHandler", 
    "_logger", 
    "absolute_import", 
    "g_replayEvents", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackPrecisePythonTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackPrecisePythonTimer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackPrecisePythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/replay_components.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackTruePythonTimer__timeLeft", 
    "_hideView", 
    "_setViewSnapshot", 
    "_showView", 
    "clear", 
    "getTimeLeft"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer._hideView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/replay_components.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer._setViewSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/replay_components.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer._showView

- Kind: method
- Signature: (self, isBubble)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBubble"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/replay_components.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/replay_components.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/replay_components.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_PrecisePythonTimer__clearShort1stPeriodCb", 
    "_PrecisePythonTimer__interval", 
    "_PrecisePythonTimer__onShort1stPeriodFinished", 
    "_PrecisePythonTimer__short1stPeriodCbId", 
    "_setViewSnapshot", 
    "_startTick", 
    "_stopTick", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._PrecisePythonTimer__clearShort1stPeriodCb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._PrecisePythonTimer__onShort1stPeriodFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._setViewSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._startTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.ReplayStatusNotificationContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.components.StatusNotificationContainer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_StatusNotificationContainer__onItemUpdated", 
    "destroy", 
    "getItemsData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer._StatusNotificationContainer__onItemUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer.getItemsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "GROUP_ITEM_ID", 
    "GROUP_VIEW_ITEM_ID", 
    "_StatusNotificationsGroup__onItemUpdated", 
    "destroy", 
    "getItemID", 
    "getVO", 
    "getViewTypeID", 
    "start", 
    "updateItems"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.components.StatusNotificationItem"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup._StatusNotificationsGroup__onItemUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.updateItems

- Kind: method
- Signature: (self, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/components.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "destroy", 
    "getCurrentTimeSnapshot", 
    "setTimeParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler.getCurrentTimeSnapshot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/sn_items.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler.setTimeParams

- Kind: method
- Signature: (self, totalTime, finishTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler", 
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
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN._TimerSN__applySnapshot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN._TimerSN__destroyHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN._updateTimeParams

- Kind: method
- Signature: (self, totalTime, finishTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN.setTimeHandler

- Kind: method
- Signature: (self, clazz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ReplaySnapshotHandler__destroyTicker", 
    "_ReplaySnapshotHandler__onReplayPaused", 
    "_ReplaySnapshotHandler__onTickerFinished", 
    "_ReplaySnapshotHandler__onTickerTick", 
    "_ReplaySnapshotHandler__restartTicker", 
    "destroy", 
    "setTimeParams"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__destroyTicker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/replay_components.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__onReplayPaused

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/replay_components.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__onTickerFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/replay_components.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__onTickerTick

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/replay_components.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__restartTicker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/replay_components.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/replay_components.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler.setTimeParams

- Kind: method
- Signature: (self, totalTime, finishTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "totalTime", 
      "finishTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/replay_components.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._logger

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.g_replayEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackPrecisePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackPrecisePythonTimer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackPrecisePythonTimer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer.getTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.CallbackTruePythonTimer — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._PrecisePythonTimer__clearShort1stPeriodCb (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._PrecisePythonTimer__onShort1stPeriodFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.PrecisePythonTimer — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.ReplayStatusNotificationContainer — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.components.StatusNotificationContainer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer._StatusNotificationContainer__onItemUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer.getItemsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup._StatusNotificationsGroup__onItemUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.getItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.getViewTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup.updateItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.StatusNotificationsGroup — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.components.StatusNotificationItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler.getCurrentTimeSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler.setTimeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimeSnapshotHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN._TimerSN__applySnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN._TimerSN__destroyHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN._updateTimeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN.setTimeHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components.TimerSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.VehicleStateSN (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__destroyTicker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__onReplayPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__onTickerFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__onTickerTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler._ReplaySnapshotHandler__restartTicker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler.setTimeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components._ReplaySnapshotHandler — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimeSnapshotHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:31Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 51 relationships.
