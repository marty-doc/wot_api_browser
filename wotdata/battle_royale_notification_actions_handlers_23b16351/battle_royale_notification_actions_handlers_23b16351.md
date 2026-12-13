# battle_royale.notification.actions_handlers runtime API

- Module: battle_royale.notification.actions_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:13Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### battle_royale.notification.actions_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "NOTIFICATION_TYPE", 
    "NavigationDisabledActionHandler", 
    "ShowBRProgressionActionHandler", 
    "absolute_import", 
    "showProgressionView"
  ]
}

### battle_royale.notification.actions_handlers.NOTIFICATION_TYPE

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

### battle_royale.notification.actions_handlers.NavigationDisabledActionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### battle_royale.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.actions_handlers.NavigationDisabledActionHandler"
}

### battle_royale.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.actions_handlers.NavigationDisabledActionHandler"
}

### battle_royale.notification.actions_handlers.NavigationDisabledActionHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.actions_handlers.NavigationDisabledActionHandler"
}

### battle_royale.notification.actions_handlers.NavigationDisabledActionHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.actions_handlers.NavigationDisabledActionHandler"
}

### battle_royale.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.notification.actions_handlers.NavigationDisabledActionHandler"
}

### battle_royale.notification.actions_handlers.ShowBRProgressionActionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### battle_royale.notification.actions_handlers.ShowBRProgressionActionHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.actions_handlers.ShowBRProgressionActionHandler"
}

### battle_royale.notification.actions_handlers.ShowBRProgressionActionHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.actions_handlers.ShowBRProgressionActionHandler"
}

### battle_royale.notification.actions_handlers.ShowBRProgressionActionHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.actions_handlers.ShowBRProgressionActionHandler"
}

### battle_royale.notification.actions_handlers.showProgressionView

- Kind: function
- Signature: (activeTab=)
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

- battle_royale.notification.actions_handlers.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → battle_royale.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage (Runtime class dictionary)
- battle_royale.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → battle_royale.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate (Runtime class dictionary)
- battle_royale.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → battle_royale.notification.actions_handlers.NavigationDisabledActionHandler.doAction (Runtime class dictionary)
- battle_royale.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → battle_royale.notification.actions_handlers.NavigationDisabledActionHandler.handleAction (Runtime class dictionary)
- battle_royale.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_PROPERTY → battle_royale.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher (Runtime property descriptor)
- battle_royale.notification.actions_handlers.NavigationDisabledActionHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- battle_royale.notification.actions_handlers.ShowBRProgressionActionHandler — DECLARES_METHOD → battle_royale.notification.actions_handlers.ShowBRProgressionActionHandler.doAction (Runtime class dictionary)
- battle_royale.notification.actions_handlers.ShowBRProgressionActionHandler — DECLARES_METHOD → battle_royale.notification.actions_handlers.ShowBRProgressionActionHandler.getActions (Runtime class dictionary)
- battle_royale.notification.actions_handlers.ShowBRProgressionActionHandler — DECLARES_METHOD → battle_royale.notification.actions_handlers.ShowBRProgressionActionHandler.getNotType (Runtime class dictionary)
- battle_royale.notification.actions_handlers.ShowBRProgressionActionHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:13Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 11 relationships.
