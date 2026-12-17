# battle_royale.notification runtime API

- Module: battle_royale.notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:26Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### battle_royale.notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ShowBRProgressionActionHandler", 
    "absolute_import", 
    "actions_handlers", 
    "decorators", 
    "registerClientNotificationHandlers", 
    "registerNotificationsActionsHandlers"
  ]
}

### battle_royale.notification.ShowBRProgressionActionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### battle_royale.notification.ShowBRProgressionActionHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.ShowBRProgressionActionHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/notification/actions_handlers.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.notification.ShowBRProgressionActionHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.ShowBRProgressionActionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/notification/actions_handlers.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.notification.ShowBRProgressionActionHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.ShowBRProgressionActionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/notification/actions_handlers.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.notification.registerClientNotificationHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/notification/__init__.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.notification.registerNotificationsActionsHandlers

- Kind: function
- Signature: (handlersClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "handlersClasses"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 426, 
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

- battle_royale.notification.ShowBRProgressionActionHandler — DECLARES_METHOD → battle_royale.notification.ShowBRProgressionActionHandler.doAction (Runtime class dictionary)
- battle_royale.notification.ShowBRProgressionActionHandler — DECLARES_METHOD → battle_royale.notification.ShowBRProgressionActionHandler.getActions (Runtime class dictionary)
- battle_royale.notification.ShowBRProgressionActionHandler — DECLARES_METHOD → battle_royale.notification.ShowBRProgressionActionHandler.getNotType (Runtime class dictionary)
- battle_royale.notification.ShowBRProgressionActionHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- battle_royale.notification — IMPORTS → battle_royale.notification.actions_handlers (Runtime module namespace reference)
- battle_royale.notification — IMPORTS → battle_royale.notification.decorators (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:26Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
