# gui.server_events.EventsCache runtime API

- Module: gui.server_events.EventsCache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:14Z
- Symbols: 639
- Resources: 0

## Runtime symbols

### gui.server_events.EventsCache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "ACHIEVEMENT_BLOCK", 
    "ACTION_MODIFIER_TYPE", 
    "ACTION_SECTION_TYPE", 
    "AsyncReturn", 
    "BigWorld", 
    "DefaultQuestMaker", 
    "EVENT_CLIENT_DATA", 
    "EVENT_TYPE", 
    "EventManager", 
    "EventsCache", 
    "GUI_ITEM_TYPE", 
    "IBattleMattersController", 
    "IBattleRoyaleController", 
    "IEpicBattleMetaGameController", 
    "IEventsCache", 
    "ILobbyContext", 
    "IRankedBattlesController", 
    "IRaresCache", 
    "LOG_DEBUG", 
    "MotiveQuest", 
    "PERSONAL_MISSIONS_XML_PATH", 
    "PM_BRANCH", 
    "PersonalMissionsCache", 
    "Prefetcher", 
    "Quest", 
    "QuestsProgressRequester", 
    "SafeEvent", 
    "ServerEventAbstract", 
    "_DailyQuestsData", 
    "_ProgressiveReward", 
    "_WeeklyQuestsData", 
    "_motiveQuestMaker", 
    "aei", 
    "await_callback", 
    "clearModifiersCache", 
    "collectQuestBuilders", 
    "collectSpecialQuestsCheckers", 
    "createAction", 
    "createQuest", 
    "customization_quests", 
    "defaultdict", 
    "dependency", 
    "findFirst", 
    "first", 
    "g_playerEvents", 
    "getEventsData", 
    "getLinkedActionID", 
    "getRerollTimeout", 
    "getTypeOfCompactDescr", 
    "getWeeklyRerollTimeout", 
    "isBattleMattersQuestID", 
    "isBattleRoyale", 
    "isDailyEpic", 
    "isMapsTraining", 
    "isMarathon", 
    "isPremium", 
    "isRankedDaily", 
    "isRankedPlatform", 
    "isSuitableForPM", 
    "math", 
    "motivation_quests", 
    "namedtuple", 
    "nations", 
    "quests_caches", 
    "readQuestsFromFile", 
    "static_quests", 
    "sys", 
    "time_utils", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.server_events.EventsCache.ACHIEVEMENT_BLOCK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

### gui.server_events.EventsCache.ACTION_MODIFIER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABILITY", 
    "DISCOUNT", 
    "RENT", 
    "SELLING"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.server_events.EventsCache.ACTION_SECTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "ALL_BOOSTERS", 
    "BOOSTER", 
    "CUSTOMIZATION", 
    "ECONOMICS", 
    "ITEM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.server_events.EventsCache.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.server_events.EventsCache.DefaultQuestMaker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.EventsCache.EVENT_CLIENT_DATA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACTION", 
    "ACTION_ENTITIES", 
    "ACTION_ENTITIES_REV", 
    "ACTION_REV", 
    "ANNOUNCED_ACTION_DATA", 
    "ANNOUNCED_ACTION_DATA_REV", 
    "DAILY_QUESTS", 
    "DAILY_QUESTS_REV", 
    "FALLOUT", 
    "FALLOUT_REV", 
    "FEATURES_SWITCH", 
    "FEATURES_SWITCH_REV", 
    "INGAME_EVENTS", 
    "INGAME_EVENTS_REV", 
    "NOTIFICATIONS", 
    "NOTIFICATIONS_REV", 
    "NUMBER_OF_ANNOUNCED_ACTIONS_STEPS", 
    "OFFER", 
    "OFFER_REV", 
    "PERSONAL_QUEST", 
    "PERSONAL_QUEST_REV", 
    "QUEST", 
    "QUEST_REV", 
    "REVISION", 
    "SQUAD_BONUSES", 
    "SQUAD_BONUSES_REV", 
    "WEEKLY_QUESTS", 
    "WEEKLY_QUESTS_REV"
  ], 
  "bases": []
}

### gui.server_events.EventsCache.EVENT_CLIENT_DATA.REVISION

- Kind: method
- Signature: (id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EVENT_CLIENT_DATA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "id"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 3969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### gui.server_events.EventsCache.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.EventsCache.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.EventManager"
}

### gui.server_events.EventsCache.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 102, 
  "attribute_names": [
    "USER_QUESTS", 
    "_EventsCache__battleRoyaleController", 
    "_EventsCache__clearCache", 
    "_EventsCache__clearInvalidateCallback", 
    "_EventsCache__clearQuestsItemsCache", 
    "_EventsCache__convertQuests2actions", 
    "_EventsCache__epicController", 
    "_EventsCache__getActionsData", 
    "_EventsCache__getActionsEntitiesData", 
    "_EventsCache__getAnnouncedActions", 
    "_EventsCache__getCommonQuestsIterator", 
    "_EventsCache__getDailyQuestsData", 
    "_EventsCache__getDailyQuestsIterator", 
    "_EventsCache__getEventsData", 
    "_EventsCache__getPersonalMissionsHiddenQuests", 
    "_EventsCache__getPersonalQuestsData", 
    "_EventsCache__getQuestsData", 
    "_EventsCache__getUnitData", 
    "_EventsCache__getUnitRestrictions", 
    "_EventsCache__getUnitXpFactors", 
    "_EventsCache__getWeeklyQuestsData", 
    "_EventsCache__getWeeklyQuestsIterator", 
    "_EventsCache__invalidateCompensations", 
    "_EventsCache__invalidateData", 
    "_EventsCache__loadInvalidateCallback", 
    "_EventsCache__onDailyQuestsInfoChange", 
    "_EventsCache__onInvalidateNearestQuests", 
    "_EventsCache__onLockedQuestsChanged", 
    "_EventsCache__onServerSettingsChange", 
    "_EventsCache__onWeeklyQuestsInfoChange", 
    "_EventsCache__syncActionsWithQuests", 
    "_getActions", 
    "_getActionsGroups", 
    "_getCachedQuest", 
    "_getDailyQuests", 
    "_getQuests", 
    "_getQuestsGroups", 
    "_makeAction", 
    "_makeQuest", 
    "_makeQuestsRelations", 
    "battle_matters", 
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
    "lobbyContext", 
    "prefetcher", 
    "questsProgress", 
    "rankedController", 
    "rareAchievesCache", 
    "requestQuestProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync", 
    "weeklyQuests"
  ], 
  "bases": [
    "skeletons.gui.server_events.IEventsCache"
  ]
}

### gui.server_events.EventsCache.EventsCache._EventsCache__clearCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__clearInvalidateCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__clearQuestsItemsCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__convertQuests2actions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getActionsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getActionsEntitiesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getCommonQuestsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getDailyQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getDailyQuestsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getEventsData

- Kind: method
- Signature: (cls, eventsTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventsTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getPersonalMissionsHiddenQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getPersonalQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getUnitData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getUnitRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getUnitXpFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getWeeklyQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getWeeklyQuestsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__invalidateCompensations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__invalidateData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__loadInvalidateCallback

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "duration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__onDailyQuestsInfoChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__onInvalidateNearestQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__onLockedQuestsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__onServerSettingsChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__onWeeklyQuestsInfoChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._EventsCache__syncActionsWithQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._getActionsGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._getCachedQuest

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "makeRelations", 
      "specialQuestsGroup"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._getQuestsGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._makeAction

- Kind: method
- Signature: (self, aID, aData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "aID", 
      "aData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache._makeQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "qID", 
      "qData", 
      "maker"
    ], 
    "code_flags": 75, 
    "defaults": [
      "<default:gui.server_events.EventsCache.DefaultQuestMaker>"
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.server_events.EventsCache.EventsCache._makeQuestsRelations

- Kind: method
- Signature: (cls, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "quests"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 3, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 3, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 3, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.requestQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.EventsCache.update

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache", 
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

### gui.server_events.EventsCache.EventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.weeklyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.GUI_ITEM_TYPE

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

### gui.server_events.EventsCache.IBattleMattersController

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

### gui.server_events.EventsCache.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController", 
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

### gui.server_events.EventsCache.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.server_events.EventsCache.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isModeSelector"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSubModeID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "updateNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "parent", 
      "guiLoader"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IEventsCache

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

### gui.server_events.EventsCache.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache", 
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

### gui.server_events.EventsCache.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.ILobbyContext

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

### gui.server_events.EventsCache.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext", 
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

### gui.server_events.EventsCache.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.server_events.EventsCache.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankChangeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftRequiredBorder", 
      "rightRequiredBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "currentProgress", 
      "lastProgress", 
      "maxProgress", 
      "shields", 
      "lastShields", 
      "isBonusBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLoser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLoser", 
      "stepDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rankedInfo", 
      "questsProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRaresCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getAchievementImageUrl", 
    "getConditions", 
    "getDescription", 
    "getHeroInfo", 
    "getImageData", 
    "getTitle", 
    "isLocallyLoaded", 
    "onImageReceived", 
    "onTextReceived", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.EventsCache.IRaresCache.getAchievementImageUrl

- Kind: method
- Signature: (self, imgType, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "imgType", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRaresCache.getConditions

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRaresCache.getDescription

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRaresCache.getHeroInfo

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRaresCache.getImageData

- Kind: method
- Signature: (self, imgType, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "imgType", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRaresCache.getTitle

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRaresCache.isLocallyLoaded

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.IRaresCache.request

- Kind: method
- Signature: (self, listOfIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listOfIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.EventsCache.MotiveQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getAwardMsg", 
    "getDescription", 
    "getGroupID", 
    "getParents", 
    "getRequirementsStr", 
    "getTips", 
    "getUserName"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

### gui.server_events.EventsCache.MotiveQuest.getAwardMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.MotiveQuest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.MotiveQuest.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.MotiveQuest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.MotiveQuest.getGroupID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.MotiveQuest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.MotiveQuest.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.MotiveQuest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.MotiveQuest.getRequirementsStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.MotiveQuest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1929, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.MotiveQuest.getTips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.MotiveQuest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.MotiveQuest.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.MotiveQuest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PERSONAL_MISSIONS_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.EventsCache.PM_BRANCH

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

### gui.server_events.EventsCache.PersonalMissionsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "_PersonalMissionsCache__cacheQuestRequirement", 
    "_PersonalMissionsCache__clearCaches", 
    "_PersonalMissionsCache__lobbyContext", 
    "_PersonalMissionsCache__makeCampaign", 
    "_PersonalMissionsCache__makeOperation", 
    "_PersonalMissionsCache__makeQuest", 
    "_PersonalMissionsCache__onSettingsCacheSynced", 
    "_PersonalMissionsCache__settingsCache", 
    "_PersonalMissionsCache__settingsCore", 
    "_PersonalMissionsCache__tryToPreserveInitialFreeAwardSheetsCount", 
    "_PersonalMissionsCache__updateVehLevelRestrictions", 
    "_PersonalMissionsCache__updateVehRequirementsCache", 
    "fini", 
    "getActiveCampaigns", 
    "getActiveOperations", 
    "getActualQuests", 
    "getAllCampaigns", 
    "getAllOperations", 
    "getAllQuests", 
    "getAllSelectedQuests", 
    "getAllTokens", 
    "getCampaignsForBranch", 
    "getDisabledPMOperations", 
    "getFreeTokensCount", 
    "getIncompleteOperation", 
    "getLastActiveOperationID", 
    "getOperationPmPointsData", 
    "getOperationsForBranch", 
    "getPawnedTokensCount", 
    "getQuestsForBranch", 
    "getQuestsProgress", 
    "getSelectedQuestsForBranch", 
    "getStartedOperations", 
    "getTokensForBranch", 
    "getVehicleLevelRestrictions", 
    "hasQuestsForReward", 
    "hasQuestsForSelect", 
    "hasVehicleForQuests", 
    "init", 
    "isBranchWithAwardListActive", 
    "isBranchWithoutAwardListActive", 
    "isCampaignActive", 
    "isEnabled", 
    "isQuestsProgressSynced", 
    "isWithoutAwardListBranchActivated", 
    "itemsCache", 
    "mayPawnQuest", 
    "questsProgressRequest", 
    "stop", 
    "update", 
    "updateDisabledStateForQuests"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__cacheQuestRequirement

- Kind: method
- Signature: (self, branch, q, invVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "branch", 
      "q", 
      "invVehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__clearCaches

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__makeCampaign

- Kind: method
- Signature: (self, branch, campaignID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branch", 
      "campaignID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__makeOperation

- Kind: method
- Signature: (self, branch, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branch", 
      "operationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__makeQuest

- Kind: method
- Signature: (self, branch, questData, pmID, campaignID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "branch", 
      "questData", 
      "pmID", 
      "campaignID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__onSettingsCacheSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__tryToPreserveInitialFreeAwardSheetsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__updateVehLevelRestrictions

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__updateVehRequirementsCache

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getActiveCampaigns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getActiveOperations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branches"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getActualQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "branch", 
      "operationNumber", 
      "withCompleted"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getAllCampaigns

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branches"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getAllOperations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branches"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branches"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getAllSelectedQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getAllTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getCampaignsForBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getDisabledPMOperations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branches"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getFreeTokensCount

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getIncompleteOperation

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getLastActiveOperationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getOperationPmPointsData

- Kind: method
- Signature: (self, branch, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branch", 
      "operationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getOperationsForBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getPawnedTokensCount

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getQuestsForBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getQuestsProgress

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getSelectedQuestsForBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getStartedOperations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branches"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getTokensForBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.getVehicleLevelRestrictions

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.hasQuestsForReward

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.hasQuestsForSelect

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.hasVehicleForQuests

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.isBranchWithAwardListActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.isBranchWithoutAwardListActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.isCampaignActive

- Kind: method
- Signature: (self, branchName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branchName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.isEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.isQuestsProgressSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.isWithoutAwardListBranchActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.mayPawnQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.questsProgressRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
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

### gui.server_events.EventsCache.PersonalMissionsCache.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventsCache", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.PersonalMissionsCache.updateDisabledStateForQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Prefetcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ask", 
    "clear", 
    "demand", 
    "fini", 
    "getMissionDecoration", 
    "getTokenDetailedInfo", 
    "getTokenImage", 
    "getTokenInfo", 
    "init", 
    "isTokenOnSale", 
    "lobbyContext"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.EventsCache.Prefetcher.ask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/prefetcher.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Prefetcher.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/prefetcher.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Prefetcher.demand

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher", 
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

### gui.server_events.EventsCache.Prefetcher.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/prefetcher.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Prefetcher.getMissionDecoration

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "decorationID", 
      "size", 
      "protocol"
    ], 
    "code_flags": 67, 
    "defaults": [
      "img://"
    ], 
    "filename": "scripts/client/gui/server_events/prefetcher.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Prefetcher.getTokenDetailedInfo

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/prefetcher.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Prefetcher.getTokenImage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "styleID", 
      "size", 
      "protocol"
    ], 
    "code_flags": 67, 
    "defaults": [
      "img://"
    ], 
    "filename": "scripts/client/gui/server_events/prefetcher.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Prefetcher.getTokenInfo

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/prefetcher.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Prefetcher.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/prefetcher.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Prefetcher.isTokenOnSale

- Kind: method
- Signature: (self, tokenWebID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenWebID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/prefetcher.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "_Quest__checkGroupedCompletion", 
    "_Quest__getVehicleStyleBonuses", 
    "_Quest__linkedActions", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_bonusDecorator", 
    "_checkConditions", 
    "_checkVehicleConditions", 
    "_children", 
    "_conditions", 
    "_data", 
    "_groupID", 
    "_id", 
    "_meta", 
    "_parents", 
    "_parentsName", 
    "_progress", 
    "accountReqs", 
    "bonusCond", 
    "eventsCache", 
    "getBonusCount", 
    "getBonuses", 
    "getChildren", 
    "getCompensation", 
    "getConditionsDescription", 
    "getGroupType", 
    "getParents", 
    "getParentsName", 
    "getProgressData", 
    "getProgressExpiryTime", 
    "getRawBonuses", 
    "getSuitableVehicles", 
    "getUserType", 
    "hasBonusType", 
    "hasPremIGRVehBonus", 
    "isAvailable", 
    "isCompensationPossible", 
    "isCompleted", 
    "isCompletedByGroup", 
    "itemsCache", 
    "linkedActions", 
    "lobbyContext", 
    "postBattleCond", 
    "postBattleInfo", 
    "preBattleCond", 
    "setChildren", 
    "setParents", 
    "setParentsName", 
    "shouldBeShown", 
    "showMissionAction", 
    "vehicleReqs"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

### gui.server_events.EventsCache.Quest._Quest__checkGroupedCompletion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "values", 
      "progress", 
      "bonusLimit", 
      "keyMaker"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest._Quest__getVehicleStyleBonuses

- Kind: method
- Signature: (vehiclesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest._bonusDecorator

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest._checkVehicleConditions

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.getBonusCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupByKey", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "bonusName", 
      "isCompensation", 
      "bonusData", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.getChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.getCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.getConditionsDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.getGroupType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.getParentsName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.getProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.getProgressExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.getRawBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.getSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.hasBonusType

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.hasPremIGRVehBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.isCompensationPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.isCompletedByGroup

- Kind: method
- Signature: (self, groupByKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupByKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.linkedActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.postBattleInfo

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.setChildren

- Kind: method
- Signature: (self, children)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "children"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.setParents

- Kind: method
- Signature: (self, parents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parents"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.setParentsName

- Kind: method
- Signature: (self, parentsName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parentsName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.shouldBeShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.Quest.showMissionAction

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.QuestsProgressRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DefaultFuncKey", 
    "_QuestsProgressRequester__getQuestsRewards", 
    "_preprocessValidData", 
    "addFilterFunc", 
    "clear", 
    "getLastViewedProgress", 
    "getQuestCompletionChanged", 
    "getQuestProgress", 
    "getQuestsData", 
    "hasQuestDelayedRewards", 
    "hasQuestProgressed", 
    "markQuestProgressAsViewed"
  ], 
  "bases": [
    "gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester"
  ]
}

### gui.server_events.EventsCache.QuestsProgressRequester._QuestsProgressRequester__getQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.QuestsProgressRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.QuestsProgressRequester.addFilterFunc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "DefaultFunc"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.QuestsProgressRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.QuestsProgressRequester.getLastViewedProgress

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.QuestsProgressRequester.getQuestCompletionChanged

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.QuestsProgressRequester.getQuestProgress

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.QuestsProgressRequester.getQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.QuestsProgressRequester.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.QuestsProgressRequester.hasQuestProgressed

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.QuestsProgressRequester.markQuestProgressAsViewed

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.SafeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

### gui.server_events.EventsCache.ServerEventAbstract

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "_ServerEventAbstract__isForCurrentPeriphery", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkConditions", 
    "_checkVehicleConditions", 
    "_connectionMgr", 
    "_data", 
    "_getTokenSaleState", 
    "_groupID", 
    "_id", 
    "getActiveTimeIntervals", 
    "getBonuses", 
    "getData", 
    "getDescription", 
    "getFinishTime", 
    "getFinishTimeLeft", 
    "getFinishTimeRaw", 
    "getFinishTimeRawInUTC", 
    "getGroupID", 
    "getID", 
    "getIconID", 
    "getNearestActivityTimeLeft", 
    "getNotificationText", 
    "getParents", 
    "getParentsName", 
    "getPriority", 
    "getStartTime", 
    "getStartTimeLeft", 
    "getStartTimeRaw", 
    "getTimeFromStartTillNow", 
    "getType", 
    "getUserName", 
    "getUserType", 
    "getWeekDays", 
    "hasPremIGRVehBonus", 
    "isAvailable", 
    "isCompleted", 
    "isGuiDisabled", 
    "isHidden", 
    "isIGR", 
    "isOutOfDate", 
    "isRawAvailable", 
    "isShowedPostBattle", 
    "isStarted", 
    "isTokensOnSale", 
    "isTokensOnSaleDynamic", 
    "isValidVehicleCondition", 
    "setGroupID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.EventsCache.ServerEventAbstract._ServerEventAbstract__isForCurrentPeriphery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract._checkVehicleConditions

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract._getTokenSaleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getActiveTimeIntervals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusName", 
      "isCompensation"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getFinishTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getFinishTimeRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getFinishTimeRawInUTC

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getGroupID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getIconID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getNearestActivityTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getNotificationText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getParentsName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getStartTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getStartTimeRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getTimeFromStartTillNow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.getWeekDays

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.hasPremIGRVehBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.isGuiDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.isIGR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.isOutOfDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.isRawAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.isShowedPostBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.isTokensOnSale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.isTokensOnSaleDynamic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.isValidVehicleCondition

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.ServerEventAbstract.setGroupID

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache._DailyQuestsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_lastReroll", 
    "getLastRerollTimestamp", 
    "getNextAvailableRerollTimestamp", 
    "isRerollInCooldown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.EventsCache._DailyQuestsData.getLastRerollTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache._DailyQuestsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache._DailyQuestsData.getNextAvailableRerollTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache._DailyQuestsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache._DailyQuestsData.isRerollInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache._DailyQuestsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache._ProgressiveReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ProgressiveReward(currentStep, probability, maxSteps)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currentStep", 
    "maxSteps", 
    "probability"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.server_events.EventsCache._ProgressiveReward._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache._ProgressiveReward", 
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

### gui.server_events.EventsCache._ProgressiveReward._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ProgressiveReward object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache._ProgressiveReward", 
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

### gui.server_events.EventsCache._ProgressiveReward._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ProgressiveReward object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache._ProgressiveReward", 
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

### gui.server_events.EventsCache._ProgressiveReward.currentStep

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache._ProgressiveReward"
}

### gui.server_events.EventsCache._ProgressiveReward.maxSteps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache._ProgressiveReward"
}

### gui.server_events.EventsCache._ProgressiveReward.probability

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache._ProgressiveReward"
}

### gui.server_events.EventsCache._WeeklyQuestsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getNextAvailableRerollTimestamp", 
    "rerolls"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.EventsCache._WeeklyQuestsData.getNextAvailableRerollTimestamp

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache._WeeklyQuestsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache._WeeklyQuestsData.rerolls

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache._WeeklyQuestsData"
}

### gui.server_events.EventsCache._motiveQuestMaker

- Kind: function
- Signature: (qID, qData, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "qID", 
      "qData", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.aei

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIONS_SECTION_NAME", 
    "ACTION_NAME_IDX", 
    "ACTION_STEP_IDX", 
    "AFFECTED_ACTIONS_IDX", 
    "ENTITIES_SECTION_NAME", 
    "STEPS_SECTION_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.EventsCache.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.clearModifiersCache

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
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.collectQuestBuilders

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
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.collectSpecialQuestsCheckers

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
    "first_line": 1272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.createAction

- Kind: function
- Signature: (eventType, aID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "eventType", 
      "aID", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 2131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.createQuest

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "builders", 
      "questType", 
      "qID", 
      "data", 
      "progress", 
      "expiryTime"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 2123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.server_events.EventsCache.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.first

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

### gui.server_events.EventsCache.g_playerEvents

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

### gui.server_events.EventsCache.getEventsData

- Kind: function
- Signature: (eventsTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventsTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.getLinkedActionID

- Kind: function
- Signature: (groupID, actions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupID", 
      "actions"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/formatters.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.getRerollTimeout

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

### gui.server_events.EventsCache.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.getWeeklyRerollTimeout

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

### gui.server_events.EventsCache.isBattleMattersQuestID

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.isBattleRoyale

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.isDailyEpic

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.isMapsTraining

- Kind: function
- Signature: (groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "groupID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.isMarathon

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.isPremium

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.isRankedDaily

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.isRankedPlatform

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.isSuitableForPM

- Kind: function
- Signature: (diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.namedtuple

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

### gui.server_events.EventsCache.readQuestsFromFile

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "filePath", 
      "eventType", 
      "auxData"
    ], 
    "code_flags": 16483, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/quest_cache_helpers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.EventsCache.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.server_events.EventsCache.ACTION_MODIFIER_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.EventsCache.ACTION_SECTION_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.EventsCache.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.server_events.EventsCache.DefaultQuestMaker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.EVENT_CLIENT_DATA — DECLARES_METHOD → gui.server_events.EventsCache.EVENT_CLIENT_DATA.REVISION (Runtime class dictionary)
- gui.server_events.EventsCache.EventManager — DECLARES_METHOD → gui.server_events.EventsCache.EventManager.clear (Runtime class dictionary)
- gui.server_events.EventsCache.EventManager — DECLARES_METHOD → gui.server_events.EventsCache.EventManager.register (Runtime class dictionary)
- gui.server_events.EventsCache.EventManager — DECLARES_PROPERTY → gui.server_events.EventsCache.EventManager.hasAnyListener (Runtime property descriptor)
- gui.server_events.EventsCache.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__clearCache (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__clearInvalidateCallback (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__clearQuestsItemsCache (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__convertQuests2actions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__getActionsData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__getActionsEntitiesData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__getAnnouncedActions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__getCommonQuestsIterator (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__getDailyQuestsData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__getDailyQuestsIterator (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__getEventsData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__getPersonalMissionsHiddenQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__getPersonalQuestsData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__getQuestsData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__getUnitData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__getUnitRestrictions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__getUnitXpFactors (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__getWeeklyQuestsData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__getWeeklyQuestsIterator (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__invalidateCompensations (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__invalidateData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__loadInvalidateCallback (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__onDailyQuestsInfoChange (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__onInvalidateNearestQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__onLockedQuestsChanged (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__onServerSettingsChange (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__onWeeklyQuestsInfoChange (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._EventsCache__syncActionsWithQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._getActions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._getActionsGroups (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._getCachedQuest (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._getDailyQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._getQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._getQuestsGroups (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._makeAction (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._makeQuest (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache._makeQuestsRelations (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.clear (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.fini (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getActions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getEvents (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getGroups (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.init (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.requestQuestProgress (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.start (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.stop (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_METHOD → gui.server_events.EventsCache.EventsCache.update (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache — DECLARES_PROPERTY → gui.server_events.EventsCache.EventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.EventsCache.EventsCache — DECLARES_PROPERTY → gui.server_events.EventsCache.EventsCache.isStarted (Runtime property descriptor)
- gui.server_events.EventsCache.EventsCache — DECLARES_PROPERTY → gui.server_events.EventsCache.EventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.EventsCache.EventsCache — DECLARES_PROPERTY → gui.server_events.EventsCache.EventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.EventsCache.EventsCache — DECLARES_PROPERTY → gui.server_events.EventsCache.EventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.EventsCache.EventsCache — DECLARES_PROPERTY → gui.server_events.EventsCache.EventsCache.weeklyQuests (Runtime property descriptor)
- gui.server_events.EventsCache.EventsCache — INHERITS → skeletons.gui.server_events.IEventsCache (Runtime class __bases__)
- gui.server_events.EventsCache.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.fini (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.init (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.isActive (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController — DECLARES_PROPERTY → gui.server_events.EventsCache.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.server_events.EventsCache.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_METHOD → gui.server_events.EventsCache.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController — DECLARES_PROPERTY → gui.server_events.EventsCache.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.server_events.EventsCache.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.server_events.EventsCache.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_METHOD → gui.server_events.EventsCache.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.server_events.EventsCache.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.server_events.EventsCache.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.init (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.start (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_METHOD → gui.server_events.EventsCache.IEventsCache.update (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache — DECLARES_PROPERTY → gui.server_events.EventsCache.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.EventsCache.IEventsCache — DECLARES_PROPERTY → gui.server_events.EventsCache.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.EventsCache.IEventsCache — DECLARES_PROPERTY → gui.server_events.EventsCache.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.EventsCache.IEventsCache — DECLARES_PROPERTY → gui.server_events.EventsCache.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.EventsCache.IEventsCache — DECLARES_PROPERTY → gui.server_events.EventsCache.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.EventsCache.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.clear (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.update (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_METHOD → gui.server_events.EventsCache.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_PROPERTY → gui.server_events.EventsCache.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.server_events.EventsCache.ILobbyContext — DECLARES_PROPERTY → gui.server_events.EventsCache.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.server_events.EventsCache.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — DECLARES_METHOD → gui.server_events.EventsCache.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.server_events.EventsCache.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.server_events.EventsCache.IRaresCache — DECLARES_METHOD → gui.server_events.EventsCache.IRaresCache.getAchievementImageUrl (Runtime class dictionary)
- gui.server_events.EventsCache.IRaresCache — DECLARES_METHOD → gui.server_events.EventsCache.IRaresCache.getConditions (Runtime class dictionary)
- gui.server_events.EventsCache.IRaresCache — DECLARES_METHOD → gui.server_events.EventsCache.IRaresCache.getDescription (Runtime class dictionary)
- gui.server_events.EventsCache.IRaresCache — DECLARES_METHOD → gui.server_events.EventsCache.IRaresCache.getHeroInfo (Runtime class dictionary)
- gui.server_events.EventsCache.IRaresCache — DECLARES_METHOD → gui.server_events.EventsCache.IRaresCache.getImageData (Runtime class dictionary)
- gui.server_events.EventsCache.IRaresCache — DECLARES_METHOD → gui.server_events.EventsCache.IRaresCache.getTitle (Runtime class dictionary)
- gui.server_events.EventsCache.IRaresCache — DECLARES_METHOD → gui.server_events.EventsCache.IRaresCache.isLocallyLoaded (Runtime class dictionary)
- gui.server_events.EventsCache.IRaresCache — DECLARES_METHOD → gui.server_events.EventsCache.IRaresCache.request (Runtime class dictionary)
- gui.server_events.EventsCache.IRaresCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.MotiveQuest — DECLARES_METHOD → gui.server_events.EventsCache.MotiveQuest.getAwardMsg (Runtime class dictionary)
- gui.server_events.EventsCache.MotiveQuest — DECLARES_METHOD → gui.server_events.EventsCache.MotiveQuest.getDescription (Runtime class dictionary)
- gui.server_events.EventsCache.MotiveQuest — DECLARES_METHOD → gui.server_events.EventsCache.MotiveQuest.getGroupID (Runtime class dictionary)
- gui.server_events.EventsCache.MotiveQuest — DECLARES_METHOD → gui.server_events.EventsCache.MotiveQuest.getParents (Runtime class dictionary)
- gui.server_events.EventsCache.MotiveQuest — DECLARES_METHOD → gui.server_events.EventsCache.MotiveQuest.getRequirementsStr (Runtime class dictionary)
- gui.server_events.EventsCache.MotiveQuest — DECLARES_METHOD → gui.server_events.EventsCache.MotiveQuest.getTips (Runtime class dictionary)
- gui.server_events.EventsCache.MotiveQuest — DECLARES_METHOD → gui.server_events.EventsCache.MotiveQuest.getUserName (Runtime class dictionary)
- gui.server_events.EventsCache.MotiveQuest — INHERITS → gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.EventsCache.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__cacheQuestRequirement (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__clearCaches (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__makeCampaign (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__makeOperation (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__makeQuest (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__onSettingsCacheSynced (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__tryToPreserveInitialFreeAwardSheetsCount (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__updateVehLevelRestrictions (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__updateVehRequirementsCache (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.fini (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getActiveCampaigns (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getActiveOperations (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getActualQuests (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getAllCampaigns (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getAllOperations (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getAllSelectedQuests (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getAllTokens (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getCampaignsForBranch (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getDisabledPMOperations (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getFreeTokensCount (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getIncompleteOperation (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getLastActiveOperationID (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getOperationPmPointsData (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getOperationsForBranch (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getPawnedTokensCount (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getQuestsForBranch (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getQuestsProgress (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getSelectedQuestsForBranch (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getStartedOperations (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getTokensForBranch (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.getVehicleLevelRestrictions (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.hasQuestsForReward (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.hasQuestsForSelect (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.hasVehicleForQuests (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.init (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.isBranchWithAwardListActive (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.isBranchWithoutAwardListActive (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.isCampaignActive (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.isEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.isQuestsProgressSynced (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.isWithoutAwardListBranchActivated (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.mayPawnQuest (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.questsProgressRequest (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.stop (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.update (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.EventsCache.PersonalMissionsCache.updateDisabledStateForQuests (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.Prefetcher — DECLARES_METHOD → gui.server_events.EventsCache.Prefetcher.ask (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher — DECLARES_METHOD → gui.server_events.EventsCache.Prefetcher.clear (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher — DECLARES_METHOD → gui.server_events.EventsCache.Prefetcher.demand (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher — DECLARES_METHOD → gui.server_events.EventsCache.Prefetcher.fini (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher — DECLARES_METHOD → gui.server_events.EventsCache.Prefetcher.getMissionDecoration (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher — DECLARES_METHOD → gui.server_events.EventsCache.Prefetcher.getTokenDetailedInfo (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher — DECLARES_METHOD → gui.server_events.EventsCache.Prefetcher.getTokenImage (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher — DECLARES_METHOD → gui.server_events.EventsCache.Prefetcher.getTokenInfo (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher — DECLARES_METHOD → gui.server_events.EventsCache.Prefetcher.init (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher — DECLARES_METHOD → gui.server_events.EventsCache.Prefetcher.isTokenOnSale (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.QuestsProgressRequester — DECLARES_METHOD → gui.server_events.EventsCache.QuestsProgressRequester._QuestsProgressRequester__getQuestsRewards (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester — DECLARES_METHOD → gui.server_events.EventsCache.QuestsProgressRequester._preprocessValidData (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester — DECLARES_METHOD → gui.server_events.EventsCache.QuestsProgressRequester.addFilterFunc (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester — DECLARES_METHOD → gui.server_events.EventsCache.QuestsProgressRequester.clear (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester — DECLARES_METHOD → gui.server_events.EventsCache.QuestsProgressRequester.getLastViewedProgress (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester — DECLARES_METHOD → gui.server_events.EventsCache.QuestsProgressRequester.getQuestCompletionChanged (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester — DECLARES_METHOD → gui.server_events.EventsCache.QuestsProgressRequester.getQuestProgress (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester — DECLARES_METHOD → gui.server_events.EventsCache.QuestsProgressRequester.getQuestsData (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester — DECLARES_METHOD → gui.server_events.EventsCache.QuestsProgressRequester.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester — DECLARES_METHOD → gui.server_events.EventsCache.QuestsProgressRequester.hasQuestProgressed (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester — DECLARES_METHOD → gui.server_events.EventsCache.QuestsProgressRequester.markQuestProgressAsViewed (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester — INHERITS → gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester (Runtime class __bases__)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest._Quest__checkGroupedCompletion (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest._Quest__getVehicleStyleBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest._bonusDecorator (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest._checkConditions (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest._checkVehicleConditions (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.getBonusCount (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.getBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.getChildren (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.getCompensation (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.getConditionsDescription (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.getGroupType (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.getParents (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.getParentsName (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.getProgressData (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.getProgressExpiryTime (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.getRawBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.getSuitableVehicles (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.getUserType (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.hasBonusType (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.hasPremIGRVehBonus (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.isAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.isCompensationPossible (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.isCompleted (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.isCompletedByGroup (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.postBattleInfo (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.setChildren (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.setParents (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.setParentsName (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.shouldBeShown (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_METHOD → gui.server_events.EventsCache.Quest.showMissionAction (Runtime class dictionary)
- gui.server_events.EventsCache.Quest — DECLARES_PROPERTY → gui.server_events.EventsCache.Quest.linkedActions (Runtime property descriptor)
- gui.server_events.EventsCache.Quest — INHERITS → gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.server_events.EventsCache.SafeEvent — INHERITS → Event.Event (Runtime class __bases__)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract._ServerEventAbstract__isForCurrentPeriphery (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract._checkConditions (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract._checkVehicleConditions (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract._getTokenSaleState (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getActiveTimeIntervals (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getData (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getDescription (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getFinishTime (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getFinishTimeLeft (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getFinishTimeRaw (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getFinishTimeRawInUTC (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getGroupID (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getID (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getIconID (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getNearestActivityTimeLeft (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getNotificationText (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getParents (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getParentsName (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getPriority (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getStartTime (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getStartTimeLeft (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getStartTimeRaw (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getTimeFromStartTillNow (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getType (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getUserName (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getUserType (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.getWeekDays (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.hasPremIGRVehBonus (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.isAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.isCompleted (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.isGuiDisabled (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.isHidden (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.isIGR (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.isOutOfDate (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.isRawAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.isShowedPostBattle (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.isStarted (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.isTokensOnSale (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.isTokensOnSaleDynamic (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.isValidVehicleCondition (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — DECLARES_METHOD → gui.server_events.EventsCache.ServerEventAbstract.setGroupID (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache._DailyQuestsData — DECLARES_METHOD → gui.server_events.EventsCache._DailyQuestsData.getLastRerollTimestamp (Runtime class dictionary)
- gui.server_events.EventsCache._DailyQuestsData — DECLARES_METHOD → gui.server_events.EventsCache._DailyQuestsData.getNextAvailableRerollTimestamp (Runtime class dictionary)
- gui.server_events.EventsCache._DailyQuestsData — DECLARES_METHOD → gui.server_events.EventsCache._DailyQuestsData.isRerollInCooldown (Runtime class dictionary)
- gui.server_events.EventsCache._DailyQuestsData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache._ProgressiveReward — DECLARES_METHOD → gui.server_events.EventsCache._ProgressiveReward._asdict (Runtime class dictionary)
- gui.server_events.EventsCache._ProgressiveReward — DECLARES_METHOD → gui.server_events.EventsCache._ProgressiveReward._make (Runtime class dictionary)
- gui.server_events.EventsCache._ProgressiveReward — DECLARES_METHOD → gui.server_events.EventsCache._ProgressiveReward._replace (Runtime class dictionary)
- gui.server_events.EventsCache._ProgressiveReward — DECLARES_PROPERTY → gui.server_events.EventsCache._ProgressiveReward.currentStep (Runtime property descriptor)
- gui.server_events.EventsCache._ProgressiveReward — DECLARES_PROPERTY → gui.server_events.EventsCache._ProgressiveReward.maxSteps (Runtime property descriptor)
- gui.server_events.EventsCache._ProgressiveReward — DECLARES_PROPERTY → gui.server_events.EventsCache._ProgressiveReward.probability (Runtime property descriptor)
- gui.server_events.EventsCache._ProgressiveReward — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.server_events.EventsCache._WeeklyQuestsData — DECLARES_METHOD → gui.server_events.EventsCache._WeeklyQuestsData.getNextAvailableRerollTimestamp (Runtime class dictionary)
- gui.server_events.EventsCache._WeeklyQuestsData — DECLARES_PROPERTY → gui.server_events.EventsCache._WeeklyQuestsData.rerolls (Runtime property descriptor)
- gui.server_events.EventsCache._WeeklyQuestsData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.aei — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.server_events.EventsCache — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.server_events.EventsCache — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.server_events.EventsCache — IMPORTS → customization_quests (Runtime module namespace reference)
- gui.server_events.EventsCache — IMPORTS → gui.server_events.caches (Runtime module namespace reference)
- gui.server_events.EventsCache — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.server_events.EventsCache — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.server_events.EventsCache — IMPORTS → math (Runtime module namespace reference)
- gui.server_events.EventsCache — IMPORTS → motivation_quests (Runtime module namespace reference)
- gui.server_events.EventsCache — IMPORTS → nations (Runtime module namespace reference)
- gui.server_events.EventsCache — IMPORTS → static_quests (Runtime module namespace reference)
- gui.server_events.EventsCache — IMPORTS → sys (Runtime module namespace reference)
- gui.server_events.EventsCache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:14Z | runtime_introspection | Read-only REPL inventory: 639 symbols and 620 relationships.
