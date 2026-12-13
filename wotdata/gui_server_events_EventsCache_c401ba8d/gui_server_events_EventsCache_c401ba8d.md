# gui.server_events.EventsCache runtime API

- Module: gui.server_events.EventsCache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:54Z
- Symbols: 639
- Resources: 0

## Runtime symbols

### gui.server_events.EventsCache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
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
  "attribute_count": 17, 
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
  "attribute_count": 6, 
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
  "attribute_count": 8, 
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
  "attribute_count": 5, 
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
  "attribute_count": 6, 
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
  "attribute_count": 30, 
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
  "owner_class": "gui.server_events.EventsCache.EVENT_CLIENT_DATA"
}

### gui.server_events.EventsCache.EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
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
  "attribute_count": 8, 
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
  "owner_class": "gui.server_events.EventsCache.EventManager"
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
  "owner_class": "gui.server_events.EventsCache.EventManager"
}

### gui.server_events.EventsCache.EventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 105, 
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
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__clearInvalidateCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__clearQuestsItemsCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__convertQuests2actions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getActionsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getActionsEntitiesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getCommonQuestsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getDailyQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getDailyQuestsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getEventsData

- Kind: method
- Signature: (cls, eventsTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getPersonalMissionsHiddenQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getPersonalQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getUnitData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getUnitRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getUnitXpFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getWeeklyQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__getWeeklyQuestsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__invalidateCompensations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__invalidateData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__loadInvalidateCallback

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__onDailyQuestsInfoChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__onInvalidateNearestQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__onLockedQuestsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__onServerSettingsChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__onWeeklyQuestsInfoChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._EventsCache__syncActionsWithQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._getActionsGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._getCachedQuest

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._getQuestsGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._makeAction

- Kind: method
- Signature: (self, aID, aData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._makeQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache._makeQuestsRelations

- Kind: method
- Signature: (cls, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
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
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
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
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
}

### gui.server_events.EventsCache.EventsCache.update

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.EventsCache"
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
  "attribute_count": 55, 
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
  "attribute_count": 43, 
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
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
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
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

### gui.server_events.EventsCache.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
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
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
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
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 87, 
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
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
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
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEpicBattleMetaGameController"
}

### gui.server_events.EventsCache.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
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
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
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
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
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
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

### gui.server_events.EventsCache.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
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
  "attribute_count": 38, 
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
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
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
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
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
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ILobbyContext"
}

### gui.server_events.EventsCache.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 82, 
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
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

### gui.server_events.EventsCache.IRaresCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

### gui.server_events.EventsCache.IRaresCache.getConditions

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

### gui.server_events.EventsCache.IRaresCache.getDescription

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

### gui.server_events.EventsCache.IRaresCache.getHeroInfo

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

### gui.server_events.EventsCache.IRaresCache.getImageData

- Kind: method
- Signature: (self, imgType, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

### gui.server_events.EventsCache.IRaresCache.getTitle

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

### gui.server_events.EventsCache.IRaresCache.isLocallyLoaded

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

### gui.server_events.EventsCache.IRaresCache.request

- Kind: method
- Signature: (self, listOfIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

### gui.server_events.EventsCache.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.MotiveQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "owner_class": "gui.server_events.EventsCache.MotiveQuest"
}

### gui.server_events.EventsCache.MotiveQuest.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.MotiveQuest"
}

### gui.server_events.EventsCache.MotiveQuest.getGroupID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.MotiveQuest"
}

### gui.server_events.EventsCache.MotiveQuest.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.MotiveQuest"
}

### gui.server_events.EventsCache.MotiveQuest.getRequirementsStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.MotiveQuest"
}

### gui.server_events.EventsCache.MotiveQuest.getTips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.MotiveQuest"
}

### gui.server_events.EventsCache.MotiveQuest.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.MotiveQuest"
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
  "attribute_count": 2, 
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
  "attribute_count": 56, 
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
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__clearCaches

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__makeCampaign

- Kind: method
- Signature: (self, branch, campaignID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__makeOperation

- Kind: method
- Signature: (self, branch, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__makeQuest

- Kind: method
- Signature: (self, branch, questData, pmID, campaignID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__onSettingsCacheSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__tryToPreserveInitialFreeAwardSheetsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__updateVehLevelRestrictions

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__updateVehRequirementsCache

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getActiveCampaigns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getActiveOperations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getActualQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getAllCampaigns

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getAllOperations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getAllSelectedQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getAllTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getCampaignsForBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getDisabledPMOperations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getFreeTokensCount

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getIncompleteOperation

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getLastActiveOperationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getOperationPmPointsData

- Kind: method
- Signature: (self, branch, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getOperationsForBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getPawnedTokensCount

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getQuestsForBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getQuestsProgress

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getSelectedQuestsForBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getStartedOperations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getTokensForBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.getVehicleLevelRestrictions

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.hasQuestsForReward

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.hasQuestsForSelect

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.hasVehicleForQuests

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.isBranchWithAwardListActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.isBranchWithoutAwardListActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.isCampaignActive

- Kind: method
- Signature: (self, branchName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.isEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.isQuestsProgressSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.isWithoutAwardListBranchActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.mayPawnQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.questsProgressRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.PersonalMissionsCache.updateDisabledStateForQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

### gui.server_events.EventsCache.Prefetcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "owner_class": "gui.server_events.EventsCache.Prefetcher"
}

### gui.server_events.EventsCache.Prefetcher.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher"
}

### gui.server_events.EventsCache.Prefetcher.demand

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher"
}

### gui.server_events.EventsCache.Prefetcher.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher"
}

### gui.server_events.EventsCache.Prefetcher.getMissionDecoration

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher"
}

### gui.server_events.EventsCache.Prefetcher.getTokenDetailedInfo

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher"
}

### gui.server_events.EventsCache.Prefetcher.getTokenImage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher"
}

### gui.server_events.EventsCache.Prefetcher.getTokenInfo

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher"
}

### gui.server_events.EventsCache.Prefetcher.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher"
}

### gui.server_events.EventsCache.Prefetcher.isTokenOnSale

- Kind: method
- Signature: (self, tokenWebID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Prefetcher"
}

### gui.server_events.EventsCache.Quest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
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
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest._Quest__getVehicleStyleBonuses

- Kind: method
- Signature: (vehiclesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest._bonusDecorator

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest._checkVehicleConditions

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.getBonusCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.getChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.getCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.getConditionsDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.getGroupType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.getParentsName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.getProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.getProgressExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.getRawBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.getSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.hasBonusType

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.hasPremIGRVehBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.isCompensationPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.isCompletedByGroup

- Kind: method
- Signature: (self, groupByKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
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
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.setChildren

- Kind: method
- Signature: (self, children)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.setParents

- Kind: method
- Signature: (self, parents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.setParentsName

- Kind: method
- Signature: (self, parentsName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.shouldBeShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.Quest.showMissionAction

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

### gui.server_events.EventsCache.QuestsProgressRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester"
}

### gui.server_events.EventsCache.QuestsProgressRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester"
}

### gui.server_events.EventsCache.QuestsProgressRequester.addFilterFunc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester"
}

### gui.server_events.EventsCache.QuestsProgressRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester"
}

### gui.server_events.EventsCache.QuestsProgressRequester.getLastViewedProgress

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester"
}

### gui.server_events.EventsCache.QuestsProgressRequester.getQuestCompletionChanged

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester"
}

### gui.server_events.EventsCache.QuestsProgressRequester.getQuestProgress

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester"
}

### gui.server_events.EventsCache.QuestsProgressRequester.getQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester"
}

### gui.server_events.EventsCache.QuestsProgressRequester.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester"
}

### gui.server_events.EventsCache.QuestsProgressRequester.hasQuestProgressed

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester"
}

### gui.server_events.EventsCache.QuestsProgressRequester.markQuestProgressAsViewed

- Kind: method
- Signature: (self, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.QuestsProgressRequester"
}

### gui.server_events.EventsCache.SafeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 57, 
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
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract._checkVehicleConditions

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract._getTokenSaleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getActiveTimeIntervals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getFinishTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getFinishTimeRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getFinishTimeRawInUTC

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getGroupID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getIconID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getNearestActivityTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getNotificationText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getParentsName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getStartTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getStartTimeRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getTimeFromStartTillNow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.getWeekDays

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.hasPremIGRVehBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.isGuiDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.isIGR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.isOutOfDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.isRawAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.isShowedPostBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.isTokensOnSale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.isTokensOnSaleDynamic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.isValidVehicleCondition

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache.ServerEventAbstract.setGroupID

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

### gui.server_events.EventsCache._DailyQuestsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "gui.server_events.EventsCache._DailyQuestsData"
}

### gui.server_events.EventsCache._DailyQuestsData.getNextAvailableRerollTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache._DailyQuestsData"
}

### gui.server_events.EventsCache._DailyQuestsData.isRerollInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache._DailyQuestsData"
}

### gui.server_events.EventsCache._ProgressiveReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ProgressiveReward(currentStep, probability, maxSteps)

Attributes JSON:
{
  "attribute_count": 15, 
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
  "owner_class": "gui.server_events.EventsCache._ProgressiveReward"
}

### gui.server_events.EventsCache._ProgressiveReward._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ProgressiveReward object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache._ProgressiveReward"
}

### gui.server_events.EventsCache._ProgressiveReward._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ProgressiveReward object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.server_events.EventsCache._ProgressiveReward"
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
  "attribute_count": 7, 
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
  "owner_class": "gui.server_events.EventsCache._WeeklyQuestsData"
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
  "callable": true
}

### gui.server_events.EventsCache.aei

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "callable": true
}

### gui.server_events.EventsCache.clearModifiersCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.collectQuestBuilders

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.collectSpecialQuestsCheckers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.createAction

- Kind: function
- Signature: (eventType, aID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.createQuest

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "attribute_count": 9, 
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
  "callable": true
}

### gui.server_events.EventsCache.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
}

### gui.server_events.EventsCache.getLinkedActionID

- Kind: function
- Signature: (groupID, actions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.getRerollTimeout

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.getWeeklyRerollTimeout

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.isBattleMattersQuestID

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.isBattleRoyale

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.isDailyEpic

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.isMapsTraining

- Kind: function
- Signature: (groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.isMarathon

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.isPremium

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.isRankedDaily

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.isRankedPlatform

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.isSuitableForPM

- Kind: function
- Signature: (diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.readQuestsFromFile

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.EventsCache.wg_await

- Kind: function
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

- 2026-12-13T12:29:54Z | runtime_introspection | Read-only REPL inventory: 639 symbols and 620 relationships.
