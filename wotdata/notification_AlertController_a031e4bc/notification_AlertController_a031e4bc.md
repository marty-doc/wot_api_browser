# notification.AlertController runtime API

- Module: notification.AlertController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:42Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### notification.AlertController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "attribute_count": 5, 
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
  "owner_class": "notification.AlertController.AlertController"
}

### notification.AlertController.AlertController.showAlertMessage

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.AlertController"
}

### notification.AlertController.BaseMessagesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "notification.AlertController.BaseMessagesController"
}

### notification.AlertController.SystemMessageMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "notification.AlertController.SystemMessageMeta"
}

### notification.AlertController.SystemMessageMeta.getCancelLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.SystemMessageMeta"
}

### notification.AlertController.SystemMessageMeta.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.SystemMessageMeta"
}

### notification.AlertController.SystemMessageMeta.getMessageObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.SystemMessageMeta"
}

### notification.AlertController.SystemMessageMeta.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.SystemMessageMeta"
}

### notification.AlertController.SystemMessageMeta.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.SystemMessageMeta"
}

### notification.AlertController.SystemMessageMeta.getViewScopeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.AlertController.SystemMessageMeta"
}

### notification.AlertController.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:34:42Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.
