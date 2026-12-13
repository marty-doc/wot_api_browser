# messenger.proto.bw.ServiceChannelManager runtime API

- Module: messenger.proto.bw.ServiceChannelManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:22Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### messenger.proto.bw.ServiceChannelManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "CHAT_ACTIONS", 
    "ChatActionsListener", 
    "IS_DEVELOPMENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "MESSENGER_SCOPE", 
    "SCH_CLIENT_MSG_TYPE", 
    "SCH_MSGS_MAX_LENGTH", 
    "SequenceIDGenerator", 
    "ServiceChannelManager", 
    "ServiceChannelMessage", 
    "absolute_import", 
    "adisp_process", 
    "collectMessengerClientFormatter", 
    "collectMessengerServerFormatter", 
    "deque", 
    "g_messengerEvents", 
    "getCache", 
    "initRegistrationFormatters"
  ]
}

### messenger.proto.bw.ServiceChannelManager.ChatActionsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addListener", 
    "handleChatActionFailureEvent", 
    "removeAllListeners", 
    "removeListener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.ServiceChannelManager.ChatActionsListener.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ChatActionsListener"
}

### messenger.proto.bw.ServiceChannelManager.ChatActionsListener.handleChatActionFailureEvent

- Kind: method
- Signature: (self, actionResponse, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ChatActionsListener"
}

### messenger.proto.bw.ServiceChannelManager.ChatActionsListener.removeAllListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ChatActionsListener"
}

### messenger.proto.bw.ServiceChannelManager.ChatActionsListener.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ChatActionsListener"
}

### messenger.proto.bw.ServiceChannelManager.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### messenger.proto.bw.ServiceChannelManager.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw.ServiceChannelManager.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw.ServiceChannelManager.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw.ServiceChannelManager.MESSENGER_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.ServiceChannelManager.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.ServiceChannelManager.SCH_MSGS_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator"
}

### messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator"
}

### messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator"
}

### messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator"
}

### messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ServiceChannelManager__addClientMessage", 
    "_ServiceChannelManager__addServerMessage", 
    "_handleUnreadMessage", 
    "addListeners", 
    "clear", 
    "getMessage", 
    "getReadMessages", 
    "getUnreadCount", 
    "handleUnreadMessages", 
    "onReceivePersonalSysMessage", 
    "onReceiveSysMessage", 
    "pushClientMessage", 
    "pushClientSysMessage", 
    "requestLastServiceMessages", 
    "resetUnreadCount", 
    "switch"
  ], 
  "bases": [
    "messenger.proto.bw.ChatActionsListener.ChatActionsListener"
  ]
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager._ServiceChannelManager__addClientMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager._ServiceChannelManager__addServerMessage

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager._handleUnreadMessage

- Kind: method
- Signature: (self, isServerMsg, clientID, formatted, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.getMessage

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.getReadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.getUnreadCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.handleUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.onReceivePersonalSysMessage

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.onReceiveSysMessage

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.pushClientMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.pushClientSysMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.requestLastServiceMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.resetUnreadCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "fromChatAction", 
    "isHighImportance"
  ], 
  "bases": [
    "messenger.proto.bw.wrappers._ServiceChannelData"
  ]
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage.fromChatAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage"
}

### messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage.isHighImportance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage"
}

### messenger.proto.bw.ServiceChannelManager.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw.ServiceChannelManager.collectMessengerClientFormatter

- Kind: function
- Signature: (msgType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw.ServiceChannelManager.collectMessengerServerFormatter

- Kind: function
- Signature: (msgType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw.ServiceChannelManager.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.ServiceChannelManager.getCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw.ServiceChannelManager.initRegistrationFormatters

- Kind: function
- Signature: ()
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

- messenger.proto.bw.ServiceChannelManager.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ChatActionsListener.addListener (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ChatActionsListener.handleChatActionFailureEvent (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ChatActionsListener.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ChatActionsListener.removeListener (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ChatActionsListener — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager.MESSENGER_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager.SCH_CLIENT_MSG_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.clear (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.max (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.next (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator — DECLARES_PROPERTY → messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator — DECLARES_PROPERTY → messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager._ServiceChannelManager__addClientMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager._ServiceChannelManager__addServerMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager._handleUnreadMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.addListeners (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.clear (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.getMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.getReadMessages (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.getUnreadCount (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.handleUnreadMessages (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.onReceivePersonalSysMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.onReceiveSysMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.pushClientMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.pushClientSysMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.requestLastServiceMessages (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.resetUnreadCount (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.switch (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager — INHERITS → messenger.proto.bw.ChatActionsListener.ChatActionsListener (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage — DECLARES_METHOD → messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage.fromChatAction (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage — DECLARES_PROPERTY → messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage.isHighImportance (Runtime property descriptor)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage — INHERITS → messenger.proto.bw.wrappers._ServiceChannelData (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:22Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 35 relationships.
