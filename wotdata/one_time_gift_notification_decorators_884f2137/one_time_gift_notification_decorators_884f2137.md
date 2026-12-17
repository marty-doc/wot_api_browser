# one_time_gift.notification.decorators runtime API

- Module: one_time_gift.notification.decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:30Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### one_time_gift.notification.decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MessageDecorator", 
    "NOTIFICATION_TYPE", 
    "NotificationGroup", 
    "NotificationGuiSettings", 
    "RewardAvailableDecorator", 
    "absolute_import", 
    "g_settings"
  ]
}

### one_time_gift.notification.decorators.MessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_make", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### one_time_gift.notification.decorators.MessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.decorators.MessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.decorators.MessageDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.decorators.MessageDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.decorators.MessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.decorators.MessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.decorators.NOTIFICATION_TYPE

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

### one_time_gift.notification.decorators.NotificationGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "INFO", 
    "INVITE", 
    "OFFER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.notification.decorators.NotificationGuiSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_NotificationGuiSettings__customEvent", 
    "_NotificationGuiSettings__validate", 
    "auxData", 
    "decorator", 
    "getCustomEvent", 
    "groupID", 
    "isAlert", 
    "isNotify", 
    "lifeTime", 
    "messageSubtype", 
    "messageType", 
    "onlyNCList", 
    "onlyPopUp", 
    "priorityLevel", 
    "setCustomEvent", 
    "showAt"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.decorators.NotificationGuiSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.decorators.NotificationGuiSettings.getCustomEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.decorators.NotificationGuiSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.decorators.NotificationGuiSettings.setCustomEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.decorators.NotificationGuiSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eType", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.decorators.RewardAvailableDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LIFETIME_IN_MS", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### one_time_gift.notification.decorators.RewardAvailableDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.decorators.RewardAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.decorators.RewardAvailableDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.decorators.RewardAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/decorators.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.decorators.RewardAvailableDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.decorators.RewardAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/decorators.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.decorators.RewardAvailableDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.decorators.RewardAvailableDecorator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/decorators.py", 
    "first_line": 32, 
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

- one_time_gift.notification.decorators.MessageDecorator — DECLARES_METHOD → one_time_gift.notification.decorators.MessageDecorator._make (Runtime class dictionary)
- one_time_gift.notification.decorators.MessageDecorator — DECLARES_METHOD → one_time_gift.notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- one_time_gift.notification.decorators.MessageDecorator — DECLARES_METHOD → one_time_gift.notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- one_time_gift.notification.decorators.MessageDecorator — DECLARES_METHOD → one_time_gift.notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- one_time_gift.notification.decorators.MessageDecorator — DECLARES_METHOD → one_time_gift.notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- one_time_gift.notification.decorators.MessageDecorator — DECLARES_METHOD → one_time_gift.notification.decorators.MessageDecorator.update (Runtime class dictionary)
- one_time_gift.notification.decorators.MessageDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- one_time_gift.notification.decorators.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.notification.decorators.NotificationGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.notification.decorators.NotificationGuiSettings — DECLARES_METHOD → one_time_gift.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate (Runtime class dictionary)
- one_time_gift.notification.decorators.NotificationGuiSettings — DECLARES_METHOD → one_time_gift.notification.decorators.NotificationGuiSettings.getCustomEvent (Runtime class dictionary)
- one_time_gift.notification.decorators.NotificationGuiSettings — DECLARES_METHOD → one_time_gift.notification.decorators.NotificationGuiSettings.setCustomEvent (Runtime class dictionary)
- one_time_gift.notification.decorators.NotificationGuiSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.notification.decorators.RewardAvailableDecorator — DECLARES_METHOD → one_time_gift.notification.decorators.RewardAvailableDecorator.getGroup (Runtime class dictionary)
- one_time_gift.notification.decorators.RewardAvailableDecorator — DECLARES_METHOD → one_time_gift.notification.decorators.RewardAvailableDecorator.getSavedData (Runtime class dictionary)
- one_time_gift.notification.decorators.RewardAvailableDecorator — DECLARES_METHOD → one_time_gift.notification.decorators.RewardAvailableDecorator.getType (Runtime class dictionary)
- one_time_gift.notification.decorators.RewardAvailableDecorator — DECLARES_METHOD → one_time_gift.notification.decorators.RewardAvailableDecorator.isPinned (Runtime class dictionary)
- one_time_gift.notification.decorators.RewardAvailableDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:30Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 18 relationships.
