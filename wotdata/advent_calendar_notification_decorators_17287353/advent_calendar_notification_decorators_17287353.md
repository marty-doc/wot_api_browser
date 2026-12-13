# advent_calendar.notification.decorators runtime API

- Module: advent_calendar.notification.decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:21Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### advent_calendar.notification.decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "DoorsAvailableDecorator", 
    "MessageDecorator", 
    "NOTIFICATION_TYPE", 
    "NotificationGroup", 
    "NotificationGuiSettings", 
    "absolute_import", 
    "g_settings"
  ]
}

### advent_calendar.notification.decorators.DoorsAvailableDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DoorsAvailableDecorator__makeEntity", 
    "_DoorsAvailableDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### advent_calendar.notification.decorators.DoorsAvailableDecorator._DoorsAvailableDecorator__makeEntity

- Kind: method
- Signature: (self, linkageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.decorators.DoorsAvailableDecorator"
}

### advent_calendar.notification.decorators.DoorsAvailableDecorator._DoorsAvailableDecorator__makeSettings

- Kind: method
- Signature: (priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.decorators.DoorsAvailableDecorator"
}

### advent_calendar.notification.decorators.DoorsAvailableDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.decorators.DoorsAvailableDecorator"
}

### advent_calendar.notification.decorators.DoorsAvailableDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.decorators.DoorsAvailableDecorator"
}

### advent_calendar.notification.decorators.MessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### advent_calendar.notification.decorators.MessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.decorators.MessageDecorator"
}

### advent_calendar.notification.decorators.MessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.decorators.MessageDecorator"
}

### advent_calendar.notification.decorators.MessageDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.decorators.MessageDecorator"
}

### advent_calendar.notification.decorators.MessageDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.decorators.MessageDecorator"
}

### advent_calendar.notification.decorators.MessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.decorators.MessageDecorator"
}

### advent_calendar.notification.decorators.MessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.decorators.MessageDecorator"
}

### advent_calendar.notification.decorators.NOTIFICATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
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

### advent_calendar.notification.decorators.NotificationGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### advent_calendar.notification.decorators.NotificationGuiSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### advent_calendar.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.decorators.NotificationGuiSettings"
}

### advent_calendar.notification.decorators.NotificationGuiSettings.getCustomEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.decorators.NotificationGuiSettings"
}

### advent_calendar.notification.decorators.NotificationGuiSettings.setCustomEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.decorators.NotificationGuiSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar.notification.decorators.DoorsAvailableDecorator — DECLARES_METHOD → advent_calendar.notification.decorators.DoorsAvailableDecorator._DoorsAvailableDecorator__makeEntity (Runtime class dictionary)
- advent_calendar.notification.decorators.DoorsAvailableDecorator — DECLARES_METHOD → advent_calendar.notification.decorators.DoorsAvailableDecorator._DoorsAvailableDecorator__makeSettings (Runtime class dictionary)
- advent_calendar.notification.decorators.DoorsAvailableDecorator — DECLARES_METHOD → advent_calendar.notification.decorators.DoorsAvailableDecorator.getGroup (Runtime class dictionary)
- advent_calendar.notification.decorators.DoorsAvailableDecorator — DECLARES_METHOD → advent_calendar.notification.decorators.DoorsAvailableDecorator.getType (Runtime class dictionary)
- advent_calendar.notification.decorators.DoorsAvailableDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- advent_calendar.notification.decorators.MessageDecorator — DECLARES_METHOD → advent_calendar.notification.decorators.MessageDecorator._make (Runtime class dictionary)
- advent_calendar.notification.decorators.MessageDecorator — DECLARES_METHOD → advent_calendar.notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- advent_calendar.notification.decorators.MessageDecorator — DECLARES_METHOD → advent_calendar.notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- advent_calendar.notification.decorators.MessageDecorator — DECLARES_METHOD → advent_calendar.notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- advent_calendar.notification.decorators.MessageDecorator — DECLARES_METHOD → advent_calendar.notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- advent_calendar.notification.decorators.MessageDecorator — DECLARES_METHOD → advent_calendar.notification.decorators.MessageDecorator.update (Runtime class dictionary)
- advent_calendar.notification.decorators.MessageDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- advent_calendar.notification.decorators.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.notification.decorators.NotificationGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.notification.decorators.NotificationGuiSettings — DECLARES_METHOD → advent_calendar.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate (Runtime class dictionary)
- advent_calendar.notification.decorators.NotificationGuiSettings — DECLARES_METHOD → advent_calendar.notification.decorators.NotificationGuiSettings.getCustomEvent (Runtime class dictionary)
- advent_calendar.notification.decorators.NotificationGuiSettings — DECLARES_METHOD → advent_calendar.notification.decorators.NotificationGuiSettings.setCustomEvent (Runtime class dictionary)
- advent_calendar.notification.decorators.NotificationGuiSettings — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:21Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 18 relationships.
