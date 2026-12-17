# web.web_client_api.ranked_battles runtime API

- Module: web.web_client_api.ranked_battles
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:34Z
- Symbols: 234
- Resources: 0

## Runtime symbols

### web.web_client_api.ranked_battles

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "BROWSER_BRIDGE_EVENT", 
    "BrowsersBridgeW2C", 
    "ClansWebApi", 
    "CloseWindowWebApi", 
    "ContextMenuWebApi", 
    "DEFAULT_WEB_HANDLERS", 
    "EVENT_BUS_SCOPE", 
    "Field", 
    "HangarSoundWebApi", 
    "IEventsCache", 
    "IItemsCache", 
    "IRankedBattlesController", 
    "NotificationWebApi", 
    "OpenRankedPagesMixin", 
    "OpenTabWebApi", 
    "OpenWindowWebApi", 
    "PersonalExchangeRatesDiscountsWebApi", 
    "QuestsWebApi", 
    "RANKEDBATTLES_CONSTS", 
    "RankedBattlesWebApi", 
    "RankedDossierKeys", 
    "RequestWebApi", 
    "SFViewLoadParams", 
    "SeasonResultTokenPatterns", 
    "ShopWebApi", 
    "SoundStateWebApi", 
    "SoundWebApi", 
    "UtilWebApi", 
    "VIEW_ALIAS", 
    "W2CSchema", 
    "_OpenTabWebApi", 
    "_ProxyDataSchema", 
    "_SoundStateWebApi", 
    "_packQuest", 
    "absolute_import", 
    "createRankedBattlesWebHandlers", 
    "createRankedOverlayHandlers", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "isRankedPlatform", 
    "partial", 
    "w2c", 
    "w2capi", 
    "webApiCollection"
  ]
}

### web.web_client_api.ranked_battles.BROWSER_BRIDGE_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.web_client_api.ranked_battles.BrowsersBridgeW2C

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getHandlers", 
    "sendData", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ranked_battles.BrowsersBridgeW2C.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.BrowsersBridgeW2C", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.BrowsersBridgeW2C.sendData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.BrowsersBridgeW2C", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.ClansWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ClansWebApi__notificationCtrl", 
    "_ClansWebApi__webCtrl", 
    "friendsStatus", 
    "getClanInfo", 
    "getHandlers", 
    "getNewsCounters", 
    "membersOnline", 
    "membersStatus", 
    "setNewsCounter", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ranked_battles.ClansWebApi.friendsStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.ClansWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.ClansWebApi.getClanInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.ClansWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.ClansWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.ClansWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.ClansWebApi.getNewsCounters

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.ClansWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.ClansWebApi.membersOnline

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.ClansWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.ClansWebApi.membersStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.ClansWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.ClansWebApi.setNewsCounter

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.ClansWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.CloseWindowWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin"
  ]
}

### web.web_client_api.ranked_battles.CloseWindowWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.CloseWindowWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.ContextMenuWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.menu.UserMenuWebApiMixin"
  ]
}

### web.web_client_api.ranked_battles.ContextMenuWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.ContextMenuWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.EVENT_BUS_SCOPE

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

### web.web_client_api.ranked_battles.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ranked_battles.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.HangarSoundWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_hangarSoundFini", 
    "getHandlers", 
    "hangarSound", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ranked_battles.HangarSoundWebApi._hangarSoundFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.HangarSoundWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/sound/__init__.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.HangarSoundWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.HangarSoundWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.HangarSoundWebApi.hangarSound

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.HangarSoundWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.IEventsCache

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

### web.web_client_api.ranked_battles.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

### web.web_client_api.ranked_battles.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

### web.web_client_api.ranked_battles.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

### web.web_client_api.ranked_battles.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

### web.web_client_api.ranked_battles.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache", 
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

### web.web_client_api.ranked_battles.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IEventsCache"
}

### web.web_client_api.ranked_battles.IItemsCache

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

### web.web_client_api.ranked_battles.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IItemsCache"
}

### web.web_client_api.ranked_battles.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IItemsCache", 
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

### web.web_client_api.ranked_battles.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IItemsCache", 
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

### web.web_client_api.ranked_battles.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IItemsCache"
}

### web.web_client_api.ranked_battles.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IItemsCache", 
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

### web.web_client_api.ranked_battles.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IItemsCache", 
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

### web.web_client_api.ranked_battles.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.IItemsCache"
}

### web.web_client_api.ranked_battles.IRankedBattlesController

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

### web.web_client_api.ranked_battles.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.IRankedBattlesController", 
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

### web.web_client_api.ranked_battles.NotificationWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.notification.NotificationWebApiMixin"
  ]
}

### web.web_client_api.ranked_battles.NotificationWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.NotificationWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.OpenRankedPagesMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_OpenRankedPagesMixin__rankedController", 
    "openRankedOverlay", 
    "openRankedPage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ranked_battles.OpenRankedPagesMixin.openRankedOverlay

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.OpenRankedPagesMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.OpenRankedPagesMixin.openRankedPage

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.OpenRankedPagesMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.OpenTabWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addTabIdCallback", 
    "getHandlers", 
    "last_stand", 
    "open_bundle", 
    "resource_well", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.hangar.HangarTabWebApiMixin", 
    "web.web_client_api.ui.profile.ProfileTabWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin", 
    "web.web_client_api.ui.techtree.TechTreeTabWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin", 
    "web.web_client_api.ui.missions.MissionsWebApiMixin", 
    "web.web_client_api.ui.barracks.BarracksWebApiMixin", 
    "web.web_client_api.ui.shop.ShopWebApiMixin", 
    "web.web_client_api.ui.storage.StorageWebApiMixin", 
    "web.web_client_api.ui.strongholds.StrongholdsWebApiMixin", 
    "web.web_client_api.ui.missions.PersonalMissionsWebApiMixin", 
    "web.web_client_api.ui.badges.BadgesWebApiMixin", 
    "web.web_client_api.ui.frontline.OpenFrontLinePagesMixin", 
    "web.web_client_api.ui.referral.ReferralProgramPagesMixin", 
    "web.web_client_api.ui.maps_training.OpenMapsTrainingMixin", 
    "web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin", 
    "web.web_client_api.battle_pass.BattlePassWebApiMixin"
  ]
}

### web.web_client_api.ranked_battles.OpenTabWebApi.addTabIdCallback

- Kind: method
- Signature: (cls, tabId, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tabId", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ui/__init__.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.OpenTabWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.OpenTabWebApi.last_stand

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.OpenTabWebApi.open_bundle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.OpenTabWebApi.resource_well

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.OpenWindowWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin", 
    "web.web_client_api.ui.clan.ClanWindowWebApiMixin", 
    "web.web_client_api.ui.profile.ProfileWindowWebApiMixin", 
    "web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleSellWebApiMixin", 
    "web.web_client_api.ui.hangar.HangarWindowsWebApiMixin", 
    "web.web_client_api.ui.boosters.BoostersWindowWebApiMixin", 
    "web.web_client_api.ui.manual.ManualPageWebApiMixin", 
    "web.web_client_api.ui.chat.ChatWebApiMixin", 
    "web.web_client_api.ui.squad.SquadWebApiMixin", 
    "web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin", 
    "web.web_client_api.ui.premium.PremiumViewsWebApiMixin", 
    "web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin", 
    "web.web_client_api.ui.tankman.OpenTankmanWebApiMixin", 
    "web.web_client_api.ui.dialogs.DialogsWebApiMixin", 
    "web.web_client_api.ui.ranked.OpenRankedPagesMixin", 
    "web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi"
  ]
}

### web.web_client_api.ranked_battles.OpenWindowWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.OpenWindowWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EXCHNAGE_RATES_MAPPING", 
    "_PersonalExchangeRatesDiscountsWebApi__exchangeRatesProvider", 
    "_PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict", 
    "calculateCreditsToGoldExchange", 
    "calculateGoldToCreditsExchange", 
    "getHandlers", 
    "getPersonalDiscounts", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict

- Kind: method
- Signature: (discount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "discount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/exchange/__init__.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.QuestsWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "_eventsCache", 
    "_marathonsCtrl", 
    "getHandlers", 
    "handleGetQuests", 
    "handleGetQuestsOld", 
    "handleGetStep", 
    "handleGetTokens", 
    "requestQuestDescr", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ranked_battles.QuestsWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.QuestsWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.QuestsWebApi.handleGetQuests

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.QuestsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.QuestsWebApi.handleGetQuestsOld

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.QuestsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.QuestsWebApi.handleGetStep

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.QuestsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.QuestsWebApi.handleGetTokens

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.QuestsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.QuestsWebApi.requestQuestDescr

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.QuestsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.RANKEDBATTLES_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "INTRO_STATE_BEFORE_SEASON", 
    "INTRO_STATE_DISABLED", 
    "INTRO_STATE_NORMAL", 
    "RANKED_BATTLES_INFO_ID", 
    "RANKED_BATTLES_RANKS_ID", 
    "RANKED_BATTLES_RATING_ID", 
    "RANKED_BATTLES_REWARDS_ID", 
    "RANKED_BATTLES_REWARDS_LEAGUES_ID", 
    "RANKED_BATTLES_REWARDS_RANKEDS_ID", 
    "RANKED_BATTLES_REWARDS_YEAR_ID", 
    "RANKED_BATTLES_SHOP_ID", 
    "RANKED_BATTLES_YEAR_RATING_ID", 
    "RANKED_REWARDS_RANK_CURRENT", 
    "RANKED_REWARDS_RANK_LOCKED", 
    "RANKED_REWARDS_RANK_NEXT", 
    "RANKED_REWARDS_RANK_RECEIVED", 
    "RANKED_REWARDS_REWARDS_COUNT_4", 
    "RANKED_REWARDS_REWARDS_COUNT_5", 
    "RANKED_REWARDS_REWARDS_COUNT_7", 
    "RANKED_REWARDS_REWARD_SIZE_BIG", 
    "RANKED_REWARDS_REWARD_SIZE_SMALL", 
    "RANKED_REWARDS_YEAR_BIG", 
    "RANKED_REWARDS_YEAR_LARGE", 
    "RANKED_REWARDS_YEAR_MAIN_AVAILABLE_FOR", 
    "RANKED_REWARDS_YEAR_MEDIUM", 
    "RANKED_REWARDS_YEAR_SMALL", 
    "STATUS_ID_CURRENT", 
    "STATUS_ID_DONE", 
    "STATUS_ID_LOCK", 
    "WIDGET_MEDIUM_WIDTH", 
    "WIDGET_SMALL_WIDTH", 
    "YEAR_REWARD_SELECTED_STATUSES", 
    "YEAR_REWARD_STATUS_CURRENT", 
    "YEAR_REWARD_STATUS_CURRENT_CHOOSE", 
    "YEAR_REWARD_STATUS_CURRENT_FINAL", 
    "YEAR_REWARD_STATUS_LOCKED", 
    "YEAR_REWARD_STATUS_LOCKED_FINAL", 
    "YEAR_REWARD_STATUS_PASSED", 
    "YEAR_REWARD_STATUS_PASSED_FINAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ranked_battles.RankedBattlesWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_RankedBattlesWebApi__eventsCache", 
    "_RankedBattlesWebApi__getRankedSeasonDossier", 
    "_RankedBattlesWebApi__itemsCache", 
    "_RankedBattlesWebApi__rankedController", 
    "closeBrowser", 
    "getGamemodeState", 
    "getHandlers", 
    "getPlatformQuestsInfo", 
    "getSeasonsStats", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.ranked.OpenRankedPagesMixin"
  ]
}

### web.web_client_api.ranked_battles.RankedBattlesWebApi._RankedBattlesWebApi__getRankedSeasonDossier

- Kind: method
- Signature: (self, seasonKey, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.RankedBattlesWebApi", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seasonKey", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ranked_battles/__init__.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.RankedBattlesWebApi.closeBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.RankedBattlesWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.RankedBattlesWebApi.getGamemodeState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.RankedBattlesWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.RankedBattlesWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.RankedBattlesWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.RankedBattlesWebApi.getPlatformQuestsInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.RankedBattlesWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.RankedBattlesWebApi.getSeasonsStats

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.RankedBattlesWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.RankedDossierKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ARCHIVE", 
    "SEASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.ranked_battles.RequestWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.request.access_token.AccessTokenWebApiMixin", 
    "web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin", 
    "web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin", 
    "web.web_client_api.request.settings.SettingsWebApiMixin", 
    "web.web_client_api.request.spa_id.SpaIdWebApiMixin", 
    "web.web_client_api.request.wgni_token.WgniTokenWebApiMixin"
  ]
}

### web.web_client_api.ranked_battles.RequestWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.RequestWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### web.web_client_api.ranked_battles.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ranked_battles.SFViewLoadParams"
}

### web.web_client_api.ranked_battles.SeasonResultTokenPatterns

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "RANKED_OFF_BANNED", 
    "RANKED_OFF_BRONZE_LEAGUE_TOKEN", 
    "RANKED_OFF_GOLD_LEAGUE_TOKEN", 
    "RANKED_OFF_ROLLED", 
    "RANKED_OFF_SILVER_LEAGUE_TOKEN", 
    "RANKED_OFF_SPRINTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.ranked_battles.ShopWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.shop.actions.ActionsWebApiMixin", 
    "web.web_client_api.shop.stats.BalanceWebApiMixin", 
    "web.web_client_api.shop.stock.ItemsWebApiMixin", 
    "web.web_client_api.shop.trade.TradeWebApiMixin", 
    "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin", 
    "web.web_client_api.shop.boosters.BoostersInfoWebApiMixin", 
    "web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin", 
    "web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin", 
    "web.web_client_api.shop.common.SettingsWebApiMixin"
  ]
}

### web.web_client_api.ranked_battles.ShopWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.ShopWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.SoundStateWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ON_EXIT_STATES", 
    "_soundStateFini", 
    "getHandlers", 
    "setSoundState", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ranked_battles.SoundStateWebApi._soundStateFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.SoundStateWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/sound/__init__.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.SoundStateWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.SoundStateWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.SoundStateWebApi.setSoundState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.SoundStateWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.SoundWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ENTER_EXIT_SOUND_MAPPING", 
    "_soundFini", 
    "getHandlers", 
    "sound", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ranked_battles.SoundWebApi._soundFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.SoundWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/sound/__init__.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.SoundWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.SoundWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.SoundWebApi.sound

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.SoundWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ranked_battles.UtilWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_utilFini", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.util.UtilWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin", 
    "web.web_client_api.ui.waiting.WaitingWebApiMixin"
  ]
}

### web.web_client_api.ranked_battles.UtilWebApi._utilFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.UtilWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ui/__init__.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.UtilWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles.UtilWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.VIEW_ALIAS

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

### web.web_client_api.ranked_battles.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.ranked_battles._OpenTabWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OpenTabWebApi__getRankedShopCallback", 
    "_OpenTabWebApi__rankedController", 
    "_getVehiclePreviewReturnAlias", 
    "_getVehiclePreviewReturnCallback", 
    "_getVehicleStylePreviewCallback"
  ], 
  "bases": [
    "web.web_client_api.ui.OpenTabWebApi"
  ]
}

### web.web_client_api.ranked_battles._OpenTabWebApi._OpenTabWebApi__getRankedShopCallback

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles._OpenTabWebApi", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ranked_battles/__init__.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles._OpenTabWebApi._getVehiclePreviewReturnAlias

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles._OpenTabWebApi", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ranked_battles/__init__.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles._OpenTabWebApi._getVehiclePreviewReturnCallback

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles._OpenTabWebApi", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ranked_battles/__init__.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles._OpenTabWebApi._getVehicleStylePreviewCallback

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ranked_battles._OpenTabWebApi", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ranked_battles/__init__.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles._ProxyDataSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "data"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ranked_battles._SoundStateWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_ON_EXIT_STATES"
  ], 
  "bases": [
    "web.web_client_api.sound.SoundStateWebApi"
  ]
}

### web.web_client_api.ranked_battles._packQuest

- Kind: function
- Signature: (quest, rankModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "quest", 
      "rankModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ranked_battles/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.createRankedBattlesWebHandlers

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
    "filename": "scripts/client/web/web_client_api/ranked_battles/__init__.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.createRankedOverlayHandlers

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
    "filename": "scripts/client/web/web_client_api/ranked_battles/__init__.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.isRankedPlatform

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

### web.web_client_api.ranked_battles.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ranked_battles.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "key", 
      "finiHandlerName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ranked_battles.webApiCollection

- Kind: function
- Signature: (*apiProviders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- web.web_client_api.ranked_battles.BrowsersBridgeW2C — DECLARES_METHOD → web.web_client_api.ranked_battles.BrowsersBridgeW2C.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.BrowsersBridgeW2C — DECLARES_METHOD → web.web_client_api.ranked_battles.BrowsersBridgeW2C.sendData (Runtime class dictionary)
- web.web_client_api.ranked_battles.BrowsersBridgeW2C — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.ClansWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.ClansWebApi.friendsStatus (Runtime class dictionary)
- web.web_client_api.ranked_battles.ClansWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.ClansWebApi.getClanInfo (Runtime class dictionary)
- web.web_client_api.ranked_battles.ClansWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.ClansWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.ClansWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.ClansWebApi.getNewsCounters (Runtime class dictionary)
- web.web_client_api.ranked_battles.ClansWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.ClansWebApi.membersOnline (Runtime class dictionary)
- web.web_client_api.ranked_battles.ClansWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.ClansWebApi.membersStatus (Runtime class dictionary)
- web.web_client_api.ranked_battles.ClansWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.ClansWebApi.setNewsCounter (Runtime class dictionary)
- web.web_client_api.ranked_battles.ClansWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.CloseWindowWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.CloseWindowWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.CloseWindowWebApi — INHERITS → web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ContextMenuWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.ContextMenuWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.ContextMenuWebApi — INHERITS → web.web_client_api.ui.menu.UserMenuWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.Field — DECLARES_METHOD → web.web_client_api.ranked_battles.Field.hasType (Runtime class dictionary)
- web.web_client_api.ranked_battles.Field — DECLARES_METHOD → web.web_client_api.ranked_battles.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ranked_battles.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.HangarSoundWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.HangarSoundWebApi._hangarSoundFini (Runtime class dictionary)
- web.web_client_api.ranked_battles.HangarSoundWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.HangarSoundWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.HangarSoundWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.HangarSoundWebApi.hangarSound (Runtime class dictionary)
- web.web_client_api.ranked_battles.HangarSoundWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.clear (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.fini (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getActionEntities (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getActions (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getActiveQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getAffectedAction (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getAllEvents (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getAllQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getBattleQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getBoosterAction (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getCompensation (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getCurrentEvents (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getDailyQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getEconomicsAction (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getEvents (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getFutureEvents (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getGroups (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getHiddenQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getItemAction (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getMotiveQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getPersonalMissions (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getPremiumQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getProgressiveReward (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getQuestByID (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getRankedQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getRentAction (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.init (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.start (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.stop (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IEventsCache.update (Runtime class dictionary)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_PROPERTY → web.web_client_api.ranked_battles.IEventsCache.dailyQuests (Runtime property descriptor)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_PROPERTY → web.web_client_api.ranked_battles.IEventsCache.isStarted (Runtime property descriptor)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_PROPERTY → web.web_client_api.ranked_battles.IEventsCache.prefetcher (Runtime property descriptor)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_PROPERTY → web.web_client_api.ranked_battles.IEventsCache.questsProgress (Runtime property descriptor)
- web.web_client_api.ranked_battles.IEventsCache — DECLARES_PROPERTY → web.web_client_api.ranked_battles.IEventsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.ranked_battles.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.IItemsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.ranked_battles.IItemsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.ranked_battles.IItemsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.ranked_battles.IItemsCache — DECLARES_METHOD → web.web_client_api.ranked_battles.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.ranked_battles.IItemsCache — DECLARES_PROPERTY → web.web_client_api.ranked_battles.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.ranked_battles.IItemsCache — DECLARES_PROPERTY → web.web_client_api.ranked_battles.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.ranked_battles.IItemsCache — DECLARES_PROPERTY → web.web_client_api.ranked_battles.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.ranked_battles.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getClientRank (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getClientShields (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getCompensation (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getDivision (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getDivisions (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getRank (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.isEnabled (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.isUnset (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.isYearGap (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.runQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — DECLARES_METHOD → web.web_client_api.ranked_battles.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- web.web_client_api.ranked_battles.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.ranked_battles.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- web.web_client_api.ranked_battles.NotificationWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.NotificationWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.NotificationWebApi — INHERITS → web.web_client_api.ui.notification.NotificationWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenRankedPagesMixin — DECLARES_METHOD → web.web_client_api.ranked_battles.OpenRankedPagesMixin.openRankedOverlay (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenRankedPagesMixin — DECLARES_METHOD → web.web_client_api.ranked_battles.OpenRankedPagesMixin.openRankedPage (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenRankedPagesMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.OpenTabWebApi.addTabIdCallback (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenTabWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.OpenTabWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenTabWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.OpenTabWebApi.last_stand (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenTabWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.OpenTabWebApi.open_bundle (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenTabWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.OpenTabWebApi.resource_well (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.battle_pass.BattlePassWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.badges.BadgesWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.barracks.BarracksWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.frontline.OpenFrontLinePagesMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.hangar.HangarTabWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.maps_training.OpenMapsTrainingMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.missions.MissionsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.missions.PersonalMissionsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.profile.ProfileTabWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.referral.ReferralProgramPagesMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.storage.StorageWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.strongholds.StrongholdsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.techtree.TechTreeTabWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenTabWebApi — INHERITS → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.OpenWindowWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.boosters.BoostersWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.chat.ChatWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.clan.ClanWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.dialogs.DialogsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.hangar.HangarWindowsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.manual.ManualPageWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.premium.PremiumViewsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.profile.ProfileWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.ranked.OpenRankedPagesMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.squad.SquadWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.tankman.OpenTankmanWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.OpenWindowWebApi — INHERITS → web.web_client_api.ui.vehicle.VehicleSellWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict (Runtime class dictionary)
- web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange (Runtime class dictionary)
- web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange (Runtime class dictionary)
- web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts (Runtime class dictionary)
- web.web_client_api.ranked_battles.PersonalExchangeRatesDiscountsWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.QuestsWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.QuestsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.QuestsWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.QuestsWebApi.handleGetQuests (Runtime class dictionary)
- web.web_client_api.ranked_battles.QuestsWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.QuestsWebApi.handleGetQuestsOld (Runtime class dictionary)
- web.web_client_api.ranked_battles.QuestsWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.QuestsWebApi.handleGetStep (Runtime class dictionary)
- web.web_client_api.ranked_battles.QuestsWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.QuestsWebApi.handleGetTokens (Runtime class dictionary)
- web.web_client_api.ranked_battles.QuestsWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.QuestsWebApi.requestQuestDescr (Runtime class dictionary)
- web.web_client_api.ranked_battles.QuestsWebApi — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ranked_battles.RANKEDBATTLES_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.RankedBattlesWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.RankedBattlesWebApi._RankedBattlesWebApi__getRankedSeasonDossier (Runtime class dictionary)
- web.web_client_api.ranked_battles.RankedBattlesWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.RankedBattlesWebApi.closeBrowser (Runtime class dictionary)
- web.web_client_api.ranked_battles.RankedBattlesWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.RankedBattlesWebApi.getGamemodeState (Runtime class dictionary)
- web.web_client_api.ranked_battles.RankedBattlesWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.RankedBattlesWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.RankedBattlesWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.RankedBattlesWebApi.getPlatformQuestsInfo (Runtime class dictionary)
- web.web_client_api.ranked_battles.RankedBattlesWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.RankedBattlesWebApi.getSeasonsStats (Runtime class dictionary)
- web.web_client_api.ranked_battles.RankedBattlesWebApi — INHERITS → web.web_client_api.ui.ranked.OpenRankedPagesMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.RankedDossierKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ranked_battles.RequestWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.RequestWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.RequestWebApi — INHERITS → web.web_client_api.request.access_token.AccessTokenWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.RequestWebApi — INHERITS → web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.RequestWebApi — INHERITS → web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.RequestWebApi — INHERITS → web.web_client_api.request.settings.SettingsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.RequestWebApi — INHERITS → web.web_client_api.request.spa_id.SpaIdWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.RequestWebApi — INHERITS → web.web_client_api.request.wgni_token.WgniTokenWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.SFViewLoadParams — DECLARES_PROPERTY → web.web_client_api.ranked_battles.SFViewLoadParams.uiImpl (Runtime property descriptor)
- web.web_client_api.ranked_battles.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- web.web_client_api.ranked_battles.SeasonResultTokenPatterns — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.ShopWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.ShopWebApi — INHERITS → web.web_client_api.shop.actions.ActionsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi — INHERITS → web.web_client_api.shop.boosters.BoostersInfoWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi — INHERITS → web.web_client_api.shop.common.SettingsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi — INHERITS → web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi — INHERITS → web.web_client_api.shop.stats.BalanceWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi — INHERITS → web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi — INHERITS → web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi — INHERITS → web.web_client_api.shop.trade.TradeWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.ShopWebApi — INHERITS → web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.SoundStateWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.SoundStateWebApi._soundStateFini (Runtime class dictionary)
- web.web_client_api.ranked_battles.SoundStateWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.SoundStateWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.SoundStateWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.SoundStateWebApi.setSoundState (Runtime class dictionary)
- web.web_client_api.ranked_battles.SoundStateWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.SoundWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.SoundWebApi._soundFini (Runtime class dictionary)
- web.web_client_api.ranked_battles.SoundWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.SoundWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.SoundWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.SoundWebApi.sound (Runtime class dictionary)
- web.web_client_api.ranked_battles.SoundWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles.UtilWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.UtilWebApi._utilFini (Runtime class dictionary)
- web.web_client_api.ranked_battles.UtilWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles.UtilWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.ranked_battles.UtilWebApi — INHERITS → web.web_client_api.ui.util.UtilWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.UtilWebApi — INHERITS → web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.UtilWebApi — INHERITS → web.web_client_api.ui.waiting.WaitingWebApiMixin (Runtime class __bases__)
- web.web_client_api.ranked_battles.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- web.web_client_api.ranked_battles.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ranked_battles._OpenTabWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles._OpenTabWebApi._OpenTabWebApi__getRankedShopCallback (Runtime class dictionary)
- web.web_client_api.ranked_battles._OpenTabWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles._OpenTabWebApi._getVehiclePreviewReturnAlias (Runtime class dictionary)
- web.web_client_api.ranked_battles._OpenTabWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles._OpenTabWebApi._getVehiclePreviewReturnCallback (Runtime class dictionary)
- web.web_client_api.ranked_battles._OpenTabWebApi — DECLARES_METHOD → web.web_client_api.ranked_battles._OpenTabWebApi._getVehicleStylePreviewCallback (Runtime class dictionary)
- web.web_client_api.ranked_battles._OpenTabWebApi — INHERITS → web.web_client_api.ui.OpenTabWebApi (Runtime class __bases__)
- web.web_client_api.ranked_battles._ProxyDataSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ranked_battles._SoundStateWebApi — INHERITS → web.web_client_api.sound.SoundStateWebApi (Runtime class __bases__)
- web.web_client_api.ranked_battles.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ranked_battles — IMPORTS → gui.shared.events (Runtime module namespace reference)
- web.web_client_api.ranked_battles — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:34Z | runtime_introspection | Read-only REPL inventory: 234 symbols and 275 relationships.
