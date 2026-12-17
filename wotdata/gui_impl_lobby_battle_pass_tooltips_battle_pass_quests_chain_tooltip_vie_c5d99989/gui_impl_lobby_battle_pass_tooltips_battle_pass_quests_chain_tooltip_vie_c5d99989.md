# gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view runtime API

- Module: gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:43Z
- Symbols: 119
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BattlePassQuestsChainTooltipView", 
    "BattlePassQuestsChainTooltipViewModel", 
    "IEventsCache", 
    "KeyValueModel", 
    "R", 
    "UserListModel", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "first"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattlePassQuestsChainTooltipView__eventsCache", 
    "_BattlePassQuestsChainTooltipView__getBonuses", 
    "_BattlePassQuestsChainTooltipView__setRewards", 
    "_BattlePassQuestsChainTooltipView__token", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView._BattlePassQuestsChainTooltipView__getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_quests_chain_tooltip_view.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView._BattlePassQuestsChainTooltipView__setRewards

- Kind: method
- Signature: (self, rewardsVM)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardsVM"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_quests_chain_tooltip_view.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_quests_chain_tooltip_view.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getRewardsType", 
    "rewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_quests_chain_tooltip_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_quests_chain_tooltip_view_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel.rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getKey", 
    "getValue", 
    "setKey", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/key_value_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.getKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/key_value_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/key_value_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.setKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/key_value_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/key_value_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_UserListModel__onItemClicked", 
    "_UserListModel__onSelectionChanged", 
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "_initialize", 
    "addArray", 
    "addBool", 
    "addNumber", 
    "addReal", 
    "addSelectedIndex", 
    "addString", 
    "addViewModel", 
    "clearItems", 
    "findIndexes", 
    "findItems", 
    "getItem", 
    "getItemsLength", 
    "getSelectedItem", 
    "getSelectedItems", 
    "invalidate", 
    "onUserItemClicked", 
    "onUserSelectionChanged", 
    "removeItemByIndex", 
    "removeItemByIndexes", 
    "removeSelectedIndexes", 
    "reserve"
  ], 
  "bases": [
    "gui.impl.gen.view_models.ui_kit.list_model.ListModel"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel._UserListModel__onItemClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel._UserListModel__onSelectionChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addReal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addSelectedIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addViewModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.clearItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.findIndexes

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.findItems

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getItem

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getItemsLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getSelectedItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getSelectedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.removeItemByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.removeItemByIndexes

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.removeSelectedIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.first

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel.rewards (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView._BattlePassQuestsChainTooltipView__getBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView._BattlePassQuestsChainTooltipView__setRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.getKey (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.getValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.setKey (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.setValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel._UserListModel__onItemClicked (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel._UserListModel__onSelectionChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addArray (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addBool (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addNumber (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addReal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addSelectedIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addString (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addViewModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.clearItems (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.findIndexes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.findItems (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getItem (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getItemsLength (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getSelectedItem (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getSelectedItems (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.invalidate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.removeItemByIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.removeItemByIndexes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.removeSelectedIndexes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.reserve (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel — INHERITS → gui.impl.gen.view_models.ui_kit.list_model.ListModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:43Z | runtime_introspection | Read-only REPL inventory: 119 symbols and 120 relationships.
