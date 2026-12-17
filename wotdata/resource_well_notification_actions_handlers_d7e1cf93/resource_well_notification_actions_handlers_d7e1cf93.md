# resource_well.notification.actions_handlers runtime API

- Module: resource_well.notification.actions_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:02Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### resource_well.notification.actions_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "NOTIFICATION_TYPE", 
    "NavigationDisabledActionHandler", 
    "OpenResourceWellProgressionStartWindow", 
    "OpenResourceWellProgressionWindow", 
    "absolute_import", 
    "showMainWindow"
  ]
}

### resource_well.notification.actions_handlers.NOTIFICATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "LOOTBOX_SYSTEM_START", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.notification.actions_handlers.NavigationDisabledActionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_NavigationDisabledActionHandler__showMessage", 
    "_canNavigate", 
    "doAction", 
    "handleAction", 
    "prbDispatcher"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### resource_well.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.actions_handlers.NavigationDisabledActionHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.actions_handlers.NavigationDisabledActionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.actions_handlers.NavigationDisabledActionHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.actions_handlers.NavigationDisabledActionHandler", 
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
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.actions_handlers.NavigationDisabledActionHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.actions_handlers.NavigationDisabledActionHandler", 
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
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.notification.actions_handlers.NavigationDisabledActionHandler"
}

### resource_well.notification.actions_handlers.OpenResourceWellProgressionStartWindow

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

### resource_well.notification.actions_handlers.OpenResourceWellProgressionStartWindow.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.actions_handlers.OpenResourceWellProgressionStartWindow", 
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
    "filename": "resource_well/scripts/client/resource_well/notification/actions_handlers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.actions_handlers.OpenResourceWellProgressionStartWindow.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.actions_handlers.OpenResourceWellProgressionStartWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/actions_handlers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.actions_handlers.OpenResourceWellProgressionStartWindow.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.actions_handlers.OpenResourceWellProgressionStartWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/actions_handlers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.actions_handlers.OpenResourceWellProgressionWindow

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

### resource_well.notification.actions_handlers.OpenResourceWellProgressionWindow.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.actions_handlers.OpenResourceWellProgressionWindow", 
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
    "filename": "resource_well/scripts/client/resource_well/notification/actions_handlers.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.actions_handlers.OpenResourceWellProgressionWindow.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.actions_handlers.OpenResourceWellProgressionWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/actions_handlers.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.actions_handlers.OpenResourceWellProgressionWindow.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.actions_handlers.OpenResourceWellProgressionWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/actions_handlers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.actions_handlers.showMainWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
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

- resource_well.notification.actions_handlers.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → resource_well.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage (Runtime class dictionary)
- resource_well.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → resource_well.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate (Runtime class dictionary)
- resource_well.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → resource_well.notification.actions_handlers.NavigationDisabledActionHandler.doAction (Runtime class dictionary)
- resource_well.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → resource_well.notification.actions_handlers.NavigationDisabledActionHandler.handleAction (Runtime class dictionary)
- resource_well.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_PROPERTY → resource_well.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher (Runtime property descriptor)
- resource_well.notification.actions_handlers.NavigationDisabledActionHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- resource_well.notification.actions_handlers.OpenResourceWellProgressionStartWindow — DECLARES_METHOD → resource_well.notification.actions_handlers.OpenResourceWellProgressionStartWindow.doAction (Runtime class dictionary)
- resource_well.notification.actions_handlers.OpenResourceWellProgressionStartWindow — DECLARES_METHOD → resource_well.notification.actions_handlers.OpenResourceWellProgressionStartWindow.getActions (Runtime class dictionary)
- resource_well.notification.actions_handlers.OpenResourceWellProgressionStartWindow — DECLARES_METHOD → resource_well.notification.actions_handlers.OpenResourceWellProgressionStartWindow.getNotType (Runtime class dictionary)
- resource_well.notification.actions_handlers.OpenResourceWellProgressionStartWindow — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- resource_well.notification.actions_handlers.OpenResourceWellProgressionWindow — DECLARES_METHOD → resource_well.notification.actions_handlers.OpenResourceWellProgressionWindow.doAction (Runtime class dictionary)
- resource_well.notification.actions_handlers.OpenResourceWellProgressionWindow — DECLARES_METHOD → resource_well.notification.actions_handlers.OpenResourceWellProgressionWindow.getActions (Runtime class dictionary)
- resource_well.notification.actions_handlers.OpenResourceWellProgressionWindow — DECLARES_METHOD → resource_well.notification.actions_handlers.OpenResourceWellProgressionWindow.getNotType (Runtime class dictionary)
- resource_well.notification.actions_handlers.OpenResourceWellProgressionWindow — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:02Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 15 relationships.
