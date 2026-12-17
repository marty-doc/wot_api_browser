# notification.AlertController runtime API

- Module: notification.AlertController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:31Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### notification.AlertController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AlertController", 
    "BaseMessagesController", 
    "DialogsInterface", 
    "Event", 
    "SystemMessageMeta", 
    "absolute_import", 
    "adisp_process"
  ]
}

### notification.AlertController.AlertController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isAlertShowing", 
    "showAlertMessage"
  ], 
  "bases": [
    "notification.BaseMessagesController.BaseMessagesController"
  ]
}

### notification.AlertController.AlertController.isAlertShowing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.AlertController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/AlertController.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.AlertController.AlertController.showAlertMessage

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.AlertController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.AlertController.BaseMessagesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "cleanUp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.AlertController.BaseMessagesController.cleanUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.BaseMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/notification/BaseMessagesController.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.AlertController.SystemMessageMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "cleanUp", 
    "getCancelLabel", 
    "getEventType", 
    "getMessageObject", 
    "getSettings", 
    "getTitle", 
    "getViewScopeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.IDialogMeta"
  ]
}

### notification.AlertController.SystemMessageMeta.cleanUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.SystemMessageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageMeta.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.AlertController.SystemMessageMeta.getCancelLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.SystemMessageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageMeta.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.AlertController.SystemMessageMeta.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.SystemMessageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageMeta.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.AlertController.SystemMessageMeta.getMessageObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.SystemMessageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageMeta.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.AlertController.SystemMessageMeta.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.SystemMessageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageMeta.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.AlertController.SystemMessageMeta.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.SystemMessageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageMeta.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.AlertController.SystemMessageMeta.getViewScopeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.SystemMessageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageMeta.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.AlertController.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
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

- notification.AlertController.AlertController — DECLARES_METHOD → notification.AlertController.AlertController.isAlertShowing (Runtime class dictionary)
- notification.AlertController.AlertController — DECLARES_METHOD → notification.AlertController.AlertController.showAlertMessage (Runtime class dictionary)
- notification.AlertController.AlertController — INHERITS → notification.BaseMessagesController.BaseMessagesController (Runtime class __bases__)
- notification.AlertController.BaseMessagesController — DECLARES_METHOD → notification.AlertController.BaseMessagesController.cleanUp (Runtime class dictionary)
- notification.AlertController.BaseMessagesController — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.AlertController.SystemMessageMeta — DECLARES_METHOD → notification.AlertController.SystemMessageMeta.cleanUp (Runtime class dictionary)
- notification.AlertController.SystemMessageMeta — DECLARES_METHOD → notification.AlertController.SystemMessageMeta.getCancelLabel (Runtime class dictionary)
- notification.AlertController.SystemMessageMeta — DECLARES_METHOD → notification.AlertController.SystemMessageMeta.getEventType (Runtime class dictionary)
- notification.AlertController.SystemMessageMeta — DECLARES_METHOD → notification.AlertController.SystemMessageMeta.getMessageObject (Runtime class dictionary)
- notification.AlertController.SystemMessageMeta — DECLARES_METHOD → notification.AlertController.SystemMessageMeta.getSettings (Runtime class dictionary)
- notification.AlertController.SystemMessageMeta — DECLARES_METHOD → notification.AlertController.SystemMessageMeta.getTitle (Runtime class dictionary)
- notification.AlertController.SystemMessageMeta — DECLARES_METHOD → notification.AlertController.SystemMessageMeta.getViewScopeType (Runtime class dictionary)
- notification.AlertController.SystemMessageMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.IDialogMeta (Runtime class __bases__)
- notification.AlertController — IMPORTS → Event (Runtime module namespace reference)
- notification.AlertController — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:31Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.
