# open_bundle.notification.decorators runtime API

- Module: open_bundle.notification.decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:07Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### open_bundle.notification.decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "GFNotificationTemplates", 
    "IOpenBundleController", 
    "MessageDecorator", 
    "NOTIFICATION_BUTTON_STATE", 
    "NOTIFICATION_TYPE", 
    "NotificationGroup", 
    "NotificationGuiSettings", 
    "OpenBundleReminderDecorator", 
    "OpenBundleStartDecorator", 
    "absolute_import", 
    "dependency", 
    "g_settings"
  ]
}

### open_bundle.notification.decorators.GFNotificationTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "SPECIAL_REWARDS_NOTIFICATION", 
    "START_NOTIFICATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### open_bundle.notification.decorators.IOpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.notification.decorators.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

### open_bundle.notification.decorators.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

### open_bundle.notification.decorators.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

### open_bundle.notification.decorators.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

### open_bundle.notification.decorators.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

### open_bundle.notification.decorators.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

### open_bundle.notification.decorators.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

### open_bundle.notification.decorators.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

### open_bundle.notification.decorators.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

### open_bundle.notification.decorators.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

### open_bundle.notification.decorators.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

### open_bundle.notification.decorators.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

### open_bundle.notification.decorators.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

### open_bundle.notification.decorators.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

### open_bundle.notification.decorators.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.IOpenBundleController"
}

### open_bundle.notification.decorators.MessageDecorator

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

### open_bundle.notification.decorators.MessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.MessageDecorator"
}

### open_bundle.notification.decorators.MessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.MessageDecorator"
}

### open_bundle.notification.decorators.MessageDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.MessageDecorator"
}

### open_bundle.notification.decorators.MessageDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.MessageDecorator"
}

### open_bundle.notification.decorators.MessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.MessageDecorator"
}

### open_bundle.notification.decorators.MessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.MessageDecorator"
}

### open_bundle.notification.decorators.NOTIFICATION_BUTTON_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "ENABLED", 
    "HIDDEN", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.notification.decorators.NOTIFICATION_TYPE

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

### open_bundle.notification.decorators.NotificationGroup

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

### open_bundle.notification.decorators.NotificationGuiSettings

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

### open_bundle.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.NotificationGuiSettings"
}

### open_bundle.notification.decorators.NotificationGuiSettings.getCustomEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.NotificationGuiSettings"
}

### open_bundle.notification.decorators.NotificationGuiSettings.setCustomEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.NotificationGuiSettings"
}

### open_bundle.notification.decorators.OpenBundleReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_OpenBundleReminderDecorator__ENTITY_ID", 
    "_OpenBundleReminderDecorator__makeEntity", 
    "_OpenBundleReminderDecorator__makeSettings", 
    "_OpenBundleReminderDecorator__openBundle", 
    "_OpenBundleReminderDecorator__update", 
    "_OpenBundleReminderDecorator__updateEntityButtons", 
    "_getEvents", 
    "_make", 
    "getSavedData"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeEntity

- Kind: method
- Signature: (self, message, savedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.OpenBundleReminderDecorator"
}

### open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.OpenBundleReminderDecorator"
}

### open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.OpenBundleReminderDecorator"
}

### open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.OpenBundleReminderDecorator"
}

### open_bundle.notification.decorators.OpenBundleReminderDecorator._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.OpenBundleReminderDecorator"
}

### open_bundle.notification.decorators.OpenBundleReminderDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.OpenBundleReminderDecorator"
}

### open_bundle.notification.decorators.OpenBundleReminderDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.OpenBundleReminderDecorator"
}

### open_bundle.notification.decorators.OpenBundleStartDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OpenBundleStartDecorator__makeEntity", 
    "_OpenBundleStartDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### open_bundle.notification.decorators.OpenBundleStartDecorator._OpenBundleStartDecorator__makeEntity

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.OpenBundleStartDecorator"
}

### open_bundle.notification.decorators.OpenBundleStartDecorator._OpenBundleStartDecorator__makeSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.OpenBundleStartDecorator"
}

### open_bundle.notification.decorators.OpenBundleStartDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.OpenBundleStartDecorator"
}

### open_bundle.notification.decorators.OpenBundleStartDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.decorators.OpenBundleStartDecorator"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- open_bundle.notification.decorators.GFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.notification.decorators.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.decorators.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.decorators.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.decorators.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.decorators.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.decorators.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.decorators.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.decorators.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.decorators.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.decorators.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.decorators.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.decorators.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.decorators.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.decorators.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.notification.decorators.IOpenBundleController — DECLARES_PROPERTY → open_bundle.notification.decorators.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.notification.decorators.IOpenBundleController — DECLARES_PROPERTY → open_bundle.notification.decorators.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.notification.decorators.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.notification.decorators.MessageDecorator — DECLARES_METHOD → open_bundle.notification.decorators.MessageDecorator._make (Runtime class dictionary)
- open_bundle.notification.decorators.MessageDecorator — DECLARES_METHOD → open_bundle.notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- open_bundle.notification.decorators.MessageDecorator — DECLARES_METHOD → open_bundle.notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- open_bundle.notification.decorators.MessageDecorator — DECLARES_METHOD → open_bundle.notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- open_bundle.notification.decorators.MessageDecorator — DECLARES_METHOD → open_bundle.notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- open_bundle.notification.decorators.MessageDecorator — DECLARES_METHOD → open_bundle.notification.decorators.MessageDecorator.update (Runtime class dictionary)
- open_bundle.notification.decorators.MessageDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- open_bundle.notification.decorators.NOTIFICATION_BUTTON_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.notification.decorators.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.notification.decorators.NotificationGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.notification.decorators.NotificationGuiSettings — DECLARES_METHOD → open_bundle.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate (Runtime class dictionary)
- open_bundle.notification.decorators.NotificationGuiSettings — DECLARES_METHOD → open_bundle.notification.decorators.NotificationGuiSettings.getCustomEvent (Runtime class dictionary)
- open_bundle.notification.decorators.NotificationGuiSettings — DECLARES_METHOD → open_bundle.notification.decorators.NotificationGuiSettings.setCustomEvent (Runtime class dictionary)
- open_bundle.notification.decorators.NotificationGuiSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.notification.decorators.OpenBundleReminderDecorator — DECLARES_METHOD → open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeEntity (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleReminderDecorator — DECLARES_METHOD → open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeSettings (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleReminderDecorator — DECLARES_METHOD → open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__update (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleReminderDecorator — DECLARES_METHOD → open_bundle.notification.decorators.OpenBundleReminderDecorator._OpenBundleReminderDecorator__updateEntityButtons (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleReminderDecorator — DECLARES_METHOD → open_bundle.notification.decorators.OpenBundleReminderDecorator._getEvents (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleReminderDecorator — DECLARES_METHOD → open_bundle.notification.decorators.OpenBundleReminderDecorator._make (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleReminderDecorator — DECLARES_METHOD → open_bundle.notification.decorators.OpenBundleReminderDecorator.getSavedData (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleReminderDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- open_bundle.notification.decorators.OpenBundleStartDecorator — DECLARES_METHOD → open_bundle.notification.decorators.OpenBundleStartDecorator._OpenBundleStartDecorator__makeEntity (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleStartDecorator — DECLARES_METHOD → open_bundle.notification.decorators.OpenBundleStartDecorator._OpenBundleStartDecorator__makeSettings (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleStartDecorator — DECLARES_METHOD → open_bundle.notification.decorators.OpenBundleStartDecorator.getGroup (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleStartDecorator — DECLARES_METHOD → open_bundle.notification.decorators.OpenBundleStartDecorator.getType (Runtime class dictionary)
- open_bundle.notification.decorators.OpenBundleStartDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- open_bundle.notification.decorators — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:07Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 45 relationships.
