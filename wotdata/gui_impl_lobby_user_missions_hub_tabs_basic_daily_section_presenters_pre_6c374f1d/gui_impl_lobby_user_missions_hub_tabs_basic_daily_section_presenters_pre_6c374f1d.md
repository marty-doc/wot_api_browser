# gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter runtime API

- Module: gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:25Z
- Symbols: 146
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BaseMissionsBlockPresenter", 
    "IEventsCache", 
    "IGameSessionController", 
    "ILobbyContext", 
    "PremMissionsSortKey", 
    "PremiumConfigs", 
    "PremiumDailyMissionModel", 
    "PremiumDailyMissionsBlockModel", 
    "PremiumDailyMissionsBlockPresenter", 
    "absolute_import", 
    "dependency", 
    "getBuyPremiumUrl", 
    "isPremiumPlusAccount", 
    "isPremiumQuestsEnable", 
    "markQuestProgressAsViewed", 
    "needToUpdateQuestsInModelByIds", 
    "showShop", 
    "visitEventsGUI"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_disableCompletedQuestAnimation", 
    "_fillMissionModel", 
    "_onLeaveTab"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter._disableCompletedQuestAnimation

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_missions_block_presenter.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter._fillMissionModel

- Kind: method
- Signature: (self, mm, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mm", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_missions_block_presenter.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter._onLeaveTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_missions_block_presenter.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremMissionsSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_cmp", 
    "item"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremMissionsSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremMissionsSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumConfigs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIsLocked", 
    "setIsLocked"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.common.mission_base_model.MissionBaseModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/premium_daily/premium_daily_mission_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel.getIsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/premium_daily/premium_daily_mission_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel.setIsLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/premium_daily/premium_daily_mission_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsAvailable", 
    "getMissionsList", 
    "getMissionsListType", 
    "onPurchasePremium", 
    "setIsAvailable", 
    "setMissionsList"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/premium_daily/premium_daily_missions_block_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.getIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/premium_daily/premium_daily_missions_block_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.getMissionsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/premium_daily/premium_daily_missions_block_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.getMissionsListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/premium_daily/premium_daily_missions_block_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.setIsAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/premium_daily/premium_daily_missions_block_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.setMissionsList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/premium_daily/premium_daily_missions_block_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_PremiumDailyMissionsBlockPresenter__onBuyPremiumBtn", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_markQuestsAsVisited", 
    "_onLoading", 
    "_onPremiumTypeChanged", 
    "_onServerSettingsChanged", 
    "_onSyncCompleted", 
    "_updateModel", 
    "eventsCache", 
    "gameSession", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._PremiumDailyMissionsBlockPresenter__onBuyPremiumBtn

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/premium_daily_missions_block_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/premium_daily_missions_block_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._markQuestsAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/premium_daily_missions_block_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/premium_daily_missions_block_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onPremiumTypeChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/premium_daily_missions_block_presenter.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/premium_daily_missions_block_presenter.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/premium_daily_missions_block_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._updateModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/premium_daily_missions_block_presenter.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.getBuyPremiumUrl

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_helpers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.isPremiumPlusAccount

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.isPremiumQuestsEnable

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.markQuestProgressAsViewed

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.needToUpdateQuestsInModelByIds

- Kind: function
- Signature: (quests, questIdsInModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "quests", 
      "questIdsInModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.showShop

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.visitEventsGUI

- Kind: function
- Signature: (events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "events"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/settings.py", 
    "first_line": 384, 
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

- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter._disableCompletedQuestAnimation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter._fillMissionModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter._onLeaveTab (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter — INHERITS → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremMissionsSortKey — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremMissionsSortKey._cmp (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremMissionsSortKey — INHERITS → gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumConfigs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel.getIsLocked (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel.setIsLocked (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel — INHERITS → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.common.mission_base_model.MissionBaseModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.getIsAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.getMissionsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.getMissionsListType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.setIsAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.setMissionsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._PremiumDailyMissionsBlockPresenter__onBuyPremiumBtn (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onPremiumTypeChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter — INHERITS → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:25Z | runtime_introspection | Read-only REPL inventory: 146 symbols and 139 relationships.
