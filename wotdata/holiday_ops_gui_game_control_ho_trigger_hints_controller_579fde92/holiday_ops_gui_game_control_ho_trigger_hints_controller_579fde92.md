# holiday_ops.gui.game_control.ho_trigger_hints_controller runtime API

- Module: holiday_ops.gui.game_control.ho_trigger_hints_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:55Z
- Symbols: 175
- Resources: 0

## Runtime symbols

### holiday_ops.gui.game_control.ho_trigger_hints_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "Event", 
    "GuestsQuestsConfigHelper", 
    "GuestsQuestsTokens", 
    "HOObjects", 
    "HOTabBarChallengeView", 
    "HOWidgetTopMenu", 
    "HolidayOps", 
    "HolidayOpsTriggerHintsController", 
    "ICelebrityController", 
    "ICelebritySceneController", 
    "IFriendServiceController", 
    "IHolidayOpsController", 
    "IHolidayOpsTriggerHintsController", 
    "IItemsCache", 
    "IntEnum", 
    "SECONDS_IN_DAY", 
    "SyncDataKeys", 
    "TriggerHintsStates", 
    "ZERO_LEVEL", 
    "absolute_import", 
    "checkKeys", 
    "dependency", 
    "division", 
    "fillStringsArray", 
    "getHolidayOpsSetting", 
    "ho_time_utils", 
    "typing", 
    "viewitems"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_getGuestsActionQuests", 
    "_getTokensRewardCount", 
    "getAnimatedGuestQuests", 
    "getDecorationGuestQuests", 
    "getGuestNameByQuest", 
    "getGuestQuestByQuestID", 
    "getGuestsActionTokens", 
    "getHOGuestsQuestsConfig", 
    "getHOQuestsByGuest", 
    "getQuestActionToken", 
    "getQuestIndex", 
    "getQuestPrice", 
    "getQuestsIDs", 
    "getQuestsWithRewards", 
    "getStoryGuestQuests", 
    "hasAnyAvailableGuestQuest", 
    "hasQuestID", 
    "isQuestAvailable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper._getGuestsActionQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guestName", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper._getTokensRewardCount

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getAnimatedGuestQuests

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getDecorationGuestQuests

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getGuestNameByQuest

- Kind: method
- Signature: (cls, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getGuestQuestByQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getGuestsActionTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guestName", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getHOGuestsQuestsConfig

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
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

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getHOQuestsByGuest

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestActionToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "quest", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestIndex

- Kind: method
- Signature: (cls, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestPrice

- Kind: method
- Signature: (cls, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestsIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestsWithRewards

- Kind: method
- Signature: (cls, tokenIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getStoryGuestQuests

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.hasAnyAvailableGuestQuest

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.hasQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.isQuestAvailable

- Kind: method
- Signature: (cls, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTION_TOKEN_PREFIX", 
    "ECONOMIC_GUESTS_TOKENS", 
    "GUESTS_ALL", 
    "GUEST_A", 
    "GUEST_ALL_COMPLETED", 
    "GUEST_A_COMPLETED", 
    "GUEST_DEPENDENCIES", 
    "GUEST_TOKEN", 
    "TOKEN_SACK_OWNER", 
    "generateDefaultActionToken", 
    "getGuestCompletedTokenName", 
    "getUIActionIconID", 
    "isActionToken"
  ], 
  "bases": [
    "holiday_ops_common.settings.GuestsQuestsConsts"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.generateDefaultActionToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "guestName", 
      "actionType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.getGuestCompletedTokenName

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.getUIActionIconID

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.isActionToken

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HOObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HOTabBarChallengeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "GUEST_A", 
    "HEADQUARTERS", 
    "SACK_OWNER", 
    "TOURNAMENT", 
    "TOURNAMENT_COMPLETED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HOWidgetTopMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL_FRIEND_HANGAR", 
    "ALL_PLAYER_HANGAR", 
    "CHALLENGE", 
    "FRIENDS", 
    "FRIEND_CHALLENGE", 
    "FRIEND_GLADE", 
    "GIFT_MACHINE", 
    "GLADE", 
    "MARKETPLACE", 
    "REWARDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_HolidayOpsTriggerHintsController__celebrityController", 
    "_HolidayOpsTriggerHintsController__celebritySceneController", 
    "_HolidayOpsTriggerHintsController__challengeSidebarTriggerHints", 
    "_HolidayOpsTriggerHintsController__checkAnyRequirements", 
    "_HolidayOpsTriggerHintsController__checkForDecorationZonesRequirements", 
    "_HolidayOpsTriggerHintsController__checkForResourcesRequirements", 
    "_HolidayOpsTriggerHintsController__checkIsEnoughToBuy", 
    "_HolidayOpsTriggerHintsController__clear", 
    "_HolidayOpsTriggerHintsController__friendService", 
    "_HolidayOpsTriggerHintsController__gladeSidebarTriggerHints", 
    "_HolidayOpsTriggerHintsController__hoController", 
    "_HolidayOpsTriggerHintsController__initialize", 
    "_HolidayOpsTriggerHintsController__onDataUpdated", 
    "_HolidayOpsTriggerHintsController__onFriendHangarEnter", 
    "_HolidayOpsTriggerHintsController__onFriendHangarExit", 
    "_HolidayOpsTriggerHintsController__updateState", 
    "checkForGuestARequirements", 
    "checkForMarketplaceRequirements", 
    "checkForTournamentRequirements", 
    "getActiveMenuTabs", 
    "hide", 
    "onDisconnected", 
    "onLobbyInited", 
    "onStateChanged", 
    "setActiveSidebarTabs", 
    "triggerHintsState"
  ], 
  "bases": [
    "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__challengeSidebarTriggerHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkAnyRequirements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkForDecorationZonesRequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutResourceCheck"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkForResourcesRequirements

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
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

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkIsEnoughToBuy

- Kind: method
- Signature: (self, nextLevelDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextLevelDescr"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withFriends"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__gladeSidebarTriggerHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__onDataUpdated

- Kind: method
- Signature: (self, keys, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "keys", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__onFriendHangarEnter

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__onFriendHangarExit

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.checkForGuestARequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutResourceCheck"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.checkForMarketplaceRequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutHintSkippedCheck"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.checkForTournamentRequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutHintSkippedCheck"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.getActiveMenuTabs

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.setActiveSidebarTabs

- Kind: method
- Signature: (self, model, menuName, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "menuName", 
      "tabName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.triggerHintsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "doActionByCelebActionToken", 
    "getAllReceivedTokens", 
    "getAllTokens", 
    "getCompletedGuestQuestsCount", 
    "isGuestQuestCompleted", 
    "isGuestQuestsCompletedFully", 
    "onCelebActionTokenUpdated", 
    "onCelebCompletedTokensUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.doActionByCelebActionToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.getAllReceivedTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "guestNames", 
      "actionTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.getAllTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "guestNames", 
      "actionTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.getCompletedGuestQuestsCount

- Kind: method
- Signature: (self, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.isGuestQuestCompleted

- Kind: method
- Signature: (self, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guestQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.isGuestQuestsCompletedFully

- Kind: method
- Signature: (self, guestNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guestNames"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onQuestsUpdated", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.completedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.completedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.fullyCompletedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.fullyCompletedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.hasNewCompletedQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.isChallengeCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.isInChallengeView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.marathonQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.onEnterChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.onExitChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.quests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.questsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.tokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialResourceID", 
      "receivedResourceID", 
      "initialValue", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "checkForGuestARequirements", 
    "checkForMarketplaceRequirements", 
    "checkForTournamentRequirements", 
    "getActiveMenuTabs", 
    "hide", 
    "onStateChanged", 
    "setActiveSidebarTabs", 
    "triggerHintsState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.checkForGuestARequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutResourceCheck"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutHintSkippedCheck"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.checkForTournamentRequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutHintSkippedCheck"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.getActiveMenuTabs

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.setActiveSidebarTabs

- Kind: method
- Signature: (self, model, menuName, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "menuName", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.triggerHintsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache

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

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache", 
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

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache", 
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

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache", 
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

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache", 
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

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.SECONDS_IN_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.SyncDataKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "COMPLETED_GUEST_QUESTS", 
    "FRIEND_SLOTS", 
    "HANGAR_NAME_MASK", 
    "INVENTORY_TOYS", 
    "LEVEL", 
    "OBJECTS_LEVELS", 
    "PIGGY_BANK_ACTIVE_ITEM_INDEX", 
    "POINTS", 
    "PREV_HO_LEVEL", 
    "RESOURCE_COLLECTING", 
    "SELECTED_DISCOUNTS", 
    "SLOTS", 
    "STROKE_COUNT", 
    "TOY_COLLECTION", 
    "VEHICLE_BONUS_CHOICES", 
    "XP_BONUS_CHOICE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.TriggerHintsStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DECORATION_ZONES", 
    "GUESTA", 
    "MARKETPLACE", 
    "NONE", 
    "RESOURCES", 
    "TOURNAMENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ZERO_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.fillStringsArray

- Kind: function
- Signature: (strings, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "strings", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.getHolidayOpsSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/holiday_ops_helper.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.ho_trigger_hints_controller.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper._getGuestsActionQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper._getTokensRewardCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getAnimatedGuestQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getDecorationGuestQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getGuestNameByQuest (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getGuestQuestByQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getGuestsActionTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getHOGuestsQuestsConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getHOQuestsByGuest (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestIndex (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestPrice (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestsIDs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestsWithRewards (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getStoryGuestQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.hasAnyAvailableGuestQuest (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.hasQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.isQuestAvailable (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens — INHERITS → holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HOObjects — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HOTabBarChallengeView — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HOWidgetTopMenu — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__challengeSidebarTriggerHints (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkAnyRequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkForDecorationZonesRequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkForResourcesRequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkIsEnoughToBuy (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__gladeSidebarTriggerHints (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__initialize (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__onFriendHangarEnter (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__onFriendHangarExit (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__updateState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.checkForGuestARequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.checkForMarketplaceRequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.checkForTournamentRequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.getActiveMenuTabs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.hide (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.setActiveSidebarTabs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.triggerHintsState (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController — INHERITS → holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOps — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.doActionByCelebActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.checkForGuestARequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.checkForTournamentRequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.getActiveMenuTabs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.hide (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.setActiveSidebarTabs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.triggerHintsState (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.SyncDataKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.TriggerHintsStates — INHERITS → enum.IntEnum (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller — IMPORTS → Event (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_trigger_hints_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_trigger_hints_controller — IMPORTS → holiday_ops.helpers.ho_time_utils (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_trigger_hints_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:55Z | runtime_introspection | Read-only REPL inventory: 175 symbols and 174 relationships.
