# notification.NotificationsCollection runtime API

- Module: notification.NotificationsCollection
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:43Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### notification.NotificationsCollection

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Event", 
    "ITEMS_MAX_LENGTHS", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "NOTIFICATION_TYPE", 
    "NotificationsCollection", 
    "SearchCriteria", 
    "_NotificationDecorator", 
    "absolute_import"
  ]
}

### notification.NotificationsCollection.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.NotificationsCollection.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.NotificationsCollection.NOTIFICATION_TYPE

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

### notification.NotificationsCollection.NotificationsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_NotificationsCollection__removeNotification", 
    "addItem", 
    "clear", 
    "default", 
    "getItem", 
    "getListIterator", 
    "removeItem", 
    "removeItemsByType", 
    "updateItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationsCollection.NotificationsCollection._NotificationsCollection__removeNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCollection.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection.NotificationsCollection.addItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCollection.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection.NotificationsCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCollection.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection.NotificationsCollection.default

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCollection.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection.NotificationsCollection.getItem

- Kind: method
- Signature: (self, typeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCollection.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection.NotificationsCollection.getListIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typesRange"
    ], 
    "code_flags": 16483, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/NotificationsCollection.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection.NotificationsCollection.removeItem

- Kind: method
- Signature: (self, typeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCollection.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection.NotificationsCollection.removeItemsByType

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCollection.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection.NotificationsCollection.updateItem

- Kind: method
- Signature: (self, typeID, itemID, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection.NotificationsCollection", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "typeID", 
      "itemID", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCollection.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection.SearchCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_typeID", 
    "clear", 
    "getType"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### notification.NotificationsCollection.SearchCriteria.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection.SearchCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection.SearchCriteria.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection.SearchCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_entity", 
    "_entityID", 
    "_isOrderChanged", 
    "_make", 
    "_settings", 
    "_vo", 
    "clear", 
    "decrementCounterOnHidden", 
    "getButtonLayout", 
    "getCounterInfo", 
    "getEntity", 
    "getGroup", 
    "getID", 
    "getListVO", 
    "getOrder", 
    "getPopUpVO", 
    "getPriorityLevel", 
    "getSavedData", 
    "getSettings", 
    "getType", 
    "isAlert", 
    "isNotify", 
    "isOrderChanged", 
    "isPinned", 
    "isShouldCountOnlyOnce", 
    "onlyNCList", 
    "onlyPopUp", 
    "showAt", 
    "update"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### notification.NotificationsCollection._NotificationDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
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
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.decrementCounterOnHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.getButtonLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.getCounterInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.getEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.getListVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.getPopUpVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.getPriorityLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.isAlert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.isOrderChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.onlyNCList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.onlyPopUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.showAt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCollection._NotificationDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCollection._NotificationDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 182, 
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

- notification.NotificationsCollection.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationsCollection.NotificationsCollection — DECLARES_METHOD → notification.NotificationsCollection.NotificationsCollection._NotificationsCollection__removeNotification (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection — DECLARES_METHOD → notification.NotificationsCollection.NotificationsCollection.addItem (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection — DECLARES_METHOD → notification.NotificationsCollection.NotificationsCollection.clear (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection — DECLARES_METHOD → notification.NotificationsCollection.NotificationsCollection.default (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection — DECLARES_METHOD → notification.NotificationsCollection.NotificationsCollection.getItem (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection — DECLARES_METHOD → notification.NotificationsCollection.NotificationsCollection.getListIterator (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection — DECLARES_METHOD → notification.NotificationsCollection.NotificationsCollection.removeItem (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection — DECLARES_METHOD → notification.NotificationsCollection.NotificationsCollection.removeItemsByType (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection — DECLARES_METHOD → notification.NotificationsCollection.NotificationsCollection.updateItem (Runtime class dictionary)
- notification.NotificationsCollection.NotificationsCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationsCollection.SearchCriteria — DECLARES_METHOD → notification.NotificationsCollection.SearchCriteria.clear (Runtime class dictionary)
- notification.NotificationsCollection.SearchCriteria — DECLARES_METHOD → notification.NotificationsCollection.SearchCriteria.getType (Runtime class dictionary)
- notification.NotificationsCollection.SearchCriteria — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator._make (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.clear (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.getButtonLayout (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.getCounterInfo (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.getEntity (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.getGroup (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.getID (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.getListVO (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.getOrder (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.getPopUpVO (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.getPriorityLevel (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.getSavedData (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.getSettings (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.getType (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.isAlert (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.isNotify (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.isOrderChanged (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.isPinned (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.onlyNCList (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.onlyPopUp (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.showAt (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — DECLARES_METHOD → notification.NotificationsCollection._NotificationDecorator.update (Runtime class dictionary)
- notification.NotificationsCollection._NotificationDecorator — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- notification.NotificationsCollection — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:43Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 40 relationships.
