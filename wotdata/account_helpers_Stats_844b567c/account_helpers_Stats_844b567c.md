# account_helpers.Stats runtime API

- Module: account_helpers.Stats
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:28Z
- Symbols: 153
- Resources: 0

## Runtime symbols

### account_helpers.Stats

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "AccountCommands", 
    "Currency", 
    "IEventsCache", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "PIGGY_BANK_PDATA_KEY", 
    "PremiumInfo", 
    "Stats", 
    "_AB_FEATURE_TEST", 
    "_ACCOUNT_STATS", 
    "_ADDITIONAL_XP_CACHE_KEY", 
    "_CACHE_DICT_STATS", 
    "_CACHE_STATS", 
    "_CHASSIS", 
    "_DICT_STATS", 
    "_ENGINE", 
    "_EQUIPMENT", 
    "_FUEL_TANK", 
    "_GROWING_SET_STATS", 
    "_GUN", 
    "_LIMITED_UI", 
    "_OPTIONALDEVICE", 
    "_PREFERRED_MAPS_KEY", 
    "_RADIO", 
    "_SHELL", 
    "_SIMPLE_VALUE_STATS", 
    "_TANKMAN", 
    "_TURRET", 
    "_VEHICLE", 
    "_checkIfNonPlayer", 
    "_get_callback_proxy", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "items", 
    "logging", 
    "lrange", 
    "partial", 
    "personal_missions", 
    "pickle", 
    "synchronizeDicts", 
    "time_utils", 
    "typing", 
    "vehicles", 
    "wraps"
  ]
}

### account_helpers.Stats.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.Stats.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### account_helpers.Stats.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.IEventsCache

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

### account_helpers.Stats.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.IEventsCache"
}

### account_helpers.Stats.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.IEventsCache"
}

### account_helpers.Stats.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.IEventsCache"
}

### account_helpers.Stats.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.IEventsCache"
}

### account_helpers.Stats.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.IEventsCache", 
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

### account_helpers.Stats.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.IEventsCache"
}

### account_helpers.Stats.LOG_DEBUG_DEV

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

### account_helpers.Stats.LOG_ERROR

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

### account_helpers.Stats.LOG_WARNING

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
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.Stats.PIGGY_BANK_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.Stats.PremiumInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "activePremiumExpiryTime", 
    "activePremiumType", 
    "data", 
    "isActivePremium", 
    "isPremium", 
    "totalPremiumExpiryTime", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.Stats.PremiumInfo.activePremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.PremiumInfo"
}

### account_helpers.Stats.PremiumInfo.activePremiumType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.PremiumInfo"
}

### account_helpers.Stats.PremiumInfo.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.PremiumInfo"
}

### account_helpers.Stats.PremiumInfo.isActivePremium

- Kind: method
- Signature: (self, checkPremiumType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.PremiumInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkPremiumType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/premium_info.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.PremiumInfo.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.PremiumInfo"
}

### account_helpers.Stats.PremiumInfo.totalPremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.PremiumInfo"
}

### account_helpers.Stats.PremiumInfo.update

- Kind: method
- Signature: (self, rawPremiumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.PremiumInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawPremiumInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/premium_info.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "_Stats__berths_onShopSynced", 
    "_Stats__completePersonalMissionQuests", 
    "_Stats__convertToFreeXP_onGetParameters", 
    "_Stats__exchange_onGetRate", 
    "_Stats__onGetCacheResponse", 
    "_Stats__onGetResponse", 
    "_Stats__premium_onGetPremCost", 
    "_Stats__slot_onShopSynced", 
    "_eventsCache", 
    "addBattlePassPoints", 
    "addExperience", 
    "addFreeAwardLists", 
    "addLootboxes", 
    "addTokens", 
    "buyBerths", 
    "buySlot", 
    "changeBRPoints", 
    "completeDailyQuest", 
    "completePersonalMission", 
    "completePersonalMissionRange", 
    "completePremiumDaily", 
    "completeQuests", 
    "completeWeeklyQuestDev", 
    "convertToFreeXP", 
    "drawFreeAwardLists", 
    "drawTokens", 
    "exchange", 
    "get", 
    "getCache", 
    "grantEntitlement", 
    "ignore", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "rerollDailyQuest", 
    "rerollDailyQuestDev", 
    "rerollWeeklyQuest", 
    "rerollWeeklyQuestDev", 
    "resetBonusQuest", 
    "resetRerollTimeout", 
    "resetWeeklyQuestsRerollTimeout", 
    "setAccount", 
    "setCurrentVehicle", 
    "setDossierField", 
    "setEpicRewardTokens", 
    "setMapsBlackList", 
    "setMoney", 
    "setPremium", 
    "setRankedInfo", 
    "synchronize", 
    "unlock", 
    "unlockAll", 
    "unlockVPPTree", 
    "updateEntitlementInTemporaryCache", 
    "updateVehiclePrestige", 
    "upgradeToPremium", 
    "weeklyQuestsNewWeek", 
    "weeklyQuestsRerollAll"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.Stats.Stats._Stats__berths_onShopSynced

- Kind: method
- Signature: (self, countPacksBerths, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "countPacksBerths", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats._Stats__completePersonalMissionQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "questIDs", 
      "withAdditional", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 1105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats._Stats__convertToFreeXP_onGetParameters

- Kind: method
- Signature: (self, vehTypeCompDescrs, xp, gold, callback, resultID, freeXPConversion, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "vehTypeCompDescrs", 
      "xp", 
      "gold", 
      "callback", 
      "resultID", 
      "freeXPConversion", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats._Stats__exchange_onGetRate

- Kind: method
- Signature: (self, gold, credits, callback, resultID, exchRate, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "gold", 
      "credits", 
      "callback", 
      "resultID", 
      "exchRate", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 987, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats._Stats__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats._Stats__onGetResponse

- Kind: method
- Signature: (self, statName, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "statName", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 960, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats._Stats__premium_onGetPremCost

- Kind: method
- Signature: (self, days, arenaUniqueID, callback, resultID, premCost, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "days", 
      "arenaUniqueID", 
      "callback", 
      "resultID", 
      "premCost", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 1045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats._Stats__slot_onShopSynced

- Kind: method
- Signature: (self, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.addBattlePassPoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "points", 
      "vehTypeCD", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.addExperience

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehTypeName", 
      "xp", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.addFreeAwardLists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "count", 
      "season", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.addLootboxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "lootboxID", 
      "count", 
      "limit", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.addTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "token", 
      "tokenCount", 
      "limit", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.buyBerths

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "countPacksBerths", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.buySlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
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
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.changeBRPoints

- Kind: method
- Signature: (self, *func_args, **func_kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.Stats.Stats.completeDailyQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.completePersonalMission

- Kind: method
- Signature: (self, *func_args, **func_kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.Stats.Stats.completePersonalMissionRange

- Kind: method
- Signature: (self, *func_args, **func_kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.Stats.Stats.completePremiumDaily

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.completeQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questIDs", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.completeWeeklyQuestDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "id", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.convertToFreeXP

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehTypeCompDescrs", 
      "xp", 
      "gold", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.drawFreeAwardLists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "count", 
      "season", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.drawTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gold", 
      "credits", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "statName", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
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
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.grantEntitlement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "entitlementCode", 
      "amount", 
      "expirationDate", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.ignore

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.rerollDailyQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.rerollDailyQuestDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "level", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.rerollWeeklyQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.rerollWeeklyQuestDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "id", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.resetBonusQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.resetRerollTimeout

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.resetWeeklyQuestsRerollTimeout

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.setCurrentVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.setDossierField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "path", 
      "value", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.setEpicRewardTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "count", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.setMapsBlackList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "toAddMapID", 
      "toRemoveMapID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "0", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.setMoney

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "credit", 
      "gold", 
      "freeXP", 
      "crystal", 
      "eventCoin", 
      "bpcoin", 
      "equipCoin", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "0", 
      "0", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.setPremium

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "premType", 
      "seconds", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "2", 
      "86400", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.setRankedInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.unlock

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr", 
      "unlockIdx", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.unlockAll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.unlockVPPTree

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeCDs", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.updateEntitlementInTemporaryCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "entitlementCode", 
      "amount", 
      "expirationDate", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.updateVehiclePrestige

- Kind: method
- Signature: (self, *func_args, **func_kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.Stats.Stats.upgradeToPremium

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "days", 
      "arenaUniqueID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.weeklyQuestsNewWeek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.Stats.weeklyQuestsRerollAll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Stats.Stats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats._AB_FEATURE_TEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.Stats._ADDITIONAL_XP_CACHE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.Stats._CHASSIS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._ENGINE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._EQUIPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._FUEL_TANK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._LIMITED_UI

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.Stats._OPTIONALDEVICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._PREFERRED_MAPS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.Stats._RADIO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._SHELL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._TURRET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._checkIfNonPlayer

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### account_helpers.Stats._get_callback_proxy

- Kind: function
- Signature: (callback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Stats.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### account_helpers.Stats.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

### account_helpers.Stats.partial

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

### account_helpers.Stats.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "diff", 
      "cache", 
      "parentKey", 
      "changeList", 
      "defaultCacheType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/diff_utils.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Stats.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

- account_helpers.Stats.Currency — DECLARES_METHOD → account_helpers.Stats.Currency.convertExternal (Runtime class dictionary)
- account_helpers.Stats.Currency — DECLARES_METHOD → account_helpers.Stats.Currency.currencyExternalName (Runtime class dictionary)
- account_helpers.Stats.Currency — DECLARES_METHOD → account_helpers.Stats.Currency.currencyInternalName (Runtime class dictionary)
- account_helpers.Stats.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.clear (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.fini (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getActionEntities (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getActions (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getActiveQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getAffectedAction (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getAllEvents (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getAllQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getBattleQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getBoosterAction (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getCompensation (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getCurrentEvents (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getDailyQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getEconomicsAction (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getEvents (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getFutureEvents (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getGroups (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getHiddenQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getItemAction (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getMotiveQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getPersonalMissions (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getPremiumQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getProgressiveReward (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getQuestByID (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getRankedQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getRentAction (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.init (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.start (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.stop (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_METHOD → account_helpers.Stats.IEventsCache.update (Runtime class dictionary)
- account_helpers.Stats.IEventsCache — DECLARES_PROPERTY → account_helpers.Stats.IEventsCache.dailyQuests (Runtime property descriptor)
- account_helpers.Stats.IEventsCache — DECLARES_PROPERTY → account_helpers.Stats.IEventsCache.isStarted (Runtime property descriptor)
- account_helpers.Stats.IEventsCache — DECLARES_PROPERTY → account_helpers.Stats.IEventsCache.prefetcher (Runtime property descriptor)
- account_helpers.Stats.IEventsCache — DECLARES_PROPERTY → account_helpers.Stats.IEventsCache.questsProgress (Runtime property descriptor)
- account_helpers.Stats.IEventsCache — DECLARES_PROPERTY → account_helpers.Stats.IEventsCache.waitForSync (Runtime property descriptor)
- account_helpers.Stats.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.Stats.PremiumInfo — DECLARES_METHOD → account_helpers.Stats.PremiumInfo.isActivePremium (Runtime class dictionary)
- account_helpers.Stats.PremiumInfo — DECLARES_METHOD → account_helpers.Stats.PremiumInfo.update (Runtime class dictionary)
- account_helpers.Stats.PremiumInfo — DECLARES_PROPERTY → account_helpers.Stats.PremiumInfo.activePremiumExpiryTime (Runtime property descriptor)
- account_helpers.Stats.PremiumInfo — DECLARES_PROPERTY → account_helpers.Stats.PremiumInfo.activePremiumType (Runtime property descriptor)
- account_helpers.Stats.PremiumInfo — DECLARES_PROPERTY → account_helpers.Stats.PremiumInfo.data (Runtime property descriptor)
- account_helpers.Stats.PremiumInfo — DECLARES_PROPERTY → account_helpers.Stats.PremiumInfo.isPremium (Runtime property descriptor)
- account_helpers.Stats.PremiumInfo — DECLARES_PROPERTY → account_helpers.Stats.PremiumInfo.totalPremiumExpiryTime (Runtime property descriptor)
- account_helpers.Stats.PremiumInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats._Stats__berths_onShopSynced (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats._Stats__completePersonalMissionQuests (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats._Stats__convertToFreeXP_onGetParameters (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats._Stats__exchange_onGetRate (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats._Stats__onGetCacheResponse (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats._Stats__onGetResponse (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats._Stats__premium_onGetPremCost (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats._Stats__slot_onShopSynced (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.addBattlePassPoints (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.addExperience (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.addFreeAwardLists (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.addLootboxes (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.addTokens (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.buyBerths (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.buySlot (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.changeBRPoints (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.completeDailyQuest (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.completePersonalMission (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.completePersonalMissionRange (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.completePremiumDaily (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.completeQuests (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.completeWeeklyQuestDev (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.convertToFreeXP (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.drawFreeAwardLists (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.drawTokens (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.exchange (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.get (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.getCache (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.grantEntitlement (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.rerollDailyQuest (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.rerollDailyQuestDev (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.rerollWeeklyQuest (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.rerollWeeklyQuestDev (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.resetBonusQuest (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.resetRerollTimeout (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.resetWeeklyQuestsRerollTimeout (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.setAccount (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.setCurrentVehicle (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.setDossierField (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.setEpicRewardTokens (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.setMapsBlackList (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.setMoney (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.setPremium (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.setRankedInfo (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.synchronize (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.unlock (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.unlockAll (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.unlockVPPTree (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.updateEntitlementInTemporaryCache (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.updateVehiclePrestige (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.upgradeToPremium (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.weeklyQuestsNewWeek (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_METHOD → account_helpers.Stats.Stats.weeklyQuestsRerollAll (Runtime class dictionary)
- account_helpers.Stats.Stats — DECLARES_PROPERTY → account_helpers.Stats.Stats.ignore (Runtime property descriptor)
- account_helpers.Stats.Stats — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.Stats.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.Stats — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.Stats — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.Stats — IMPORTS → constants (Runtime module namespace reference)
- account_helpers.Stats — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- account_helpers.Stats — IMPORTS → helpers.dependency (Runtime module namespace reference)
- account_helpers.Stats — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- account_helpers.Stats — IMPORTS → items (Runtime module namespace reference)
- account_helpers.Stats — IMPORTS → items.vehicles (Runtime module namespace reference)
- account_helpers.Stats — IMPORTS → logging (Runtime module namespace reference)
- account_helpers.Stats — IMPORTS → personal_missions (Runtime module namespace reference)
- account_helpers.Stats — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:28Z | runtime_introspection | Read-only REPL inventory: 153 symbols and 138 relationships.
