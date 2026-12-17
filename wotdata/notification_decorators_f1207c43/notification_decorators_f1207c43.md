# notification.decorators runtime API

- Module: notification.decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:34Z
- Symbols: 744
- Resources: 0

## Runtime symbols

### notification.decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 119, 
  "attribute_names": [
    "BattleMattersReminderDecorator", 
    "BattlePassLockButtonDecorator", 
    "BattlePassSwitchChapterReminderDecorator", 
    "BigWorld", 
    "C11nMessageDecorator", 
    "C11nProgressiveItemDecorator", 
    "C2DProgressionStyleDecorator", 
    "CLAN_APPLICATION_STATES", 
    "CLAN_INVITE_STATES", 
    "ChallengesReminderDecorator", 
    "ChallengesStartDecorator", 
    "ClanAppActionDecorator", 
    "ClanAppActionHtmlTextFormatter", 
    "ClanAppsDecorator", 
    "ClanInvitesActionDecorator", 
    "ClanInvitesDecorator", 
    "ClanMultiNotificationsHtmlTextFormatter", 
    "ClanSingleAppDecorator", 
    "ClanSingleInviteDecorator", 
    "ClanSingleNotificationHtmlTextFormatter", 
    "CollectionCustomMessageDecorator", 
    "CollectionsLockButtonDecorator", 
    "CustomizationType", 
    "DEFAULT_HANGAR_SCENE", 
    "EVENT_BUS_SCOPE", 
    "EmailConfirmationReminderMessageDecorator", 
    "EventsHandler", 
    "ExchangeRateDiscountDecorator", 
    "FreeXPVehicleObtainedDecorator", 
    "FriendshipRequestDecorator", 
    "GUI_ITEM_TYPE", 
    "HangarSpacesSwitcherEvent", 
    "IAppLoader", 
    "IBattleMattersController", 
    "IBattlePassController", 
    "IChallengesController", 
    "ICollectionsSystemController", 
    "IGuiLoader", 
    "IHangarSpaceSwitchController", 
    "IItemsCache", 
    "ILobbyContext", 
    "ILootBoxSystemController", 
    "IMapboxController", 
    "INVITES", 
    "IPetSystemController", 
    "IWebController", 
    "IntegratedAuctionDecorator", 
    "IntegratedAuctionStageFinishDecorator", 
    "IntegratedAuctionStageStartDecorator", 
    "LOG_ERROR", 
    "LockButtonMessageDecorator", 
    "LootBoxSystemDecorator", 
    "LowPriorityDecorator", 
    "MapboxButtonDecorator", 
    "MessageDecorator", 
    "MissingEventsDecorator", 
    "NOTIFICATION_BUTTON_STATE", 
    "NOTIFICATION_TYPE", 
    "NotificationGroup", 
    "NotificationGuiSettings", 
    "NotificationPriorityLevel", 
    "PM3QuestDecorator", 
    "PM4QuestDecorator", 
    "PM_BRANCH", 
    "PM_SWITCHES", 
    "POP_UP_CRITERIA", 
    "PROTO_TYPE", 
    "PetSystemDecorator", 
    "PostProgressionDecorator", 
    "PrbInviteDecorator", 
    "PrestigeFirstEntryDecorator", 
    "PrestigeLvlUpDecorator", 
    "ProgressiveRewardDecorator", 
    "R", 
    "RecruitReminderMessageDecorator", 
    "SearchCriteria", 
    "SeniorityAwardsDecorator", 
    "VIEW_ALIAS", 
    "VehSkillTreePerkAvailableDecorator", 
    "ViewEventType", 
    "WGNCPopUpDecorator", 
    "WGNC_DEFAULT_ICON", 
    "WGNC_POP_UP_BUTTON_WIDTH", 
    "WinbackSelectableRewardReminderDecorator", 
    "WindowLayer", 
    "XMPP_ITEM_TYPE", 
    "_ClanBaseDecorator", 
    "_ClanDecorator", 
    "_ClanMultiDecorator", 
    "_ClanSingleDecorator", 
    "_ClassBaseActionDecorator", 
    "_ICONS_FIELDS", 
    "_NotificationDecorator", 
    "_getClanName", 
    "_makeShowTime", 
    "absolute_import", 
    "backport", 
    "collectC11nMessageLockAliases", 
    "collectCustomizationHangarDecorator", 
    "dependency", 
    "first", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_playerEvents", 
    "g_settings", 
    "getNewRecruitsCounter", 
    "getPMAdvancedOperationAndQuest", 
    "getPrbInviteHtmlFormatter", 
    "isVehicleCanBeCustomized", 
    "makeFriendshipRequestText", 
    "makeIntCompactDescrByID", 
    "makePathToIcon", 
    "makeTooltip", 
    "pet_constants", 
    "prbInvitesProperty", 
    "proto_getter", 
    "time_utils", 
    "typing"
  ]
}

### notification.decorators.BattleMattersReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_BattleMattersReminderDecorator__battleMattersController", 
    "_BattleMattersReminderDecorator__onStateChanged", 
    "_BattleMattersReminderDecorator__update", 
    "_BattleMattersReminderDecorator__updateEntityButtons", 
    "_getButtonState", 
    "_getEvents", 
    "_make", 
    "_subscribe", 
    "_unsubscribe", 
    "clear", 
    "decrementCounterOnHidden", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.BattleMattersReminderDecorator._BattleMattersReminderDecorator__onStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattleMattersReminderDecorator._BattleMattersReminderDecorator__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattleMattersReminderDecorator._BattleMattersReminderDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattleMattersReminderDecorator._getButtonState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattleMattersReminderDecorator._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattleMattersReminderDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator", 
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
    "first_line": 1528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattleMattersReminderDecorator._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattleMattersReminderDecorator._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattleMattersReminderDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattleMattersReminderDecorator.decrementCounterOnHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattleMattersReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattleMattersReminderDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattleMattersReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattleMattersReminderDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattleMattersReminderDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattleMattersReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattlePassLockButtonDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattlePassLockButtonDecorator__battlePassController", 
    "_BattlePassLockButtonDecorator__update", 
    "_BattlePassLockButtonDecorator__updateEntityButtons", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.BattlePassLockButtonDecorator._BattlePassLockButtonDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattlePassLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1219, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.decorators.BattlePassLockButtonDecorator._BattlePassLockButtonDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattlePassLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattlePassLockButtonDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattlePassLockButtonDecorator", 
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
    "first_line": 1194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattlePassLockButtonDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattlePassLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattlePassSwitchChapterReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattlePassSwitchChapterReminderDecorator__makeEntity", 
    "_BattlePassSwitchChapterReminderDecorator__makeSettings", 
    "getGroup", 
    "getType", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.BattlePassSwitchChapterReminderDecorator._BattlePassSwitchChapterReminderDecorator__makeEntity

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattlePassSwitchChapterReminderDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattlePassSwitchChapterReminderDecorator._BattlePassSwitchChapterReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattlePassSwitchChapterReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattlePassSwitchChapterReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattlePassSwitchChapterReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattlePassSwitchChapterReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattlePassSwitchChapterReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.BattlePassSwitchChapterReminderDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.BattlePassSwitchChapterReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.C11nMessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_changeHangarSpace", 
    "_getIsLocked", 
    "_getLockAliases", 
    "_getVehicle", 
    "_onDequeued", 
    "_updateButtons", 
    "clear", 
    "itemsCache"
  ], 
  "bases": [
    "notification.decorators.LockButtonMessageDecorator"
  ]
}

### notification.decorators.C11nMessageDecorator._changeHangarSpace

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.C11nMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.decorators.C11nMessageDecorator._getIsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.C11nMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.C11nMessageDecorator._getLockAliases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.C11nMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.C11nMessageDecorator._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.C11nMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.C11nMessageDecorator._onDequeued

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.C11nMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.C11nMessageDecorator._updateButtons

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.C11nMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.decorators.C11nMessageDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.C11nMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.C11nProgressiveItemDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_C11nProgressiveItemDecorator__setTooltip", 
    "_updateButtonsState", 
    "lockedButtonTooltip"
  ], 
  "bases": [
    "notification.decorators.C11nMessageDecorator"
  ]
}

### notification.decorators.C11nProgressiveItemDecorator._C11nProgressiveItemDecorator__setTooltip

- Kind: method
- Signature: (self, isLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.C11nProgressiveItemDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLocked"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.C11nProgressiveItemDecorator._updateButtonsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.C11nProgressiveItemDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lock"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.C2DProgressionStyleDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getIsLocked", 
    "_getVehicle", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.C11nMessageDecorator"
  ]
}

### notification.decorators.C2DProgressionStyleDecorator._getIsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.C2DProgressionStyleDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.C2DProgressionStyleDecorator._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.C2DProgressionStyleDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.C2DProgressionStyleDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.C2DProgressionStyleDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.CLAN_APPLICATION_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ACCEPTED", 
    "ACTIVE", 
    "ALL", 
    "DECLINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### notification.decorators.CLAN_INVITE_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACCEPTED", 
    "ACTIVE", 
    "ALL", 
    "DECLINED", 
    "DECLINED_RESENT", 
    "DELETED", 
    "ERROR", 
    "EXPIRED", 
    "EXPIRED_RESENT", 
    "PROCESSED", 
    "isActive"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### notification.decorators.CLAN_INVITE_STATES.isActive

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.CLAN_INVITE_STATES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/settings.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ChallengesReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ENTITY_ID", 
    "_ChallengesReminderDecorator__challenges", 
    "_ChallengesReminderDecorator__makeEntity", 
    "_ChallengesReminderDecorator__makeSettings", 
    "_ChallengesReminderDecorator__update", 
    "_ChallengesReminderDecorator__updateEntityButtons", 
    "_getEvents", 
    "_make", 
    "getSavedData", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.ChallengesReminderDecorator._ChallengesReminderDecorator__makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ChallengesReminderDecorator._ChallengesReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ChallengesReminderDecorator._ChallengesReminderDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1861, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.decorators.ChallengesReminderDecorator._ChallengesReminderDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ChallengesReminderDecorator._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ChallengesReminderDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesReminderDecorator", 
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
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ChallengesReminderDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ChallengesReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ChallengesStartDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ChallengesStartDecorator__challenges", 
    "_ChallengesStartDecorator__updateEntityButtons", 
    "_getButtonState", 
    "_make", 
    "decrementCounterOnHidden", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.ChallengesStartDecorator._ChallengesStartDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ChallengesStartDecorator._getButtonState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ChallengesStartDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesStartDecorator", 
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
    "first_line": 1795, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ChallengesStartDecorator.decrementCounterOnHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ChallengesStartDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ChallengesStartDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ChallengesStartDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ChallengesStartDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ChallengesStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanAppActionDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getName", 
    "getType"
  ], 
  "bases": [
    "notification.decorators._ClassBaseActionDecorator"
  ]
}

### notification.decorators.ClanAppActionDecorator._getName

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanAppActionDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanAppActionDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanAppActionDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanAppActionHtmlTextFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getComment", 
    "getText", 
    "getTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.decorators.ClanAppActionHtmlTextFormatter.getComment

- Kind: method
- Signature: (self, clanName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanAppActionHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/formatters.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanAppActionHtmlTextFormatter.getText

- Kind: method
- Signature: (self, clanName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanAppActionHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/formatters.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanAppActionHtmlTextFormatter.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanAppActionHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/formatters.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanAppsDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getFormatter", 
    "_getTemplateId", 
    "getType"
  ], 
  "bases": [
    "notification.decorators._ClanMultiDecorator"
  ]
}

### notification.decorators.ClanAppsDecorator._getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanAppsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanAppsDecorator._getTemplateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanAppsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanAppsDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanAppsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanInvitesActionDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getName", 
    "getType", 
    "setUserName", 
    "update"
  ], 
  "bases": [
    "notification.decorators._ClassBaseActionDecorator"
  ]
}

### notification.decorators.ClanInvitesActionDecorator._getName

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanInvitesActionDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanInvitesActionDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanInvitesActionDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanInvitesActionDecorator.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanInvitesActionDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1070, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanInvitesActionDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanInvitesActionDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanInvitesDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getFormatter", 
    "_getTemplateId", 
    "getType"
  ], 
  "bases": [
    "notification.decorators._ClanMultiDecorator"
  ]
}

### notification.decorators.ClanInvitesDecorator._getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanInvitesDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanInvitesDecorator._getTemplateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanInvitesDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanInvitesDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanInvitesDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanMultiNotificationsHtmlTextFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getComment", 
    "getTitle"
  ], 
  "bases": [
    "gui.clans.formatters._BaseClanAppHtmlTextFormatter"
  ]
}

### notification.decorators.ClanMultiNotificationsHtmlTextFormatter.getComment

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanMultiNotificationsHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/formatters.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanMultiNotificationsHtmlTextFormatter.getTitle

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanMultiNotificationsHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/formatters.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleAppDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getButtonsStates", 
    "_getDefState", 
    "_getFormatter", 
    "_getTemplateId", 
    "_getText", 
    "getAccountID", 
    "getApplicationID", 
    "getType", 
    "getUserName", 
    "setClanEnterCooldown", 
    "setUserName"
  ], 
  "bases": [
    "notification.decorators._ClanSingleDecorator"
  ]
}

### notification.decorators.ClanSingleAppDecorator._getButtonsStates

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleAppDecorator._getDefState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleAppDecorator._getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleAppDecorator._getTemplateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleAppDecorator._getText

- Kind: method
- Signature: (self, formatter, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "formatter", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleAppDecorator.getAccountID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleAppDecorator.getApplicationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleAppDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleAppDecorator.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleAppDecorator.setClanEnterCooldown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleAppDecorator.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleAppDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleInviteDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ClanSingleInviteDecorator__isInClanEnterCooldown", 
    "_getButtonsStates", 
    "_getDefState", 
    "_getFormatter", 
    "_getTemplateId", 
    "_getText", 
    "getClanAbbrev", 
    "getClanID", 
    "getInviteID", 
    "getType"
  ], 
  "bases": [
    "notification.decorators._ClanSingleDecorator"
  ]
}

### notification.decorators.ClanSingleInviteDecorator._ClanSingleInviteDecorator__isInClanEnterCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 987, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleInviteDecorator._getButtonsStates

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleInviteDecorator._getDefState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 956, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleInviteDecorator._getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 959, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleInviteDecorator._getTemplateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleInviteDecorator._getText

- Kind: method
- Signature: (self, formatter, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "formatter", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleInviteDecorator.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleInviteDecorator.getClanID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleInviteDecorator.getInviteID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 941, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleInviteDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleNotificationHtmlTextFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getStateText", 
    "getComment", 
    "getText", 
    "getTitle"
  ], 
  "bases": [
    "gui.clans.formatters._BaseClanAppHtmlTextFormatter"
  ]
}

### notification.decorators.ClanSingleNotificationHtmlTextFormatter._getStateText

- Kind: method
- Signature: (self, state, isWarning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleNotificationHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isWarning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/formatters.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleNotificationHtmlTextFormatter.getComment

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleNotificationHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/formatters.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleNotificationHtmlTextFormatter.getText

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleNotificationHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/formatters.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ClanSingleNotificationHtmlTextFormatter.getTitle

- Kind: method
- Signature: (self, uName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ClanSingleNotificationHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/formatters.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.CollectionCustomMessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_CollectionCustomMessageDecorator__makeEntity", 
    "_CollectionCustomMessageDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.CollectionsLockButtonDecorator"
  ]
}

### notification.decorators.CollectionCustomMessageDecorator._CollectionCustomMessageDecorator__makeEntity

- Kind: method
- Signature: (self, message, messageType, savedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.CollectionCustomMessageDecorator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "message", 
      "messageType", 
      "savedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.CollectionCustomMessageDecorator._CollectionCustomMessageDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.CollectionCustomMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.CollectionCustomMessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.CollectionCustomMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.CollectionCustomMessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.CollectionCustomMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.CollectionsLockButtonDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CollectionsLockButtonDecorator__collectionsSystem", 
    "_CollectionsLockButtonDecorator__update", 
    "_CollectionsLockButtonDecorator__updateEntityButtons", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.CollectionsLockButtonDecorator._CollectionsLockButtonDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.CollectionsLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1418, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.decorators.CollectionsLockButtonDecorator._CollectionsLockButtonDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.CollectionsLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.CollectionsLockButtonDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.CollectionsLockButtonDecorator", 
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
    "first_line": 1403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.CollectionsLockButtonDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.CollectionsLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.CustomizationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.decorators.DEFAULT_HANGAR_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.decorators.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.decorators.EmailConfirmationReminderMessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getGroup", 
    "getType", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.EmailConfirmationReminderMessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.EmailConfirmationReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.EmailConfirmationReminderMessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.EmailConfirmationReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.EmailConfirmationReminderMessageDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.EmailConfirmationReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.decorators.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ExchangeRateDiscountDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.ExchangeRateDiscountDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ExchangeRateDiscountDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ExchangeRateDiscountDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ExchangeRateDiscountDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ExchangeRateDiscountDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ExchangeRateDiscountDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ExchangeRateDiscountDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ExchangeRateDiscountDecorator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ExchangeRateDiscountDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ExchangeRateDiscountDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.FreeXPVehicleObtainedDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_FreeXPVehicleObtainedDecorator__lobbyContext", 
    "_FreeXPVehicleObtainedDecorator__update", 
    "_FreeXPVehicleObtainedDecorator__updateEntityButtons", 
    "_getEvents", 
    "_make", 
    "getGroup", 
    "getSavedData", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.FreeXPVehicleObtainedDecorator._FreeXPVehicleObtainedDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.FreeXPVehicleObtainedDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1907, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.decorators.FreeXPVehicleObtainedDecorator._FreeXPVehicleObtainedDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.FreeXPVehicleObtainedDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.FreeXPVehicleObtainedDecorator._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.FreeXPVehicleObtainedDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.FreeXPVehicleObtainedDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.FreeXPVehicleObtainedDecorator", 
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
    "first_line": 1895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.FreeXPVehicleObtainedDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.FreeXPVehicleObtainedDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.FreeXPVehicleObtainedDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.FreeXPVehicleObtainedDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.FreeXPVehicleObtainedDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.FreeXPVehicleObtainedDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.FriendshipRequestDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_make", 
    "_receivedAt", 
    "getGroup", 
    "getOrder", 
    "getType", 
    "proto", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### notification.decorators.FriendshipRequestDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.FriendshipRequestDecorator", 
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
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.FriendshipRequestDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.FriendshipRequestDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.FriendshipRequestDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.FriendshipRequestDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.FriendshipRequestDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.FriendshipRequestDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.FriendshipRequestDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.FriendshipRequestDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### notification.decorators.HangarSpacesSwitcherEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "SWITCH_TO_HANGAR_SPACE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### notification.decorators.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.decorators.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.decorators.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IBattleMattersController"
}

### notification.decorators.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattleMattersController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questsData", 
      "clientCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.decorators.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc", 
      "needPlacesWithoutPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "29", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "level", 
      "awardType", 
      "needSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "awardType", 
      "chapterId", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterId", 
      "awardType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanGroupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isWaiting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.decorators.IChallengesController.activateChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.activeChallengeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IChallengesController"
}

### notification.decorators.IChallengesController.availableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.challengesAvailableForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.getChallenge

- Kind: method
- Signature: (self, challengeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.getChallengeProgress

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.getNearestChallengeFinishTime

- Kind: method
- Signature: (self, challenges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenges"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.getSoonEndingChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.getSoonEndingChallengesForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.getSortedChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.getTimeToNearestChallengeEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.getTimeToUpdateAvailableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.isChallengeCompleted

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IChallengesController"
}

### notification.decorators.IChallengesController.isEnoughMoneyForRestart

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.iterChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.restartChallenge

- Kind: method
- Signature: (self, challengeID, isFree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "challengeID", 
      "isFree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.surrenderChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IChallengesController.systemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IChallengesController"
}

### notification.decorators.ICollectionsSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.decorators.ICollectionsSystemController.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.ICollectionsSystemController"
}

### notification.decorators.ICollectionsSystemController.getCollection

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reverseSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "requiredCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.decorators.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IGuiLoader"
}

### notification.decorators.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IGuiLoader"
}

### notification.decorators.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IGuiLoader"
}

### notification.decorators.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IGuiLoader"
}

### notification.decorators.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IGuiLoader"
}

### notification.decorators.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IGuiLoader"
}

### notification.decorators.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IGuiLoader"
}

### notification.decorators.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IGuiLoader"
}

### notification.decorators.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IGuiLoader"
}

### notification.decorators.IHangarSpaceSwitchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.decorators.IHangarSpaceSwitchController.hangarSpaceUpdate

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IHangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### notification.decorators.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IItemsCache"
}

### notification.decorators.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IItemsCache"
}

### notification.decorators.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IItemsCache"
}

### notification.decorators.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.decorators.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.ILobbyContext"
}

### notification.decorators.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.ILobbyContext"
}

### notification.decorators.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.decorators.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

### notification.decorators.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "setting"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "box"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

### notification.decorators.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.ILootBoxSystemController"
}

### notification.decorators.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventName", 
      "setting", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### notification.decorators.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "surveyData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "numBattles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IMapboxController"
}

### notification.decorators.INVITES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 150, 
  "attribute_names": [
    "CLANS_STATE_APP_ACCEPTED", 
    "CLANS_STATE_APP_DECLINED", 
    "CLANS_STATE_APP_ERROR_INCLANENTERCOOLDOWN", 
    "CLANS_STATE_INVITE_ACCEPTED", 
    "CLANS_STATE_INVITE_DECLINED", 
    "CLANS_STATE_INVITE_ERROR_INCLANENTERCOOLDOWN", 
    "CLAN_APPLICATIONS_BUTTONS_DETAILS", 
    "CLAN_APPLICATIONS_COMMENT", 
    "CLAN_APPLICATIONS_TITLE", 
    "CLAN_APPLICATION_COMMENT", 
    "CLAN_APPLICATION_TITLE", 
    "CLAN_INVITE_COMMENT", 
    "CLAN_INVITE_TITLE", 
    "CLAN_PERSONAL_INVITES_BUTTONS_DETAILS", 
    "CLAN_PERSONAL_INVITES_TITLE", 
    "ERRORS_CREATIONNOTALLOWED", 
    "ERRORS_INVALID", 
    "ERRORS_INVITENOTSUPPORTED", 
    "ERRORS_RECEIVERIGNORESENDER", 
    "ERRORS_SELFINVITE", 
    "ERRORS_UNKNOWNUSER", 
    "ERRORS_USEROFFLINE", 
    "ERRORS_VEHICLEBROKENORLOCKED", 
    "FRIENDSHIP_NOTE_APPROVED", 
    "FRIENDSHIP_NOTE_CANCELED", 
    "FRIENDSHIP_NOTE_MAXROSTER", 
    "FRIENDSHIP_NOTE_NOTCONNECTED", 
    "FRIENDSHIP_NOTE_PROCESS", 
    "FRIENDSHIP_REQUEST_TEXT", 
    "GUI_BUTTONS_ACCEPT", 
    "GUI_BUTTONS_CANCEL", 
    "GUI_BUTTONS_REJECT", 
    "GUI_BUTTONS_SEND", 
    "GUI_LABELS_ADDITIONALTEXT", 
    "GUI_LABELS_INVITETEXT", 
    "GUI_LABELS_RECEIVER", 
    "GUI_TITLES_BARTER", 
    "GUI_TITLES_CLAN", 
    "GUI_TITLES_INVITE", 
    "GUI_TITLES_RECEIVEDINVITES", 
    "INVITES_COMMENT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PERMANENTLY_QUEUE_WINBACK", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_BATTLE_ROYALE", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_BATTLE_ROYALE_TOURNAMENT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_CLAN", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_COMP7", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_COMP7_LIGHT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_EPIC", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_EPIC_TRAINING", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_EVENT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_E_SPORT_COMMON", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_FALLOUT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_FORT_BATTLE", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_FORT_COMMON", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_MAPBOX", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_RTS_TRAINING", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_SORTIE", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_SQUAD", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_STRONGHOLD", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_TOURNAMENT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_TRAINING", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_TRAINING_COMP7", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_PREBATTLE_UNIT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_BATTLE_ROYALE", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_BATTLE_ROYALE_TOURNAMENT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_COMP7", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_COMP7_LIGHT", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_EPIC", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_EVENT_BATTLES", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_MAPBOX", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_MAPS_TRAINING", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_RANDOMS", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_RANKED", 
    "INVITES_NOTE_CHANGE_AND_LEAVE_QUEUE_WINBACK", 
    "INVITES_NOTE_LEAVE_PERMANENTLY_QUEUE_WINBACK", 
    "INVITES_NOTE_LEAVE_PREBATTLE_BATTLE_ROYALE", 
    "INVITES_NOTE_LEAVE_PREBATTLE_BATTLE_ROYALE_TOURNAMENT", 
    "INVITES_NOTE_LEAVE_PREBATTLE_CLAN", 
    "INVITES_NOTE_LEAVE_PREBATTLE_COMP7", 
    "INVITES_NOTE_LEAVE_PREBATTLE_COMP7_LIGHT", 
    "INVITES_NOTE_LEAVE_PREBATTLE_EPIC", 
    "INVITES_NOTE_LEAVE_PREBATTLE_EPIC_TRAINING", 
    "INVITES_NOTE_LEAVE_PREBATTLE_EVENT", 
    "INVITES_NOTE_LEAVE_PREBATTLE_E_SPORT_COMMON", 
    "INVITES_NOTE_LEAVE_PREBATTLE_FALLOUT", 
    "INVITES_NOTE_LEAVE_PREBATTLE_FORT_BATTLE", 
    "INVITES_NOTE_LEAVE_PREBATTLE_FORT_COMMON", 
    "INVITES_NOTE_LEAVE_PREBATTLE_MAPBOX", 
    "INVITES_NOTE_LEAVE_PREBATTLE_RTS_TRAINING", 
    "INVITES_NOTE_LEAVE_PREBATTLE_SORTIE", 
    "INVITES_NOTE_LEAVE_PREBATTLE_SQUAD", 
    "INVITES_NOTE_LEAVE_PREBATTLE_STRONGHOLD", 
    "INVITES_NOTE_LEAVE_PREBATTLE_TOURNAMENT", 
    "INVITES_NOTE_LEAVE_PREBATTLE_TRAINING", 
    "INVITES_NOTE_LEAVE_PREBATTLE_TRAINING_COMP7", 
    "INVITES_NOTE_LEAVE_PREBATTLE_UNIT", 
    "INVITES_NOTE_LEAVE_QUEUE_BATTLE_ROYALE", 
    "INVITES_NOTE_LEAVE_QUEUE_BATTLE_ROYALE_TOURNAMENT", 
    "INVITES_NOTE_LEAVE_QUEUE_COMP7", 
    "INVITES_NOTE_LEAVE_QUEUE_COMP7_LIGHT", 
    "INVITES_NOTE_LEAVE_QUEUE_EPIC", 
    "INVITES_NOTE_LEAVE_QUEUE_EVENT_BATTLES", 
    "INVITES_NOTE_LEAVE_QUEUE_MAPBOX", 
    "INVITES_NOTE_LEAVE_QUEUE_MAPS_TRAINING", 
    "INVITES_NOTE_LEAVE_QUEUE_RANDOMS", 
    "INVITES_NOTE_LEAVE_QUEUE_RANKED", 
    "INVITES_NOTE_LEAVE_QUEUE_WINBACK", 
    "INVITES_NOTE_SERVERSELECTIONISREMEMBERED", 
    "INVITES_NOTE_SERVER_CHANGE", 
    "INVITES_PREBATTLE_ACCEPTNOTALLOWED_OTHERPERIPHERY", 
    "INVITES_PREBATTLE_ACCEPTNOTALLOWED_UNDEFINEDPERIPHERY", 
    "INVITES_PREBATTLE_ALREADYJOINED_BATTLE_ROYALE", 
    "INVITES_PREBATTLE_ALREADYJOINED_CLAN", 
    "INVITES_PREBATTLE_ALREADYJOINED_EPIC_TRAINING", 
    "INVITES_PREBATTLE_ALREADYJOINED_FALLOUT", 
    "INVITES_PREBATTLE_ALREADYJOINED_MAPBOX", 
    "INVITES_PREBATTLE_ALREADYJOINED_SORTIE", 
    "INVITES_PREBATTLE_ALREADYJOINED_SQUAD", 
    "INVITES_PREBATTLE_ALREADYJOINED_TOURNAMENT", 
    "INVITES_PREBATTLE_ALREADYJOINED_TRAINING", 
    "INVITES_PREBATTLE_ALREADYJOINED_TRAINING_COMP7", 
    "INVITES_PREBATTLE_ALREADYJOINED_UNIT", 
    "INVITES_STATE_ACCEPTED", 
    "INVITES_STATE_DECLINED", 
    "INVITES_STATE_ERROR", 
    "INVITES_STATE_EXPIRED", 
    "INVITES_STATE_REVOKED", 
    "INVITES_TEXT_BATTLE_ROYALE", 
    "INVITES_TEXT_COMP7", 
    "INVITES_TEXT_COMP7_LIGHT", 
    "INVITES_TEXT_CREATORNAME", 
    "INVITES_TEXT_EPIC", 
    "INVITES_TEXT_EPIC_TRAINING", 
    "INVITES_TEXT_EVENT", 
    "INVITES_TEXT_FALLOUT", 
    "INVITES_TEXT_FALLOUT_FALLOUT_CLASSIC", 
    "INVITES_TEXT_FALLOUT_FALLOUT_MULTITEAM", 
    "INVITES_TEXT_FORT_BATTLE", 
    "INVITES_TEXT_FORT_DEFENCE", 
    "INVITES_TEXT_FORT_DIRECTION", 
    "INVITES_TEXT_FORT_OFFENCE", 
    "INVITES_TEXT_MAPBOX", 
    "INVITES_TEXT_MAPS_TRAINING", 
    "INVITES_TEXT_SORTIE", 
    "INVITES_TEXT_SQUAD", 
    "INVITES_TEXT_STRONGHOLD", 
    "INVITES_TEXT_TRAINING", 
    "INVITES_TEXT_UNIT", 
    "INVITES_WARNING_ANONYMIZED", 
    "STRONGHOLD_INVITE_SENDINVITETOUSERNAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.decorators.IPetSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### notification.decorators.IPetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "synergyPoints", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.buyPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

### notification.decorators.IPetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

### notification.decorators.IPetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.getBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.getPetIDInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

### notification.decorators.IPetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

### notification.decorators.IPetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

### notification.decorators.IPetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.onStorageExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

### notification.decorators.IPetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

### notification.decorators.IPetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

### notification.decorators.IPetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "petID", 
      "nameID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateBehavior"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.sendFirstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFullScreen"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IPetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IPetSystemController"
}

### notification.decorators.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.decorators.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.IWebController"
}

### notification.decorators.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IntegratedAuctionDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_IntegratedAuctionDecorator__OVERLAYS", 
    "_IntegratedAuctionDecorator__getPriority", 
    "_IntegratedAuctionDecorator__gui", 
    "_makeEntity", 
    "_makeSettings", 
    "getGroup"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.IntegratedAuctionDecorator._IntegratedAuctionDecorator__getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IntegratedAuctionDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IntegratedAuctionDecorator._makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IntegratedAuctionDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IntegratedAuctionDecorator._makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IntegratedAuctionDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IntegratedAuctionDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IntegratedAuctionDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IntegratedAuctionStageFinishDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeEntity", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.IntegratedAuctionDecorator"
  ]
}

### notification.decorators.IntegratedAuctionStageFinishDecorator._makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IntegratedAuctionStageFinishDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IntegratedAuctionStageFinishDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IntegratedAuctionStageFinishDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IntegratedAuctionStageStartDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeEntity", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.IntegratedAuctionDecorator"
  ]
}

### notification.decorators.IntegratedAuctionStageStartDecorator._makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IntegratedAuctionStageStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.IntegratedAuctionStageStartDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.IntegratedAuctionStageStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LOG_ERROR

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

### notification.decorators.LockButtonMessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getBtnState", 
    "_getButtonType", 
    "_getLockAliases", 
    "_make", 
    "_onDequeued", 
    "_onEqueued", 
    "_updateButtons", 
    "_updateButtonsState", 
    "_viewLoaded", 
    "clear", 
    "update"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.LockButtonMessageDecorator._getBtnState

- Kind: method
- Signature: (self, lock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lock"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LockButtonMessageDecorator._getButtonType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LockButtonMessageDecorator._getLockAliases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LockButtonMessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LockButtonMessageDecorator", 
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
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LockButtonMessageDecorator._onDequeued

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LockButtonMessageDecorator._onEqueued

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LockButtonMessageDecorator._updateButtons

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LockButtonMessageDecorator._updateButtonsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lock"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LockButtonMessageDecorator._viewLoaded

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LockButtonMessageDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LockButtonMessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LockButtonMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LootBoxSystemDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LootBoxSystemDecorator__lootBoxes", 
    "_LootBoxSystemDecorator__makeEntity", 
    "_LootBoxSystemDecorator__makeSettings", 
    "_LootBoxSystemDecorator__update", 
    "_LootBoxSystemDecorator__updateEntityButtons", 
    "_getEvents", 
    "_make", 
    "getSavedData", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__makeEntity

- Kind: method
- Signature: (self, message, savedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LootBoxSystemDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "savedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LootBoxSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LootBoxSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1385, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LootBoxSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LootBoxSystemDecorator._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LootBoxSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LootBoxSystemDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LootBoxSystemDecorator", 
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
    "first_line": 1363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LootBoxSystemDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LootBoxSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LootBoxSystemDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.LootBoxSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.LowPriorityDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.MapboxButtonDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_MapboxButtonDecorator__mapboxCtrl", 
    "_MapboxButtonDecorator__update", 
    "_MapboxButtonDecorator__updateButtons", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.MapboxButtonDecorator._MapboxButtonDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MapboxButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1259, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.decorators.MapboxButtonDecorator._MapboxButtonDecorator__updateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MapboxButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.MapboxButtonDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MapboxButtonDecorator", 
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
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.MapboxButtonDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MapboxButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.MessageDecorator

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

### notification.decorators.MessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MessageDecorator", 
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

### notification.decorators.MessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MessageDecorator", 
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

### notification.decorators.MessageDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MessageDecorator", 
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

### notification.decorators.MessageDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MessageDecorator", 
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

### notification.decorators.MessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MessageDecorator", 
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

### notification.decorators.MessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MessageDecorator", 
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

### notification.decorators.MissingEventsDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ENTITY_ID", 
    "_make", 
    "decrementCounterOnHidden", 
    "getGroup", 
    "getType", 
    "isPinned", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### notification.decorators.MissingEventsDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MissingEventsDecorator", 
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
    "first_line": 1141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.MissingEventsDecorator.decrementCounterOnHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MissingEventsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.MissingEventsDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MissingEventsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.MissingEventsDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MissingEventsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.MissingEventsDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MissingEventsDecorator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.MissingEventsDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.MissingEventsDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.NOTIFICATION_BUTTON_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### notification.decorators.NOTIFICATION_TYPE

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

### notification.decorators.NotificationGroup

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

### notification.decorators.NotificationGuiSettings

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

### notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.NotificationGuiSettings", 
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

### notification.decorators.NotificationGuiSettings.getCustomEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.NotificationGuiSettings", 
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

### notification.decorators.NotificationGuiSettings.setCustomEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.NotificationGuiSettings", 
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

### notification.decorators.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.decorators.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PM3QuestDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_PM3QuestDecorator__lobbyContext", 
    "_PM3QuestDecorator__onServerSettingsChange", 
    "_branchName", 
    "_getBtnState", 
    "_getButtonType", 
    "_updateButtonsState", 
    "clear", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.LockButtonMessageDecorator"
  ]
}

### notification.decorators.PM3QuestDecorator._PM3QuestDecorator__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PM3QuestDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PM3QuestDecorator._getBtnState

- Kind: method
- Signature: (self, lock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PM3QuestDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lock"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PM3QuestDecorator._getButtonType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PM3QuestDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PM3QuestDecorator._updateButtonsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PM3QuestDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lock"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PM3QuestDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PM3QuestDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PM3QuestDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PM3QuestDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PM4QuestDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_branchName"
  ], 
  "bases": [
    "notification.decorators.PM3QuestDecorator"
  ]
}

### notification.decorators.PM_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### notification.decorators.PM_SWITCHES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_SWITCHES"
  ]
}

### notification.decorators.POP_UP_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.decorators.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.decorators.PetSystemDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PetSystemDecorator__appLoader", 
    "_PetSystemDecorator__hangarSwitchController", 
    "_PetSystemDecorator__lobbyContext", 
    "_PetSystemDecorator__onServerSettingsChange", 
    "_PetSystemDecorator__petController", 
    "_changeHangarSpace", 
    "_make", 
    "_updateButtonsState", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.LockButtonMessageDecorator"
  ]
}

### notification.decorators.PetSystemDecorator._PetSystemDecorator__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PetSystemDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PetSystemDecorator._changeHangarSpace

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PetSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1760, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.decorators.PetSystemDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PetSystemDecorator", 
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
    "first_line": 1750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PetSystemDecorator._updateButtonsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PetSystemDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lock"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PetSystemDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PetSystemDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PostProgressionDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_PostProgressionDecorator__appLoader", 
    "_make"
  ], 
  "bases": [
    "notification.decorators.LockButtonMessageDecorator"
  ]
}

### notification.decorators.PostProgressionDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PostProgressionDecorator", 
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
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PrbInviteDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_createdAt", 
    "_make", 
    "clear", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "prbInvites", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### notification.decorators.PrbInviteDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PrbInviteDecorator", 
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
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PrbInviteDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PrbInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PrbInviteDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PrbInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PrbInviteDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PrbInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PrbInviteDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PrbInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PrbInviteDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PrbInviteDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PrbInviteDecorator.prbInvites

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.decorators.PrbInviteDecorator"
}

### notification.decorators.PrbInviteDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PrbInviteDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PrestigeFirstEntryDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PrestigeFirstEntryDecorator__makeEntity", 
    "_PrestigeFirstEntryDecorator__makeSettings", 
    "getType", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.LockButtonMessageDecorator"
  ]
}

### notification.decorators.PrestigeFirstEntryDecorator._PrestigeFirstEntryDecorator__makeEntity

- Kind: method
- Signature: (self, message, linkageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PrestigeFirstEntryDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "linkageData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PrestigeFirstEntryDecorator._PrestigeFirstEntryDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PrestigeFirstEntryDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PrestigeFirstEntryDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PrestigeFirstEntryDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PrestigeFirstEntryDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PrestigeFirstEntryDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PrestigeLvlUpDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PrestigeLvlUpDecorator__appLoader", 
    "_PrestigeLvlUpDecorator__lobbyContext", 
    "_PrestigeLvlUpDecorator__onServerSettingsChange", 
    "_make", 
    "_updateButtonsState", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.LockButtonMessageDecorator"
  ]
}

### notification.decorators.PrestigeLvlUpDecorator._PrestigeLvlUpDecorator__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PrestigeLvlUpDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PrestigeLvlUpDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PrestigeLvlUpDecorator", 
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
    "first_line": 1593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PrestigeLvlUpDecorator._updateButtonsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PrestigeLvlUpDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lock"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.PrestigeLvlUpDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.PrestigeLvlUpDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ProgressiveRewardDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ENTITY_ID", 
    "_make", 
    "decrementCounterOnHidden", 
    "getGroup", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### notification.decorators.ProgressiveRewardDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ProgressiveRewardDecorator", 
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
    "first_line": 1103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ProgressiveRewardDecorator.decrementCounterOnHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ProgressiveRewardDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ProgressiveRewardDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ProgressiveRewardDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ProgressiveRewardDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ProgressiveRewardDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ProgressiveRewardDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.ProgressiveRewardDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.RecruitReminderMessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isShouldCountOnlyOnce", 
    "update"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.RecruitReminderMessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.RecruitReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.RecruitReminderMessageDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.RecruitReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.RecruitReminderMessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.RecruitReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.RecruitReminderMessageDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.RecruitReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.RecruitReminderMessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.RecruitReminderMessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.SearchCriteria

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

### notification.decorators.SearchCriteria.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.SearchCriteria", 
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

### notification.decorators.SearchCriteria.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.SearchCriteria", 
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

### notification.decorators.SeniorityAwardsDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "decrementCounterOnHidden", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.SeniorityAwardsDecorator.decrementCounterOnHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.SeniorityAwardsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.SeniorityAwardsDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.SeniorityAwardsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.SeniorityAwardsDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.SeniorityAwardsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.SeniorityAwardsDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.SeniorityAwardsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.SeniorityAwardsDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.SeniorityAwardsDecorator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.SeniorityAwardsDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.SeniorityAwardsDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### notification.decorators.VehSkillTreePerkAvailableDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.VehSkillTreePerkAvailableDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.VehSkillTreePerkAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.VehSkillTreePerkAvailableDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.VehSkillTreePerkAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.VehSkillTreePerkAvailableDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.VehSkillTreePerkAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.VehSkillTreePerkAvailableDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.VehSkillTreePerkAvailableDecorator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.VehSkillTreePerkAvailableDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.VehSkillTreePerkAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.ViewEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DESTROY_GUI_IMPL_VIEW", 
    "DESTROY_VIEW", 
    "LOAD_GUI_IMPL_VIEW", 
    "LOAD_VIEW", 
    "LOAD_VIEWS_CHAIN", 
    "PRELOAD_VIEW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### notification.decorators.WGNCPopUpDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_WGNCPopUpDecorator__receivedAt", 
    "_itemName", 
    "_make", 
    "_makeButtonsLayout", 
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

### notification.decorators.WGNCPopUpDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.WGNCPopUpDecorator", 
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
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.WGNCPopUpDecorator._makeButtonsLayout

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.WGNCPopUpDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.WGNCPopUpDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.WGNCPopUpDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.WGNCPopUpDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.WGNCPopUpDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.WGNCPopUpDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.WGNCPopUpDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.WGNCPopUpDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.WGNCPopUpDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.WGNCPopUpDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.WGNCPopUpDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.WGNC_DEFAULT_ICON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### notification.decorators.WGNC_POP_UP_BUTTON_WIDTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### notification.decorators.WinbackSelectableRewardReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_WinbackSelectableRewardReminderDecorator__makeEntity", 
    "_WinbackSelectableRewardReminderDecorator__makeSettings", 
    "getGroup", 
    "getType", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### notification.decorators.WinbackSelectableRewardReminderDecorator._WinbackSelectableRewardReminderDecorator__makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.WinbackSelectableRewardReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.WinbackSelectableRewardReminderDecorator._WinbackSelectableRewardReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.WinbackSelectableRewardReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.WinbackSelectableRewardReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.WinbackSelectableRewardReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.WinbackSelectableRewardReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.WinbackSelectableRewardReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.WinbackSelectableRewardReminderDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.WinbackSelectableRewardReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### notification.decorators.XMPP_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BLOCK_ITEM", 
    "BLOCK_ITEMS", 
    "EMPTY_ITEM", 
    "PERSISTENT_BLOCKING_LIST", 
    "ROSTER_BLOCK_ITEM", 
    "ROSTER_BLOCK_ITEMS", 
    "ROSTER_ITEM", 
    "ROSTER_ITEMS", 
    "ROSTER_LIST", 
    "SUB_PENDING", 
    "SUB_PENDING_ITEMS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.decorators._ClanBaseDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createdAt", 
    "clear", 
    "getGroup", 
    "getOrder", 
    "getSavedData"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### notification.decorators._ClanBaseDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._ClanBaseDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 807, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._ClanBaseDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._ClanBaseDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._ClanBaseDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._ClanBaseDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._ClanBaseDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._ClanBaseDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._ClanDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getButtonsStates", 
    "_getFormatter", 
    "_getTemplateId", 
    "_getText", 
    "_make", 
    "clanCtrl", 
    "update"
  ], 
  "bases": [
    "notification.decorators._ClanBaseDecorator"
  ]
}

### notification.decorators._ClanDecorator._getButtonsStates

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._ClanDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._ClanDecorator._getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._ClanDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._ClanDecorator._getTemplateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._ClanDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._ClanDecorator._getText

- Kind: method
- Signature: (self, formatter, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._ClanDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "formatter", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._ClanDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._ClanDecorator", 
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
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._ClanDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._ClanDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._ClanMultiDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getButtonsStates"
  ], 
  "bases": [
    "notification.decorators._ClanDecorator"
  ]
}

### notification.decorators._ClanMultiDecorator._getButtonsStates

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._ClanMultiDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._ClanSingleDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getDefState", 
    "setState"
  ], 
  "bases": [
    "notification.decorators._ClanDecorator"
  ]
}

### notification.decorators._ClanSingleDecorator._getDefState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._ClanSingleDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._ClanSingleDecorator.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._ClanSingleDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._ClassBaseActionDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getName", 
    "_make"
  ], 
  "bases": [
    "notification.decorators._ClanBaseDecorator"
  ]
}

### notification.decorators._ClassBaseActionDecorator._getName

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._ClassBaseActionDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 1033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._ClassBaseActionDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._ClassBaseActionDecorator", 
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
    "first_line": 1036, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._NotificationDecorator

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

### notification.decorators._NotificationDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.decrementCounterOnHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.getButtonLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.getCounterInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.getEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.getListVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.getPopUpVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.getPriorityLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.isAlert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.isOrderChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.onlyNCList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.onlyPopUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.showAt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._NotificationDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators._NotificationDecorator", 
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

### notification.decorators._getClanName

- Kind: function
- Signature: (clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators._makeShowTime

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
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.collectC11nMessageLockAliases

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.collectCustomizationHangarDecorator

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### notification.decorators.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### notification.decorators.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### notification.decorators.getNewRecruitsCounter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.getPMAdvancedOperationAndQuest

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

### notification.decorators.getPrbInviteHtmlFormatter

- Kind: function
- Signature: (invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.isVehicleCanBeCustomized

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "itemTypeID", 
      "itemsFilter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/customization/shared.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.makeFriendshipRequestText

- Kind: function
- Signature: (user, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "user", 
      "error"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/users_messages.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.makeIntCompactDescrByID

- Kind: function
- Signature: (itemTypeName, nationID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "itemTypeName", 
      "nationID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.makePathToIcon

- Kind: function
- Signature: (iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "iconName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/settings.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.decorators.prbInvitesProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### notification.decorators.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### notification.decorators.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.decorators.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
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

- notification.decorators.BattleMattersReminderDecorator — DECLARES_METHOD → notification.decorators.BattleMattersReminderDecorator._BattleMattersReminderDecorator__onStateChanged (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator — DECLARES_METHOD → notification.decorators.BattleMattersReminderDecorator._BattleMattersReminderDecorator__update (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator — DECLARES_METHOD → notification.decorators.BattleMattersReminderDecorator._BattleMattersReminderDecorator__updateEntityButtons (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator — DECLARES_METHOD → notification.decorators.BattleMattersReminderDecorator._getButtonState (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator — DECLARES_METHOD → notification.decorators.BattleMattersReminderDecorator._getEvents (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator — DECLARES_METHOD → notification.decorators.BattleMattersReminderDecorator._make (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator — DECLARES_METHOD → notification.decorators.BattleMattersReminderDecorator._subscribe (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator — DECLARES_METHOD → notification.decorators.BattleMattersReminderDecorator._unsubscribe (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator — DECLARES_METHOD → notification.decorators.BattleMattersReminderDecorator.clear (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator — DECLARES_METHOD → notification.decorators.BattleMattersReminderDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator — DECLARES_METHOD → notification.decorators.BattleMattersReminderDecorator.getGroup (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator — DECLARES_METHOD → notification.decorators.BattleMattersReminderDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator — DECLARES_METHOD → notification.decorators.BattleMattersReminderDecorator.getType (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator — DECLARES_METHOD → notification.decorators.BattleMattersReminderDecorator.isPinned (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator — DECLARES_METHOD → notification.decorators.BattleMattersReminderDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.BattleMattersReminderDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.BattlePassLockButtonDecorator — DECLARES_METHOD → notification.decorators.BattlePassLockButtonDecorator._BattlePassLockButtonDecorator__update (Runtime class dictionary)
- notification.decorators.BattlePassLockButtonDecorator — DECLARES_METHOD → notification.decorators.BattlePassLockButtonDecorator._BattlePassLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- notification.decorators.BattlePassLockButtonDecorator — DECLARES_METHOD → notification.decorators.BattlePassLockButtonDecorator._make (Runtime class dictionary)
- notification.decorators.BattlePassLockButtonDecorator — DECLARES_METHOD → notification.decorators.BattlePassLockButtonDecorator.clear (Runtime class dictionary)
- notification.decorators.BattlePassLockButtonDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.BattlePassSwitchChapterReminderDecorator — DECLARES_METHOD → notification.decorators.BattlePassSwitchChapterReminderDecorator._BattlePassSwitchChapterReminderDecorator__makeEntity (Runtime class dictionary)
- notification.decorators.BattlePassSwitchChapterReminderDecorator — DECLARES_METHOD → notification.decorators.BattlePassSwitchChapterReminderDecorator._BattlePassSwitchChapterReminderDecorator__makeSettings (Runtime class dictionary)
- notification.decorators.BattlePassSwitchChapterReminderDecorator — DECLARES_METHOD → notification.decorators.BattlePassSwitchChapterReminderDecorator.getGroup (Runtime class dictionary)
- notification.decorators.BattlePassSwitchChapterReminderDecorator — DECLARES_METHOD → notification.decorators.BattlePassSwitchChapterReminderDecorator.getType (Runtime class dictionary)
- notification.decorators.BattlePassSwitchChapterReminderDecorator — DECLARES_METHOD → notification.decorators.BattlePassSwitchChapterReminderDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.BattlePassSwitchChapterReminderDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.C11nMessageDecorator — DECLARES_METHOD → notification.decorators.C11nMessageDecorator._changeHangarSpace (Runtime class dictionary)
- notification.decorators.C11nMessageDecorator — DECLARES_METHOD → notification.decorators.C11nMessageDecorator._getIsLocked (Runtime class dictionary)
- notification.decorators.C11nMessageDecorator — DECLARES_METHOD → notification.decorators.C11nMessageDecorator._getLockAliases (Runtime class dictionary)
- notification.decorators.C11nMessageDecorator — DECLARES_METHOD → notification.decorators.C11nMessageDecorator._getVehicle (Runtime class dictionary)
- notification.decorators.C11nMessageDecorator — DECLARES_METHOD → notification.decorators.C11nMessageDecorator._onDequeued (Runtime class dictionary)
- notification.decorators.C11nMessageDecorator — DECLARES_METHOD → notification.decorators.C11nMessageDecorator._updateButtons (Runtime class dictionary)
- notification.decorators.C11nMessageDecorator — DECLARES_METHOD → notification.decorators.C11nMessageDecorator.clear (Runtime class dictionary)
- notification.decorators.C11nMessageDecorator — INHERITS → notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.decorators.C11nProgressiveItemDecorator — DECLARES_METHOD → notification.decorators.C11nProgressiveItemDecorator._C11nProgressiveItemDecorator__setTooltip (Runtime class dictionary)
- notification.decorators.C11nProgressiveItemDecorator — DECLARES_METHOD → notification.decorators.C11nProgressiveItemDecorator._updateButtonsState (Runtime class dictionary)
- notification.decorators.C11nProgressiveItemDecorator — INHERITS → notification.decorators.C11nMessageDecorator (Runtime class __bases__)
- notification.decorators.C2DProgressionStyleDecorator — DECLARES_METHOD → notification.decorators.C2DProgressionStyleDecorator._getIsLocked (Runtime class dictionary)
- notification.decorators.C2DProgressionStyleDecorator — DECLARES_METHOD → notification.decorators.C2DProgressionStyleDecorator._getVehicle (Runtime class dictionary)
- notification.decorators.C2DProgressionStyleDecorator — DECLARES_METHOD → notification.decorators.C2DProgressionStyleDecorator.clear (Runtime class dictionary)
- notification.decorators.C2DProgressionStyleDecorator — INHERITS → notification.decorators.C11nMessageDecorator (Runtime class __bases__)
- notification.decorators.CLAN_APPLICATION_STATES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.decorators.CLAN_INVITE_STATES — DECLARES_METHOD → notification.decorators.CLAN_INVITE_STATES.isActive (Runtime class dictionary)
- notification.decorators.CLAN_INVITE_STATES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.decorators.ChallengesReminderDecorator — DECLARES_METHOD → notification.decorators.ChallengesReminderDecorator._ChallengesReminderDecorator__makeEntity (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator — DECLARES_METHOD → notification.decorators.ChallengesReminderDecorator._ChallengesReminderDecorator__makeSettings (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator — DECLARES_METHOD → notification.decorators.ChallengesReminderDecorator._ChallengesReminderDecorator__update (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator — DECLARES_METHOD → notification.decorators.ChallengesReminderDecorator._ChallengesReminderDecorator__updateEntityButtons (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator — DECLARES_METHOD → notification.decorators.ChallengesReminderDecorator._getEvents (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator — DECLARES_METHOD → notification.decorators.ChallengesReminderDecorator._make (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator — DECLARES_METHOD → notification.decorators.ChallengesReminderDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator — DECLARES_METHOD → notification.decorators.ChallengesReminderDecorator.getType (Runtime class dictionary)
- notification.decorators.ChallengesReminderDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.ChallengesStartDecorator — DECLARES_METHOD → notification.decorators.ChallengesStartDecorator._ChallengesStartDecorator__updateEntityButtons (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator — DECLARES_METHOD → notification.decorators.ChallengesStartDecorator._getButtonState (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator — DECLARES_METHOD → notification.decorators.ChallengesStartDecorator._make (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator — DECLARES_METHOD → notification.decorators.ChallengesStartDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator — DECLARES_METHOD → notification.decorators.ChallengesStartDecorator.getGroup (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator — DECLARES_METHOD → notification.decorators.ChallengesStartDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator — DECLARES_METHOD → notification.decorators.ChallengesStartDecorator.getType (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator — DECLARES_METHOD → notification.decorators.ChallengesStartDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.ChallengesStartDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.ClanAppActionDecorator — DECLARES_METHOD → notification.decorators.ClanAppActionDecorator._getName (Runtime class dictionary)
- notification.decorators.ClanAppActionDecorator — DECLARES_METHOD → notification.decorators.ClanAppActionDecorator.getType (Runtime class dictionary)
- notification.decorators.ClanAppActionDecorator — INHERITS → notification.decorators._ClassBaseActionDecorator (Runtime class __bases__)
- notification.decorators.ClanAppActionHtmlTextFormatter — DECLARES_METHOD → notification.decorators.ClanAppActionHtmlTextFormatter.getComment (Runtime class dictionary)
- notification.decorators.ClanAppActionHtmlTextFormatter — DECLARES_METHOD → notification.decorators.ClanAppActionHtmlTextFormatter.getText (Runtime class dictionary)
- notification.decorators.ClanAppActionHtmlTextFormatter — DECLARES_METHOD → notification.decorators.ClanAppActionHtmlTextFormatter.getTitle (Runtime class dictionary)
- notification.decorators.ClanAppActionHtmlTextFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.ClanAppsDecorator — DECLARES_METHOD → notification.decorators.ClanAppsDecorator._getFormatter (Runtime class dictionary)
- notification.decorators.ClanAppsDecorator — DECLARES_METHOD → notification.decorators.ClanAppsDecorator._getTemplateId (Runtime class dictionary)
- notification.decorators.ClanAppsDecorator — DECLARES_METHOD → notification.decorators.ClanAppsDecorator.getType (Runtime class dictionary)
- notification.decorators.ClanAppsDecorator — INHERITS → notification.decorators._ClanMultiDecorator (Runtime class __bases__)
- notification.decorators.ClanInvitesActionDecorator — DECLARES_METHOD → notification.decorators.ClanInvitesActionDecorator._getName (Runtime class dictionary)
- notification.decorators.ClanInvitesActionDecorator — DECLARES_METHOD → notification.decorators.ClanInvitesActionDecorator.getType (Runtime class dictionary)
- notification.decorators.ClanInvitesActionDecorator — DECLARES_METHOD → notification.decorators.ClanInvitesActionDecorator.setUserName (Runtime class dictionary)
- notification.decorators.ClanInvitesActionDecorator — DECLARES_METHOD → notification.decorators.ClanInvitesActionDecorator.update (Runtime class dictionary)
- notification.decorators.ClanInvitesActionDecorator — INHERITS → notification.decorators._ClassBaseActionDecorator (Runtime class __bases__)
- notification.decorators.ClanInvitesDecorator — DECLARES_METHOD → notification.decorators.ClanInvitesDecorator._getFormatter (Runtime class dictionary)
- notification.decorators.ClanInvitesDecorator — DECLARES_METHOD → notification.decorators.ClanInvitesDecorator._getTemplateId (Runtime class dictionary)
- notification.decorators.ClanInvitesDecorator — DECLARES_METHOD → notification.decorators.ClanInvitesDecorator.getType (Runtime class dictionary)
- notification.decorators.ClanInvitesDecorator — INHERITS → notification.decorators._ClanMultiDecorator (Runtime class __bases__)
- notification.decorators.ClanMultiNotificationsHtmlTextFormatter — DECLARES_METHOD → notification.decorators.ClanMultiNotificationsHtmlTextFormatter.getComment (Runtime class dictionary)
- notification.decorators.ClanMultiNotificationsHtmlTextFormatter — DECLARES_METHOD → notification.decorators.ClanMultiNotificationsHtmlTextFormatter.getTitle (Runtime class dictionary)
- notification.decorators.ClanMultiNotificationsHtmlTextFormatter — INHERITS → gui.clans.formatters._BaseClanAppHtmlTextFormatter (Runtime class __bases__)
- notification.decorators.ClanSingleAppDecorator — DECLARES_METHOD → notification.decorators.ClanSingleAppDecorator._getButtonsStates (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator — DECLARES_METHOD → notification.decorators.ClanSingleAppDecorator._getDefState (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator — DECLARES_METHOD → notification.decorators.ClanSingleAppDecorator._getFormatter (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator — DECLARES_METHOD → notification.decorators.ClanSingleAppDecorator._getTemplateId (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator — DECLARES_METHOD → notification.decorators.ClanSingleAppDecorator._getText (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator — DECLARES_METHOD → notification.decorators.ClanSingleAppDecorator.getAccountID (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator — DECLARES_METHOD → notification.decorators.ClanSingleAppDecorator.getApplicationID (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator — DECLARES_METHOD → notification.decorators.ClanSingleAppDecorator.getType (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator — DECLARES_METHOD → notification.decorators.ClanSingleAppDecorator.getUserName (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator — DECLARES_METHOD → notification.decorators.ClanSingleAppDecorator.setClanEnterCooldown (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator — DECLARES_METHOD → notification.decorators.ClanSingleAppDecorator.setUserName (Runtime class dictionary)
- notification.decorators.ClanSingleAppDecorator — INHERITS → notification.decorators._ClanSingleDecorator (Runtime class __bases__)
- notification.decorators.ClanSingleInviteDecorator — DECLARES_METHOD → notification.decorators.ClanSingleInviteDecorator._ClanSingleInviteDecorator__isInClanEnterCooldown (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator — DECLARES_METHOD → notification.decorators.ClanSingleInviteDecorator._getButtonsStates (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator — DECLARES_METHOD → notification.decorators.ClanSingleInviteDecorator._getDefState (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator — DECLARES_METHOD → notification.decorators.ClanSingleInviteDecorator._getFormatter (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator — DECLARES_METHOD → notification.decorators.ClanSingleInviteDecorator._getTemplateId (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator — DECLARES_METHOD → notification.decorators.ClanSingleInviteDecorator._getText (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator — DECLARES_METHOD → notification.decorators.ClanSingleInviteDecorator.getClanAbbrev (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator — DECLARES_METHOD → notification.decorators.ClanSingleInviteDecorator.getClanID (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator — DECLARES_METHOD → notification.decorators.ClanSingleInviteDecorator.getInviteID (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator — DECLARES_METHOD → notification.decorators.ClanSingleInviteDecorator.getType (Runtime class dictionary)
- notification.decorators.ClanSingleInviteDecorator — INHERITS → notification.decorators._ClanSingleDecorator (Runtime class __bases__)
- notification.decorators.ClanSingleNotificationHtmlTextFormatter — DECLARES_METHOD → notification.decorators.ClanSingleNotificationHtmlTextFormatter._getStateText (Runtime class dictionary)
- notification.decorators.ClanSingleNotificationHtmlTextFormatter — DECLARES_METHOD → notification.decorators.ClanSingleNotificationHtmlTextFormatter.getComment (Runtime class dictionary)
- notification.decorators.ClanSingleNotificationHtmlTextFormatter — DECLARES_METHOD → notification.decorators.ClanSingleNotificationHtmlTextFormatter.getText (Runtime class dictionary)
- notification.decorators.ClanSingleNotificationHtmlTextFormatter — DECLARES_METHOD → notification.decorators.ClanSingleNotificationHtmlTextFormatter.getTitle (Runtime class dictionary)
- notification.decorators.ClanSingleNotificationHtmlTextFormatter — INHERITS → gui.clans.formatters._BaseClanAppHtmlTextFormatter (Runtime class __bases__)
- notification.decorators.CollectionCustomMessageDecorator — DECLARES_METHOD → notification.decorators.CollectionCustomMessageDecorator._CollectionCustomMessageDecorator__makeEntity (Runtime class dictionary)
- notification.decorators.CollectionCustomMessageDecorator — DECLARES_METHOD → notification.decorators.CollectionCustomMessageDecorator._CollectionCustomMessageDecorator__makeSettings (Runtime class dictionary)
- notification.decorators.CollectionCustomMessageDecorator — DECLARES_METHOD → notification.decorators.CollectionCustomMessageDecorator.getGroup (Runtime class dictionary)
- notification.decorators.CollectionCustomMessageDecorator — DECLARES_METHOD → notification.decorators.CollectionCustomMessageDecorator.getType (Runtime class dictionary)
- notification.decorators.CollectionCustomMessageDecorator — INHERITS → notification.decorators.CollectionsLockButtonDecorator (Runtime class __bases__)
- notification.decorators.CollectionsLockButtonDecorator — DECLARES_METHOD → notification.decorators.CollectionsLockButtonDecorator._CollectionsLockButtonDecorator__update (Runtime class dictionary)
- notification.decorators.CollectionsLockButtonDecorator — DECLARES_METHOD → notification.decorators.CollectionsLockButtonDecorator._CollectionsLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- notification.decorators.CollectionsLockButtonDecorator — DECLARES_METHOD → notification.decorators.CollectionsLockButtonDecorator._make (Runtime class dictionary)
- notification.decorators.CollectionsLockButtonDecorator — DECLARES_METHOD → notification.decorators.CollectionsLockButtonDecorator.clear (Runtime class dictionary)
- notification.decorators.CollectionsLockButtonDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.EmailConfirmationReminderMessageDecorator — DECLARES_METHOD → notification.decorators.EmailConfirmationReminderMessageDecorator.getGroup (Runtime class dictionary)
- notification.decorators.EmailConfirmationReminderMessageDecorator — DECLARES_METHOD → notification.decorators.EmailConfirmationReminderMessageDecorator.getType (Runtime class dictionary)
- notification.decorators.EmailConfirmationReminderMessageDecorator — DECLARES_METHOD → notification.decorators.EmailConfirmationReminderMessageDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.EmailConfirmationReminderMessageDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.EventsHandler — DECLARES_METHOD → notification.decorators.EventsHandler._getCallbacks (Runtime class dictionary)
- notification.decorators.EventsHandler — DECLARES_METHOD → notification.decorators.EventsHandler._getEvents (Runtime class dictionary)
- notification.decorators.EventsHandler — DECLARES_METHOD → notification.decorators.EventsHandler._getListeners (Runtime class dictionary)
- notification.decorators.EventsHandler — DECLARES_METHOD → notification.decorators.EventsHandler._getRestrictions (Runtime class dictionary)
- notification.decorators.EventsHandler — DECLARES_METHOD → notification.decorators.EventsHandler._subscribe (Runtime class dictionary)
- notification.decorators.EventsHandler — DECLARES_METHOD → notification.decorators.EventsHandler._unsubscribe (Runtime class dictionary)
- notification.decorators.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.ExchangeRateDiscountDecorator — DECLARES_METHOD → notification.decorators.ExchangeRateDiscountDecorator.getGroup (Runtime class dictionary)
- notification.decorators.ExchangeRateDiscountDecorator — DECLARES_METHOD → notification.decorators.ExchangeRateDiscountDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.ExchangeRateDiscountDecorator — DECLARES_METHOD → notification.decorators.ExchangeRateDiscountDecorator.getType (Runtime class dictionary)
- notification.decorators.ExchangeRateDiscountDecorator — DECLARES_METHOD → notification.decorators.ExchangeRateDiscountDecorator.isPinned (Runtime class dictionary)
- notification.decorators.ExchangeRateDiscountDecorator — DECLARES_METHOD → notification.decorators.ExchangeRateDiscountDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.ExchangeRateDiscountDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.FreeXPVehicleObtainedDecorator — DECLARES_METHOD → notification.decorators.FreeXPVehicleObtainedDecorator._FreeXPVehicleObtainedDecorator__update (Runtime class dictionary)
- notification.decorators.FreeXPVehicleObtainedDecorator — DECLARES_METHOD → notification.decorators.FreeXPVehicleObtainedDecorator._FreeXPVehicleObtainedDecorator__updateEntityButtons (Runtime class dictionary)
- notification.decorators.FreeXPVehicleObtainedDecorator — DECLARES_METHOD → notification.decorators.FreeXPVehicleObtainedDecorator._getEvents (Runtime class dictionary)
- notification.decorators.FreeXPVehicleObtainedDecorator — DECLARES_METHOD → notification.decorators.FreeXPVehicleObtainedDecorator._make (Runtime class dictionary)
- notification.decorators.FreeXPVehicleObtainedDecorator — DECLARES_METHOD → notification.decorators.FreeXPVehicleObtainedDecorator.getGroup (Runtime class dictionary)
- notification.decorators.FreeXPVehicleObtainedDecorator — DECLARES_METHOD → notification.decorators.FreeXPVehicleObtainedDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.FreeXPVehicleObtainedDecorator — DECLARES_METHOD → notification.decorators.FreeXPVehicleObtainedDecorator.getType (Runtime class dictionary)
- notification.decorators.FreeXPVehicleObtainedDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.FriendshipRequestDecorator — DECLARES_METHOD → notification.decorators.FriendshipRequestDecorator._make (Runtime class dictionary)
- notification.decorators.FriendshipRequestDecorator — DECLARES_METHOD → notification.decorators.FriendshipRequestDecorator.getGroup (Runtime class dictionary)
- notification.decorators.FriendshipRequestDecorator — DECLARES_METHOD → notification.decorators.FriendshipRequestDecorator.getOrder (Runtime class dictionary)
- notification.decorators.FriendshipRequestDecorator — DECLARES_METHOD → notification.decorators.FriendshipRequestDecorator.getType (Runtime class dictionary)
- notification.decorators.FriendshipRequestDecorator — DECLARES_METHOD → notification.decorators.FriendshipRequestDecorator.update (Runtime class dictionary)
- notification.decorators.FriendshipRequestDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.decorators.HangarSpacesSwitcherEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.attachCursor (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.changeSpace (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.createBattle (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.createLobby (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.destroyBattle (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.destroyLobby (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.detachCursor (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.fini (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.getApp (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.getAppStateID (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.getDefBattleApp (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.getSpaceID (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.getWaitingWorker (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.handleKey (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.init (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.showLobby (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.switchAccountEntity (Runtime class dictionary)
- notification.decorators.IAppLoader — DECLARES_METHOD → notification.decorators.IAppLoader.syncCursor (Runtime class dictionary)
- notification.decorators.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.fini (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.init (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.isActive (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.isEnabled (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.isFinished (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.isPaused (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_METHOD → notification.decorators.IBattleMattersController.showAwardView (Runtime class dictionary)
- notification.decorators.IBattleMattersController — DECLARES_PROPERTY → notification.decorators.IBattleMattersController.progressWatcher (Runtime property descriptor)
- notification.decorators.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.activateChapter (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getChapterConfig (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getChapterIDs (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getChapterIndex (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getChapterState (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getFreePoints (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getLevelPoints (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getLevelProgression (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getRewardLogic (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getRewardTypes (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getSeasonID (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getSeasonNum (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getSingleAward (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getState (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getStylesConfig (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.hasExtra (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isActive (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isBought (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isChapterActive (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isChapterExists (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isCompleted (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isDisabled (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isEnabled (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isExtraChapter (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isFinalLevel (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isHoliday (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isPaused (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isRareLevel (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isValidBattleType (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isVisible (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.takeAllRewards (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- notification.decorators.IBattlePassController — DECLARES_METHOD → notification.decorators.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- notification.decorators.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.activateChallenge (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.availableChallenges (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.getChallenge (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.getChallengeProgress (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.getSortedChallenges (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.iterChallenges (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.restartChallenge (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_METHOD → notification.decorators.IChallengesController.surrenderChallenge (Runtime class dictionary)
- notification.decorators.IChallengesController — DECLARES_PROPERTY → notification.decorators.IChallengesController.activeChallengeID (Runtime property descriptor)
- notification.decorators.IChallengesController — DECLARES_PROPERTY → notification.decorators.IChallengesController.isEnabled (Runtime property descriptor)
- notification.decorators.IChallengesController — DECLARES_PROPERTY → notification.decorators.IChallengesController.systemConfig (Runtime property descriptor)
- notification.decorators.IChallengesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.getCollection (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.getCollections (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_METHOD → notification.decorators.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- notification.decorators.ICollectionsSystemController — DECLARES_PROPERTY → notification.decorators.ICollectionsSystemController.cache (Runtime property descriptor)
- notification.decorators.ICollectionsSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.decorators.IGuiLoader — DECLARES_METHOD → notification.decorators.IGuiLoader.fini (Runtime class dictionary)
- notification.decorators.IGuiLoader — DECLARES_METHOD → notification.decorators.IGuiLoader.init (Runtime class dictionary)
- notification.decorators.IGuiLoader — DECLARES_PROPERTY → notification.decorators.IGuiLoader.entitiesFactory (Runtime property descriptor)
- notification.decorators.IGuiLoader — DECLARES_PROPERTY → notification.decorators.IGuiLoader.formatters (Runtime property descriptor)
- notification.decorators.IGuiLoader — DECLARES_PROPERTY → notification.decorators.IGuiLoader.layoutManager (Runtime property descriptor)
- notification.decorators.IGuiLoader — DECLARES_PROPERTY → notification.decorators.IGuiLoader.resourceManager (Runtime property descriptor)
- notification.decorators.IGuiLoader — DECLARES_PROPERTY → notification.decorators.IGuiLoader.scale (Runtime property descriptor)
- notification.decorators.IGuiLoader — DECLARES_PROPERTY → notification.decorators.IGuiLoader.systemLocale (Runtime property descriptor)
- notification.decorators.IGuiLoader — DECLARES_PROPERTY → notification.decorators.IGuiLoader.tutorial (Runtime property descriptor)
- notification.decorators.IGuiLoader — DECLARES_PROPERTY → notification.decorators.IGuiLoader.uiLogger (Runtime property descriptor)
- notification.decorators.IGuiLoader — DECLARES_PROPERTY → notification.decorators.IGuiLoader.windowsManager (Runtime property descriptor)
- notification.decorators.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.IHangarSpaceSwitchController — DECLARES_METHOD → notification.decorators.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- notification.decorators.IHangarSpaceSwitchController — DECLARES_METHOD → notification.decorators.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- notification.decorators.IHangarSpaceSwitchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.decorators.IItemsCache — DECLARES_METHOD → notification.decorators.IItemsCache.fini (Runtime class dictionary)
- notification.decorators.IItemsCache — DECLARES_METHOD → notification.decorators.IItemsCache.init (Runtime class dictionary)
- notification.decorators.IItemsCache — DECLARES_METHOD → notification.decorators.IItemsCache.onDisconnected (Runtime class dictionary)
- notification.decorators.IItemsCache — DECLARES_METHOD → notification.decorators.IItemsCache.update (Runtime class dictionary)
- notification.decorators.IItemsCache — DECLARES_PROPERTY → notification.decorators.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- notification.decorators.IItemsCache — DECLARES_PROPERTY → notification.decorators.IItemsCache.items (Runtime property descriptor)
- notification.decorators.IItemsCache — DECLARES_PROPERTY → notification.decorators.IItemsCache.waitForSync (Runtime property descriptor)
- notification.decorators.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.clear (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.getBattlesCount (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.getCredentials (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.getGuiCtx (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.getPeripheryName (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.getRegionCode (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.getServerSettings (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.isAccountComplete (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.setAccountComplete (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.setCredentials (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.setServerSettings (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.update (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_METHOD → notification.decorators.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- notification.decorators.ILobbyContext — DECLARES_PROPERTY → notification.decorators.ILobbyContext.collectUiStats (Runtime property descriptor)
- notification.decorators.ILobbyContext — DECLARES_PROPERTY → notification.decorators.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- notification.decorators.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.getBox (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.getSetting (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.isActive (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.setSetting (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_METHOD → notification.decorators.ILootBoxSystemController.useStats (Runtime class dictionary)
- notification.decorators.ILootBoxSystemController — DECLARES_PROPERTY → notification.decorators.ILootBoxSystemController.eventNames (Runtime property descriptor)
- notification.decorators.ILootBoxSystemController — DECLARES_PROPERTY → notification.decorators.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- notification.decorators.ILootBoxSystemController — DECLARES_PROPERTY → notification.decorators.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- notification.decorators.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.addProgressionListener (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.addVisitedMap (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.getAlertBlock (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.getModeSettings (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.getProgressionData (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.isActive (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.isEnabled (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.isMapVisited (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.isMapboxMode (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.removeProgressionListener (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_METHOD → notification.decorators.IMapboxController.showSurvey (Runtime class dictionary)
- notification.decorators.IMapboxController — DECLARES_PROPERTY → notification.decorators.IMapboxController.surveyManager (Runtime property descriptor)
- notification.decorators.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.decorators.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- notification.decorators.INVITES — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.addPetDev (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.addSynergyDev (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.buyPet (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.changePet (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.getActiveEvent (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.getActivePet (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.getAvailableNames (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.getBonusConfig (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.getPetsConfig (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.getStateBehavior (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.onStorageEntered (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.onStorageExited (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.selectActivePet (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.selectPetName (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.sendFirstClick (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_METHOD → notification.decorators.IPetSystemController.showEventView (Runtime class dictionary)
- notification.decorators.IPetSystemController — DECLARES_PROPERTY → notification.decorators.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- notification.decorators.IPetSystemController — DECLARES_PROPERTY → notification.decorators.IPetSystemController.commandSender (Runtime property descriptor)
- notification.decorators.IPetSystemController — DECLARES_PROPERTY → notification.decorators.IPetSystemController.isEnabled (Runtime property descriptor)
- notification.decorators.IPetSystemController — DECLARES_PROPERTY → notification.decorators.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- notification.decorators.IPetSystemController — DECLARES_PROPERTY → notification.decorators.IPetSystemController.isInStorage (Runtime property descriptor)
- notification.decorators.IPetSystemController — DECLARES_PROPERTY → notification.decorators.IPetSystemController.petInHangar (Runtime property descriptor)
- notification.decorators.IPetSystemController — DECLARES_PROPERTY → notification.decorators.IPetSystemController.petProxy (Runtime property descriptor)
- notification.decorators.IPetSystemController — DECLARES_PROPERTY → notification.decorators.IPetSystemController.requester (Runtime property descriptor)
- notification.decorators.IPetSystemController — DECLARES_PROPERTY → notification.decorators.IPetSystemController.storageProxy (Runtime property descriptor)
- notification.decorators.IPetSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.addListener (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.changeState (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.fini (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.getAccessTokenData (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.getAccountProfile (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.getClanCommonData (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.getClanDbID (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.getClanDossier (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.getLimits (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.getStateID (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.getWebRequester (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.init (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.invalidate (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.isAvailable (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.isEnabled (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.isLoggedOn (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.login (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.onStateUpdated (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.removeListener (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.requestUsers (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.resyncLogin (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.sendRequest (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.start (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.stop (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_METHOD → notification.decorators.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- notification.decorators.IWebController — DECLARES_PROPERTY → notification.decorators.IWebController.isStarted (Runtime property descriptor)
- notification.decorators.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.IntegratedAuctionDecorator — DECLARES_METHOD → notification.decorators.IntegratedAuctionDecorator._IntegratedAuctionDecorator__getPriority (Runtime class dictionary)
- notification.decorators.IntegratedAuctionDecorator — DECLARES_METHOD → notification.decorators.IntegratedAuctionDecorator._makeEntity (Runtime class dictionary)
- notification.decorators.IntegratedAuctionDecorator — DECLARES_METHOD → notification.decorators.IntegratedAuctionDecorator._makeSettings (Runtime class dictionary)
- notification.decorators.IntegratedAuctionDecorator — DECLARES_METHOD → notification.decorators.IntegratedAuctionDecorator.getGroup (Runtime class dictionary)
- notification.decorators.IntegratedAuctionDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.IntegratedAuctionStageFinishDecorator — DECLARES_METHOD → notification.decorators.IntegratedAuctionStageFinishDecorator._makeEntity (Runtime class dictionary)
- notification.decorators.IntegratedAuctionStageFinishDecorator — DECLARES_METHOD → notification.decorators.IntegratedAuctionStageFinishDecorator.getType (Runtime class dictionary)
- notification.decorators.IntegratedAuctionStageFinishDecorator — INHERITS → notification.decorators.IntegratedAuctionDecorator (Runtime class __bases__)
- notification.decorators.IntegratedAuctionStageStartDecorator — DECLARES_METHOD → notification.decorators.IntegratedAuctionStageStartDecorator._makeEntity (Runtime class dictionary)
- notification.decorators.IntegratedAuctionStageStartDecorator — DECLARES_METHOD → notification.decorators.IntegratedAuctionStageStartDecorator.getType (Runtime class dictionary)
- notification.decorators.IntegratedAuctionStageStartDecorator — INHERITS → notification.decorators.IntegratedAuctionDecorator (Runtime class __bases__)
- notification.decorators.LockButtonMessageDecorator — DECLARES_METHOD → notification.decorators.LockButtonMessageDecorator._getBtnState (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator — DECLARES_METHOD → notification.decorators.LockButtonMessageDecorator._getButtonType (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator — DECLARES_METHOD → notification.decorators.LockButtonMessageDecorator._getLockAliases (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator — DECLARES_METHOD → notification.decorators.LockButtonMessageDecorator._make (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator — DECLARES_METHOD → notification.decorators.LockButtonMessageDecorator._onDequeued (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator — DECLARES_METHOD → notification.decorators.LockButtonMessageDecorator._onEqueued (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator — DECLARES_METHOD → notification.decorators.LockButtonMessageDecorator._updateButtons (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator — DECLARES_METHOD → notification.decorators.LockButtonMessageDecorator._updateButtonsState (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator — DECLARES_METHOD → notification.decorators.LockButtonMessageDecorator._viewLoaded (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator — DECLARES_METHOD → notification.decorators.LockButtonMessageDecorator.clear (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator — DECLARES_METHOD → notification.decorators.LockButtonMessageDecorator.update (Runtime class dictionary)
- notification.decorators.LockButtonMessageDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.LootBoxSystemDecorator — DECLARES_METHOD → notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__makeEntity (Runtime class dictionary)
- notification.decorators.LootBoxSystemDecorator — DECLARES_METHOD → notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__makeSettings (Runtime class dictionary)
- notification.decorators.LootBoxSystemDecorator — DECLARES_METHOD → notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__update (Runtime class dictionary)
- notification.decorators.LootBoxSystemDecorator — DECLARES_METHOD → notification.decorators.LootBoxSystemDecorator._LootBoxSystemDecorator__updateEntityButtons (Runtime class dictionary)
- notification.decorators.LootBoxSystemDecorator — DECLARES_METHOD → notification.decorators.LootBoxSystemDecorator._getEvents (Runtime class dictionary)
- notification.decorators.LootBoxSystemDecorator — DECLARES_METHOD → notification.decorators.LootBoxSystemDecorator._make (Runtime class dictionary)
- notification.decorators.LootBoxSystemDecorator — DECLARES_METHOD → notification.decorators.LootBoxSystemDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.LootBoxSystemDecorator — DECLARES_METHOD → notification.decorators.LootBoxSystemDecorator.getType (Runtime class dictionary)
- notification.decorators.LootBoxSystemDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.LowPriorityDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.MapboxButtonDecorator — DECLARES_METHOD → notification.decorators.MapboxButtonDecorator._MapboxButtonDecorator__update (Runtime class dictionary)
- notification.decorators.MapboxButtonDecorator — DECLARES_METHOD → notification.decorators.MapboxButtonDecorator._MapboxButtonDecorator__updateButtons (Runtime class dictionary)
- notification.decorators.MapboxButtonDecorator — DECLARES_METHOD → notification.decorators.MapboxButtonDecorator._make (Runtime class dictionary)
- notification.decorators.MapboxButtonDecorator — DECLARES_METHOD → notification.decorators.MapboxButtonDecorator.clear (Runtime class dictionary)
- notification.decorators.MapboxButtonDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.MessageDecorator — DECLARES_METHOD → notification.decorators.MessageDecorator._make (Runtime class dictionary)
- notification.decorators.MessageDecorator — DECLARES_METHOD → notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- notification.decorators.MessageDecorator — DECLARES_METHOD → notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- notification.decorators.MessageDecorator — DECLARES_METHOD → notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.MessageDecorator — DECLARES_METHOD → notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- notification.decorators.MessageDecorator — DECLARES_METHOD → notification.decorators.MessageDecorator.update (Runtime class dictionary)
- notification.decorators.MessageDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators.MissingEventsDecorator — DECLARES_METHOD → notification.decorators.MissingEventsDecorator._make (Runtime class dictionary)
- notification.decorators.MissingEventsDecorator — DECLARES_METHOD → notification.decorators.MissingEventsDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.decorators.MissingEventsDecorator — DECLARES_METHOD → notification.decorators.MissingEventsDecorator.getGroup (Runtime class dictionary)
- notification.decorators.MissingEventsDecorator — DECLARES_METHOD → notification.decorators.MissingEventsDecorator.getType (Runtime class dictionary)
- notification.decorators.MissingEventsDecorator — DECLARES_METHOD → notification.decorators.MissingEventsDecorator.isPinned (Runtime class dictionary)
- notification.decorators.MissingEventsDecorator — DECLARES_METHOD → notification.decorators.MissingEventsDecorator.update (Runtime class dictionary)
- notification.decorators.MissingEventsDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators.NOTIFICATION_BUTTON_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.NotificationGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.NotificationGuiSettings — DECLARES_METHOD → notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate (Runtime class dictionary)
- notification.decorators.NotificationGuiSettings — DECLARES_METHOD → notification.decorators.NotificationGuiSettings.getCustomEvent (Runtime class dictionary)
- notification.decorators.NotificationGuiSettings — DECLARES_METHOD → notification.decorators.NotificationGuiSettings.setCustomEvent (Runtime class dictionary)
- notification.decorators.NotificationGuiSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.NotificationPriorityLevel — DECLARES_METHOD → notification.decorators.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- notification.decorators.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.PM3QuestDecorator — DECLARES_METHOD → notification.decorators.PM3QuestDecorator._PM3QuestDecorator__onServerSettingsChange (Runtime class dictionary)
- notification.decorators.PM3QuestDecorator — DECLARES_METHOD → notification.decorators.PM3QuestDecorator._getBtnState (Runtime class dictionary)
- notification.decorators.PM3QuestDecorator — DECLARES_METHOD → notification.decorators.PM3QuestDecorator._getButtonType (Runtime class dictionary)
- notification.decorators.PM3QuestDecorator — DECLARES_METHOD → notification.decorators.PM3QuestDecorator._updateButtonsState (Runtime class dictionary)
- notification.decorators.PM3QuestDecorator — DECLARES_METHOD → notification.decorators.PM3QuestDecorator.clear (Runtime class dictionary)
- notification.decorators.PM3QuestDecorator — DECLARES_METHOD → notification.decorators.PM3QuestDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.PM3QuestDecorator — INHERITS → notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.decorators.PM4QuestDecorator — INHERITS → notification.decorators.PM3QuestDecorator (Runtime class __bases__)
- notification.decorators.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- notification.decorators.PM_SWITCHES — INHERITS → potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- notification.decorators.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators.PetSystemDecorator — DECLARES_METHOD → notification.decorators.PetSystemDecorator._PetSystemDecorator__onServerSettingsChange (Runtime class dictionary)
- notification.decorators.PetSystemDecorator — DECLARES_METHOD → notification.decorators.PetSystemDecorator._changeHangarSpace (Runtime class dictionary)
- notification.decorators.PetSystemDecorator — DECLARES_METHOD → notification.decorators.PetSystemDecorator._make (Runtime class dictionary)
- notification.decorators.PetSystemDecorator — DECLARES_METHOD → notification.decorators.PetSystemDecorator._updateButtonsState (Runtime class dictionary)
- notification.decorators.PetSystemDecorator — DECLARES_METHOD → notification.decorators.PetSystemDecorator.clear (Runtime class dictionary)
- notification.decorators.PetSystemDecorator — INHERITS → notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.decorators.PostProgressionDecorator — DECLARES_METHOD → notification.decorators.PostProgressionDecorator._make (Runtime class dictionary)
- notification.decorators.PostProgressionDecorator — INHERITS → notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.decorators.PrbInviteDecorator — DECLARES_METHOD → notification.decorators.PrbInviteDecorator._make (Runtime class dictionary)
- notification.decorators.PrbInviteDecorator — DECLARES_METHOD → notification.decorators.PrbInviteDecorator.clear (Runtime class dictionary)
- notification.decorators.PrbInviteDecorator — DECLARES_METHOD → notification.decorators.PrbInviteDecorator.getGroup (Runtime class dictionary)
- notification.decorators.PrbInviteDecorator — DECLARES_METHOD → notification.decorators.PrbInviteDecorator.getOrder (Runtime class dictionary)
- notification.decorators.PrbInviteDecorator — DECLARES_METHOD → notification.decorators.PrbInviteDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.PrbInviteDecorator — DECLARES_METHOD → notification.decorators.PrbInviteDecorator.getType (Runtime class dictionary)
- notification.decorators.PrbInviteDecorator — DECLARES_METHOD → notification.decorators.PrbInviteDecorator.update (Runtime class dictionary)
- notification.decorators.PrbInviteDecorator — DECLARES_PROPERTY → notification.decorators.PrbInviteDecorator.prbInvites (Runtime property descriptor)
- notification.decorators.PrbInviteDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators.PrestigeFirstEntryDecorator — DECLARES_METHOD → notification.decorators.PrestigeFirstEntryDecorator._PrestigeFirstEntryDecorator__makeEntity (Runtime class dictionary)
- notification.decorators.PrestigeFirstEntryDecorator — DECLARES_METHOD → notification.decorators.PrestigeFirstEntryDecorator._PrestigeFirstEntryDecorator__makeSettings (Runtime class dictionary)
- notification.decorators.PrestigeFirstEntryDecorator — DECLARES_METHOD → notification.decorators.PrestigeFirstEntryDecorator.getType (Runtime class dictionary)
- notification.decorators.PrestigeFirstEntryDecorator — DECLARES_METHOD → notification.decorators.PrestigeFirstEntryDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.PrestigeFirstEntryDecorator — INHERITS → notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.decorators.PrestigeLvlUpDecorator — DECLARES_METHOD → notification.decorators.PrestigeLvlUpDecorator._PrestigeLvlUpDecorator__onServerSettingsChange (Runtime class dictionary)
- notification.decorators.PrestigeLvlUpDecorator — DECLARES_METHOD → notification.decorators.PrestigeLvlUpDecorator._make (Runtime class dictionary)
- notification.decorators.PrestigeLvlUpDecorator — DECLARES_METHOD → notification.decorators.PrestigeLvlUpDecorator._updateButtonsState (Runtime class dictionary)
- notification.decorators.PrestigeLvlUpDecorator — DECLARES_METHOD → notification.decorators.PrestigeLvlUpDecorator.clear (Runtime class dictionary)
- notification.decorators.PrestigeLvlUpDecorator — INHERITS → notification.decorators.LockButtonMessageDecorator (Runtime class __bases__)
- notification.decorators.ProgressiveRewardDecorator — DECLARES_METHOD → notification.decorators.ProgressiveRewardDecorator._make (Runtime class dictionary)
- notification.decorators.ProgressiveRewardDecorator — DECLARES_METHOD → notification.decorators.ProgressiveRewardDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.decorators.ProgressiveRewardDecorator — DECLARES_METHOD → notification.decorators.ProgressiveRewardDecorator.getGroup (Runtime class dictionary)
- notification.decorators.ProgressiveRewardDecorator — DECLARES_METHOD → notification.decorators.ProgressiveRewardDecorator.getType (Runtime class dictionary)
- notification.decorators.ProgressiveRewardDecorator — DECLARES_METHOD → notification.decorators.ProgressiveRewardDecorator.update (Runtime class dictionary)
- notification.decorators.ProgressiveRewardDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators.RecruitReminderMessageDecorator — DECLARES_METHOD → notification.decorators.RecruitReminderMessageDecorator.getGroup (Runtime class dictionary)
- notification.decorators.RecruitReminderMessageDecorator — DECLARES_METHOD → notification.decorators.RecruitReminderMessageDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.RecruitReminderMessageDecorator — DECLARES_METHOD → notification.decorators.RecruitReminderMessageDecorator.getType (Runtime class dictionary)
- notification.decorators.RecruitReminderMessageDecorator — DECLARES_METHOD → notification.decorators.RecruitReminderMessageDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.RecruitReminderMessageDecorator — DECLARES_METHOD → notification.decorators.RecruitReminderMessageDecorator.update (Runtime class dictionary)
- notification.decorators.RecruitReminderMessageDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.SearchCriteria — DECLARES_METHOD → notification.decorators.SearchCriteria.clear (Runtime class dictionary)
- notification.decorators.SearchCriteria — DECLARES_METHOD → notification.decorators.SearchCriteria.getType (Runtime class dictionary)
- notification.decorators.SearchCriteria — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators.SeniorityAwardsDecorator — DECLARES_METHOD → notification.decorators.SeniorityAwardsDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.decorators.SeniorityAwardsDecorator — DECLARES_METHOD → notification.decorators.SeniorityAwardsDecorator.getGroup (Runtime class dictionary)
- notification.decorators.SeniorityAwardsDecorator — DECLARES_METHOD → notification.decorators.SeniorityAwardsDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.SeniorityAwardsDecorator — DECLARES_METHOD → notification.decorators.SeniorityAwardsDecorator.getType (Runtime class dictionary)
- notification.decorators.SeniorityAwardsDecorator — DECLARES_METHOD → notification.decorators.SeniorityAwardsDecorator.isPinned (Runtime class dictionary)
- notification.decorators.SeniorityAwardsDecorator — DECLARES_METHOD → notification.decorators.SeniorityAwardsDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.SeniorityAwardsDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- notification.decorators.VehSkillTreePerkAvailableDecorator — DECLARES_METHOD → notification.decorators.VehSkillTreePerkAvailableDecorator.getGroup (Runtime class dictionary)
- notification.decorators.VehSkillTreePerkAvailableDecorator — DECLARES_METHOD → notification.decorators.VehSkillTreePerkAvailableDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.VehSkillTreePerkAvailableDecorator — DECLARES_METHOD → notification.decorators.VehSkillTreePerkAvailableDecorator.getType (Runtime class dictionary)
- notification.decorators.VehSkillTreePerkAvailableDecorator — DECLARES_METHOD → notification.decorators.VehSkillTreePerkAvailableDecorator.isPinned (Runtime class dictionary)
- notification.decorators.VehSkillTreePerkAvailableDecorator — DECLARES_METHOD → notification.decorators.VehSkillTreePerkAvailableDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.VehSkillTreePerkAvailableDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.ViewEventType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.decorators.WGNCPopUpDecorator — DECLARES_METHOD → notification.decorators.WGNCPopUpDecorator._make (Runtime class dictionary)
- notification.decorators.WGNCPopUpDecorator — DECLARES_METHOD → notification.decorators.WGNCPopUpDecorator._makeButtonsLayout (Runtime class dictionary)
- notification.decorators.WGNCPopUpDecorator — DECLARES_METHOD → notification.decorators.WGNCPopUpDecorator.getGroup (Runtime class dictionary)
- notification.decorators.WGNCPopUpDecorator — DECLARES_METHOD → notification.decorators.WGNCPopUpDecorator.getOrder (Runtime class dictionary)
- notification.decorators.WGNCPopUpDecorator — DECLARES_METHOD → notification.decorators.WGNCPopUpDecorator.getSavedData (Runtime class dictionary)
- notification.decorators.WGNCPopUpDecorator — DECLARES_METHOD → notification.decorators.WGNCPopUpDecorator.getType (Runtime class dictionary)
- notification.decorators.WGNCPopUpDecorator — DECLARES_METHOD → notification.decorators.WGNCPopUpDecorator.update (Runtime class dictionary)
- notification.decorators.WGNCPopUpDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators.WinbackSelectableRewardReminderDecorator — DECLARES_METHOD → notification.decorators.WinbackSelectableRewardReminderDecorator._WinbackSelectableRewardReminderDecorator__makeEntity (Runtime class dictionary)
- notification.decorators.WinbackSelectableRewardReminderDecorator — DECLARES_METHOD → notification.decorators.WinbackSelectableRewardReminderDecorator._WinbackSelectableRewardReminderDecorator__makeSettings (Runtime class dictionary)
- notification.decorators.WinbackSelectableRewardReminderDecorator — DECLARES_METHOD → notification.decorators.WinbackSelectableRewardReminderDecorator.getGroup (Runtime class dictionary)
- notification.decorators.WinbackSelectableRewardReminderDecorator — DECLARES_METHOD → notification.decorators.WinbackSelectableRewardReminderDecorator.getType (Runtime class dictionary)
- notification.decorators.WinbackSelectableRewardReminderDecorator — DECLARES_METHOD → notification.decorators.WinbackSelectableRewardReminderDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators.WinbackSelectableRewardReminderDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- notification.decorators.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.decorators.XMPP_ITEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.decorators._ClanBaseDecorator — DECLARES_METHOD → notification.decorators._ClanBaseDecorator.clear (Runtime class dictionary)
- notification.decorators._ClanBaseDecorator — DECLARES_METHOD → notification.decorators._ClanBaseDecorator.getGroup (Runtime class dictionary)
- notification.decorators._ClanBaseDecorator — DECLARES_METHOD → notification.decorators._ClanBaseDecorator.getOrder (Runtime class dictionary)
- notification.decorators._ClanBaseDecorator — DECLARES_METHOD → notification.decorators._ClanBaseDecorator.getSavedData (Runtime class dictionary)
- notification.decorators._ClanBaseDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- notification.decorators._ClanDecorator — DECLARES_METHOD → notification.decorators._ClanDecorator._getButtonsStates (Runtime class dictionary)
- notification.decorators._ClanDecorator — DECLARES_METHOD → notification.decorators._ClanDecorator._getFormatter (Runtime class dictionary)
- notification.decorators._ClanDecorator — DECLARES_METHOD → notification.decorators._ClanDecorator._getTemplateId (Runtime class dictionary)
- notification.decorators._ClanDecorator — DECLARES_METHOD → notification.decorators._ClanDecorator._getText (Runtime class dictionary)
- notification.decorators._ClanDecorator — DECLARES_METHOD → notification.decorators._ClanDecorator._make (Runtime class dictionary)
- notification.decorators._ClanDecorator — DECLARES_METHOD → notification.decorators._ClanDecorator.update (Runtime class dictionary)
- notification.decorators._ClanDecorator — INHERITS → notification.decorators._ClanBaseDecorator (Runtime class __bases__)
- notification.decorators._ClanMultiDecorator — DECLARES_METHOD → notification.decorators._ClanMultiDecorator._getButtonsStates (Runtime class dictionary)
- notification.decorators._ClanMultiDecorator — INHERITS → notification.decorators._ClanDecorator (Runtime class __bases__)
- notification.decorators._ClanSingleDecorator — DECLARES_METHOD → notification.decorators._ClanSingleDecorator._getDefState (Runtime class dictionary)
- notification.decorators._ClanSingleDecorator — DECLARES_METHOD → notification.decorators._ClanSingleDecorator.setState (Runtime class dictionary)
- notification.decorators._ClanSingleDecorator — INHERITS → notification.decorators._ClanDecorator (Runtime class __bases__)
- notification.decorators._ClassBaseActionDecorator — DECLARES_METHOD → notification.decorators._ClassBaseActionDecorator._getName (Runtime class dictionary)
- notification.decorators._ClassBaseActionDecorator — DECLARES_METHOD → notification.decorators._ClassBaseActionDecorator._make (Runtime class dictionary)
- notification.decorators._ClassBaseActionDecorator — INHERITS → notification.decorators._ClanBaseDecorator (Runtime class __bases__)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator._make (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.clear (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.decrementCounterOnHidden (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.getButtonLayout (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.getCounterInfo (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.getEntity (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.getGroup (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.getID (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.getListVO (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.getOrder (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.getPopUpVO (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.getPriorityLevel (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.getSavedData (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.getSettings (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.getType (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.isAlert (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.isNotify (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.isOrderChanged (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.isPinned (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.onlyNCList (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.onlyPopUp (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.showAt (Runtime class dictionary)
- notification.decorators._NotificationDecorator — DECLARES_METHOD → notification.decorators._NotificationDecorator.update (Runtime class dictionary)
- notification.decorators._NotificationDecorator — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- notification.decorators.prbInvitesProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- notification.decorators.proto_getter — DECLARES_METHOD → notification.decorators.proto_getter.get (Runtime class dictionary)
- notification.decorators.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- notification.decorators — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- notification.decorators — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- notification.decorators — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- notification.decorators — IMPORTS → BigWorld (Runtime module namespace reference)
- notification.decorators — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- notification.decorators — IMPORTS → helpers.dependency (Runtime module namespace reference)
- notification.decorators — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- notification.decorators — IMPORTS → pet_system_common.pet_constants (Runtime module namespace reference)
- notification.decorators — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:34Z | runtime_introspection | Read-only REPL inventory: 744 symbols and 733 relationships.
