# gui.DialogsInterface runtime API

- Module: gui.DialogsInterface
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:57Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.DialogsInterface

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACCOUNT_KICK_REASONS", 
    "CheckBoxDialogMeta", 
    "DisconnectMeta", 
    "I18nConfirmDialogMeta", 
    "I18nInfoDialogMeta", 
    "Waiting", 
    "_DialogCallbackWrapper", 
    "absolute_import", 
    "decorators", 
    "events", 
    "g_eventBus", 
    "showDialog", 
    "showDisconnect", 
    "showI18nCheckBoxDialog", 
    "showI18nConfirmDialog", 
    "showI18nInfoDialog"
  ]
}

### gui.DialogsInterface.ACCOUNT_KICK_REASONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "BAN", 
    "BAN_RANGE", 
    "CLIENT_INACTIVE", 
    "CURFEW_BAN", 
    "DEMO_ACCOUNT_BOOTCAMP_FAILURE", 
    "DOSSIERS_UNAVAILABLE", 
    "LOGIN_TO_OTHER_GAME", 
    "NO_CONNECTION", 
    "PRIVATE_CHANNEL_IS_DISABLED", 
    "PRIVATE_CHANNEL_NAME_PROTECTION", 
    "SERVER_SHUT_DOWN", 
    "SESSION_TRACKER_KICK", 
    "SPAM_PROTECTION_DOSSIER", 
    "SPAM_PROTECTION_PDATA", 
    "SPAM_PROTECTION_SHOP", 
    "STEAM_LOGIN_NOT_ALLOWED", 
    "SYSTEM_FAILURE", 
    "UNAVAILABLE_PERIPHERY", 
    "UNKNOWN", 
    "VERSION_MISMATCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.DialogsInterface.CheckBoxDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getButtonsSubmitCancel", 
    "getCheckBoxButtonLabel", 
    "getCheckBoxSelected", 
    "getEventType", 
    "getViewScopeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta"
  ]
}

### gui.DialogsInterface.CheckBoxDialogMeta.getButtonsSubmitCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.CheckBoxDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/__init__.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.CheckBoxDialogMeta.getCheckBoxButtonLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.CheckBoxDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/__init__.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.CheckBoxDialogMeta.getCheckBoxSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.CheckBoxDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/__init__.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.CheckBoxDialogMeta.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.CheckBoxDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/__init__.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.CheckBoxDialogMeta.getViewScopeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.CheckBoxDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/__init__.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.DisconnectMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getCallbackWrapper", 
    "getMessage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nInfoDialogMeta"
  ]
}

### gui.DialogsInterface.DisconnectMeta.getCallbackWrapper

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.DisconnectMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/__init__.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.DisconnectMeta.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.DisconnectMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/__init__.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.I18nConfirmDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

### gui.DialogsInterface.I18nInfoDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

### gui.DialogsInterface.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.DialogsInterface.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.DialogsInterface.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface._DialogCallbackWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.DialogsInterface.showDialog

- Kind: function
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.DialogsInterface.showDisconnect

- Kind: function
- Signature: (reason=, kickReasonType=0, expiryTime=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/DialogsInterface.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.DialogsInterface.showI18nCheckBoxDialog

- Kind: function
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.DialogsInterface.showI18nConfirmDialog

- Kind: function
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.DialogsInterface.showI18nInfoDialog

- Kind: function
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.DialogsInterface.ACCOUNT_KICK_REASONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.DialogsInterface.CheckBoxDialogMeta — DECLARES_METHOD → gui.DialogsInterface.CheckBoxDialogMeta.getButtonsSubmitCancel (Runtime class dictionary)
- gui.DialogsInterface.CheckBoxDialogMeta — DECLARES_METHOD → gui.DialogsInterface.CheckBoxDialogMeta.getCheckBoxButtonLabel (Runtime class dictionary)
- gui.DialogsInterface.CheckBoxDialogMeta — DECLARES_METHOD → gui.DialogsInterface.CheckBoxDialogMeta.getCheckBoxSelected (Runtime class dictionary)
- gui.DialogsInterface.CheckBoxDialogMeta — DECLARES_METHOD → gui.DialogsInterface.CheckBoxDialogMeta.getEventType (Runtime class dictionary)
- gui.DialogsInterface.CheckBoxDialogMeta — DECLARES_METHOD → gui.DialogsInterface.CheckBoxDialogMeta.getViewScopeType (Runtime class dictionary)
- gui.DialogsInterface.CheckBoxDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta (Runtime class __bases__)
- gui.DialogsInterface.DisconnectMeta — DECLARES_METHOD → gui.DialogsInterface.DisconnectMeta.getCallbackWrapper (Runtime class dictionary)
- gui.DialogsInterface.DisconnectMeta — DECLARES_METHOD → gui.DialogsInterface.DisconnectMeta.getMessage (Runtime class dictionary)
- gui.DialogsInterface.DisconnectMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nInfoDialogMeta (Runtime class __bases__)
- gui.DialogsInterface.I18nConfirmDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.DialogsInterface.I18nInfoDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting.cancelCallback (Runtime class dictionary)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting.close (Runtime class dictionary)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting.getWaiting (Runtime class dictionary)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting.getWaitingView (Runtime class dictionary)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting.hide (Runtime class dictionary)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting.isOpened (Runtime class dictionary)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting.isResumeLocked (Runtime class dictionary)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting.isSuspended (Runtime class dictionary)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting.isVisible (Runtime class dictionary)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting.resume (Runtime class dictionary)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting.rollback (Runtime class dictionary)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting.show (Runtime class dictionary)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting.snapshort (Runtime class dictionary)
- gui.DialogsInterface.Waiting — DECLARES_METHOD → gui.DialogsInterface.Waiting.suspend (Runtime class dictionary)
- gui.DialogsInterface.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.DialogsInterface._DialogCallbackWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.DialogsInterface — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.DialogsInterface — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:57Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 32 relationships.
