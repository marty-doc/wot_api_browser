# gui.Scaleform.daapi.view.lobby.rally.BaseRallyView runtime API

- Module: gui.Scaleform.daapi.view.lobby.rally.BaseRallyView
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:21Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseRallyView", 
    "BaseRallyViewMeta", 
    "EVENT_BUS_SCOPE", 
    "IGlobalListener", 
    "LOG_DEBUG", 
    "LeavePrbAction", 
    "MethodsRules", 
    "absolute_import", 
    "events", 
    "g_eventBus", 
    "getPrbRequestCoolDown"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_checkCoolDowns", 
    "_dispose", 
    "_doLeave", 
    "_handleSetPrebattleCoolDown", 
    "_populate", 
    "_startListening", 
    "_stopListening", 
    "getCoolDownRequests", 
    "setData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._checkCoolDowns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyView.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyView.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._doLeave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isExit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyView.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyView.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._populate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._startListening

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyView.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView.getCoolDownRequests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyView.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView.setData

- Kind: method
- Signature: (self, initialData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initialData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyView.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_setCoolDownS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyViewMeta.as_setCoolDownS

- Kind: method
- Signature: (self, value, requestId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "requestId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.LeavePrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.delay

- Kind: method
- Signature: (self, delayerName, notification, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delayerName", 
      "notification"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.isDelayerProcessed

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.isSkipable

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.processDelayer

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.skip

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.skipListenerNotification

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.getPrbRequestCoolDown

- Kind: function
- Signature: (rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rqTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/cooldown.py", 
    "first_line": 39, 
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

- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyViewMeta.as_setCoolDownS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._checkCoolDowns (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._startListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView._stopListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView.getCoolDownRequests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView — INHERITS → gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.LeavePrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.delay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.isSkipable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.processDelayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.skip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.MethodsRules — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyView — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:21Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 34 relationships.
