# messenger.formatters.service_channel_helpers runtime API

- Module: messenger.formatters.service_channel_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:11Z
- Symbols: 106
- Resources: 0

## Runtime symbols

### messenger.formatters.service_channel_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BONUS_MERGERS", 
    "BattleTokensBonus", 
    "COLLECTION_ITEM_PREFIX_NAME", 
    "CustomizationNamesToTypes", 
    "DB_ID_TO_RECORD", 
    "DEFAULT_MESSAGE", 
    "EOL", 
    "IEventsCache", 
    "IItemsCache", 
    "MessageData", 
    "PM_BRANCH", 
    "TYPE_CHECKING", 
    "_CustomizationItemData", 
    "_logger", 
    "_mergeSelectableCrewbook", 
    "absolute_import", 
    "chain", 
    "dependency", 
    "extractLockedStyle", 
    "g_settings", 
    "getCustomizationItem", 
    "getCustomizationItemData", 
    "getDefaultMessage", 
    "getPMAdvancedOperationAndQuest", 
    "getPotapovQuestPopUps", 
    "getRewardsForBoxes", 
    "getRewardsForQuests", 
    "logging", 
    "makeIntCompactDescrByID", 
    "mergeRewards", 
    "namedtuple", 
    "parseTokenBonusCount", 
    "popCollectionEntitlements", 
    "viewitems"
  ]
}

### messenger.formatters.service_channel_helpers.BattleTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getUserName", 
    "eventsCache", 
    "formatValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### messenger.formatters.service_channel_helpers.BattleTokensBonus._getUserName

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.BattleTokensBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.BattleTokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.BattleTokensBonus.getWrappedEpicBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.BattleTokensBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.BattleTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.COLLECTION_ITEM_PREFIX_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.formatters.service_channel_helpers.DEFAULT_MESSAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.formatters.service_channel_helpers.EOL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.formatters.service_channel_helpers.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.service_channel_helpers.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

### messenger.formatters.service_channel_helpers.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

### messenger.formatters.service_channel_helpers.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

### messenger.formatters.service_channel_helpers.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

### messenger.formatters.service_channel_helpers.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

### messenger.formatters.service_channel_helpers.IItemsCache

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

### messenger.formatters.service_channel_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IItemsCache"
}

### messenger.formatters.service_channel_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IItemsCache", 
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

### messenger.formatters.service_channel_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IItemsCache", 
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

### messenger.formatters.service_channel_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IItemsCache"
}

### messenger.formatters.service_channel_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IItemsCache", 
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

### messenger.formatters.service_channel_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.IItemsCache", 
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

### messenger.formatters.service_channel_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IItemsCache"
}

### messenger.formatters.service_channel_helpers.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.formatters.service_channel_helpers.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.MessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.MessageData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers.MessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.formatters.service_channel_helpers.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.MessageData"
}

### messenger.formatters.service_channel_helpers.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.MessageData"
}

### messenger.formatters.service_channel_helpers.PM_BRANCH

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

### messenger.formatters.service_channel_helpers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### messenger.formatters.service_channel_helpers._CustomizationItemData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_CustomizationItemData(guiItemType, userName)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "guiItemType", 
    "userName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.formatters.service_channel_helpers._CustomizationItemData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers._CustomizationItemData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers._CustomizationItemData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _CustomizationItemData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers._CustomizationItemData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers._CustomizationItemData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _CustomizationItemData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.formatters.service_channel_helpers._CustomizationItemData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.formatters.service_channel_helpers._CustomizationItemData.guiItemType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers._CustomizationItemData"
}

### messenger.formatters.service_channel_helpers._CustomizationItemData.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers._CustomizationItemData"
}

### messenger.formatters.service_channel_helpers._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### messenger.formatters.service_channel_helpers._mergeSelectableCrewbook

- Kind: function
- Signature: (resultRewards, bonusName, bonusValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "resultRewards", 
      "bonusName", 
      "bonusValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.service_channel_helpers.extractLockedStyle

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.getCustomizationItem

- Kind: function
- Signature: (itemId, customizationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemId", 
      "customizationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.getCustomizationItemData

- Kind: function
- Signature: (itemId, customizationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemId", 
      "customizationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.getDefaultMessage

- Kind: function
- Signature: (normal=, bold=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "normal", 
      "bold"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.getPMAdvancedOperationAndQuest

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

### messenger.formatters.service_channel_helpers.getPotapovQuestPopUps

- Kind: function
- Signature: (message, isQuestOfThisGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "message", 
      "isQuestOfThisGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.getRewardsForBoxes

- Kind: function
- Signature: (message, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "message", 
      "boxIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.getRewardsForQuests

- Kind: function
- Signature: (message, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "message", 
      "questIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.makeIntCompactDescrByID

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

### messenger.formatters.service_channel_helpers.mergeRewards

- Kind: function
- Signature: (resultRewards, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "resultRewards", 
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.formatters.service_channel_helpers.parseTokenBonusCount

- Kind: function
- Signature: (bonus, tokenName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "tokenName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.popCollectionEntitlements

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.service_channel_helpers.viewitems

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

- messenger.formatters.service_channel_helpers.BattleTokensBonus — DECLARES_METHOD → messenger.formatters.service_channel_helpers.BattleTokensBonus._getUserName (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.BattleTokensBonus — DECLARES_METHOD → messenger.formatters.service_channel_helpers.BattleTokensBonus.formatValue (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.BattleTokensBonus — DECLARES_METHOD → messenger.formatters.service_channel_helpers.BattleTokensBonus.getWrappedEpicBonusList (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.BattleTokensBonus — DECLARES_METHOD → messenger.formatters.service_channel_helpers.BattleTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.BattleTokensBonus — DECLARES_METHOD → messenger.formatters.service_channel_helpers.BattleTokensBonus.isShowInGUI (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.BattleTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.clear (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.fini (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getActions (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getEvents (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getGroups (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.init (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.start (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.stop (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IEventsCache.update (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_PROPERTY → messenger.formatters.service_channel_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_PROPERTY → messenger.formatters.service_channel_helpers.IEventsCache.isStarted (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_PROPERTY → messenger.formatters.service_channel_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_PROPERTY → messenger.formatters.service_channel_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IEventsCache — DECLARES_PROPERTY → messenger.formatters.service_channel_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.service_channel_helpers.IItemsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IItemsCache.fini (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IItemsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IItemsCache.init (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IItemsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IItemsCache — DECLARES_METHOD → messenger.formatters.service_channel_helpers.IItemsCache.update (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IItemsCache — DECLARES_PROPERTY → messenger.formatters.service_channel_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IItemsCache — DECLARES_PROPERTY → messenger.formatters.service_channel_helpers.IItemsCache.items (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IItemsCache — DECLARES_PROPERTY → messenger.formatters.service_channel_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- messenger.formatters.service_channel_helpers.MessageData — DECLARES_METHOD → messenger.formatters.service_channel_helpers.MessageData._asdict (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.MessageData — DECLARES_METHOD → messenger.formatters.service_channel_helpers.MessageData._make (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.MessageData — DECLARES_METHOD → messenger.formatters.service_channel_helpers.MessageData._replace (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.MessageData — DECLARES_PROPERTY → messenger.formatters.service_channel_helpers.MessageData.data (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.MessageData — DECLARES_PROPERTY → messenger.formatters.service_channel_helpers.MessageData.settings (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.formatters.service_channel_helpers.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- messenger.formatters.service_channel_helpers._CustomizationItemData — DECLARES_METHOD → messenger.formatters.service_channel_helpers._CustomizationItemData._asdict (Runtime class dictionary)
- messenger.formatters.service_channel_helpers._CustomizationItemData — DECLARES_METHOD → messenger.formatters.service_channel_helpers._CustomizationItemData._make (Runtime class dictionary)
- messenger.formatters.service_channel_helpers._CustomizationItemData — DECLARES_METHOD → messenger.formatters.service_channel_helpers._CustomizationItemData._replace (Runtime class dictionary)
- messenger.formatters.service_channel_helpers._CustomizationItemData — DECLARES_PROPERTY → messenger.formatters.service_channel_helpers._CustomizationItemData.guiItemType (Runtime property descriptor)
- messenger.formatters.service_channel_helpers._CustomizationItemData — DECLARES_PROPERTY → messenger.formatters.service_channel_helpers._CustomizationItemData.userName (Runtime property descriptor)
- messenger.formatters.service_channel_helpers._CustomizationItemData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.formatters.service_channel_helpers.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.service_channel_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- messenger.formatters.service_channel_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.formatters.service_channel_helpers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:11Z | runtime_introspection | Read-only REPL inventory: 106 symbols and 88 relationships.
