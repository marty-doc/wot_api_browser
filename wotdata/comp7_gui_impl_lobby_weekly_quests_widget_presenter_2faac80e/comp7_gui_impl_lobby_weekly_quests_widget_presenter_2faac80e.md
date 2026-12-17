# comp7.gui.impl.lobby.weekly_quests_widget_presenter runtime API

- Module: comp7.gui.impl.lobby.weekly_quests_widget_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:53Z
- Symbols: 168
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.weekly_quests_widget_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "Array", 
    "Comp7OverlapCtrlMixin", 
    "Comp7WeeklyQuestWidgetPacker", 
    "ExtendedTextTooltip", 
    "IComp7WeeklyQuestsController", 
    "IEventsCache", 
    "IGlobalListener", 
    "MetaRootViews", 
    "R", 
    "State", 
    "TooltipPositionerMixin", 
    "ViewComponent", 
    "WeeklyQuestWidgetTooltip", 
    "WeeklyQuestsWidgetModel", 
    "WeeklyQuestsWidgetPresenter", 
    "absolute_import", 
    "dependency", 
    "fillViewModelsArray", 
    "getComp7BonusPacker", 
    "getLastSeenQuestData", 
    "getServerUTCTime", 
    "isWeeklyRewardClaimed", 
    "packQuestBonuses", 
    "setLastSeenQuestData", 
    "showComp7MetaRootTab", 
    "showComp7WeeklyQuestsRewardsSelectionWindow", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7OverlapCtrlMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_onVisibleRouteChanged"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
  ]
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7OverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7WeeklyQuestWidgetPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "pack"
  ], 
  "bases": [
    "comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker"
  ]
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7WeeklyQuestWidgetPacker.pack

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7WeeklyQuestWidgetPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/missions/packers/events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/tooltips/extended_text_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IComp7WeeklyQuestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getQuests", 
    "onWeeklyQuestsUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IComp7WeeklyQuestsController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IComp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/skeletons/gui/game_control.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache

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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.MetaRootViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "HIDE", 
    "REWARD", 
    "WAITING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TooltipPositionerMixin__onWindowPositionChanged", 
    "createToolTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Kind: method
- Signature: (self, uniqueID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/tooltip_positioner.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/tooltip_positioner.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_WeeklyQuestWidgetTooltip__comp7WeeklyQuestsCtrl", 
    "_WeeklyQuestWidgetTooltip__getQuestsState", 
    "_WeeklyQuestWidgetTooltip__updateModel", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__getQuestsState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/weekly_quest_widget_tooltip.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/weekly_quest_widget_tooltip.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/weekly_quest_widget_tooltip.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getLeftToNewQuestsTimestamp", 
    "getQuests", 
    "getQuestsCompleted", 
    "getQuestsType", 
    "getServerTimestamp", 
    "getState", 
    "getTotalQuestsCount", 
    "onGoToRewardsSelection", 
    "onGoToWeeklyQuests", 
    "onMarkAsViewed", 
    "onMissionClick", 
    "onPollServerTime", 
    "setLeftToNewQuestsTimestamp", 
    "setQuests", 
    "setQuestsCompleted", 
    "setServerTimestamp", 
    "setState", 
    "setTotalQuestsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quests_widget_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getLeftToNewQuestsTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quests_widget_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quests_widget_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getQuestsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quests_widget_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getQuestsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quests_widget_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getServerTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quests_widget_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quests_widget_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getTotalQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quests_widget_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setLeftToNewQuestsTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quests_widget_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setQuests

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quests_widget_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setQuestsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quests_widget_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setServerTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quests_widget_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quests_widget_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setTotalQuestsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quests_widget_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_WeeklyQuestsWidgetPresenter__comp7WeeklyQuestsCtrl", 
    "_WeeklyQuestsWidgetPresenter__eventsCache", 
    "_WeeklyQuestsWidgetPresenter__getQuestsState", 
    "_WeeklyQuestsWidgetPresenter__onGoToRewardsSelection", 
    "_WeeklyQuestsWidgetPresenter__onGoToWeeklyQuests", 
    "_WeeklyQuestsWidgetPresenter__onMarkAsViewed", 
    "_WeeklyQuestsWidgetPresenter__onPollServerTime", 
    "_WeeklyQuestsWidgetPresenter__onWeeklyQuestsUpdated", 
    "_WeeklyQuestsWidgetPresenter__setPrevQuestData", 
    "_WeeklyQuestsWidgetPresenter__updateQuestData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_rawUpdate", 
    "_updateViewModel", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__getQuestsState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/weekly_quests_widget_presenter.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToRewardsSelection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/weekly_quests_widget_presenter.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToWeeklyQuests

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/weekly_quests_widget_presenter.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onMarkAsViewed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/weekly_quests_widget_presenter.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onPollServerTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/weekly_quests_widget_presenter.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onWeeklyQuestsUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/weekly_quests_widget_presenter.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__setPrevQuestData

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/weekly_quests_widget_presenter.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__updateQuestData

- Kind: method
- Signature: (self, quest, questNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "quest", 
      "questNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/weekly_quests_widget_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/weekly_quests_widget_presenter.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/weekly_quests_widget_presenter.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/weekly_quests_widget_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/weekly_quests_widget_presenter.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/weekly_quests_widget_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/weekly_quests_widget_presenter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewModels", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.getComp7BonusPacker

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.getLastSeenQuestData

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/account_settings.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.getServerUTCTime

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
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.isWeeklyRewardClaimed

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_quest_helpers.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.packQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonuses", 
      "bonusPacker", 
      "order"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.setLastSeenQuestData

- Kind: function
- Signature: (questID, questData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "questID", 
      "questData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/account_settings.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.showComp7MetaRootTab

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tabId"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.showComp7WeeklyQuestsRewardsSelectionWindow

- Kind: function
- Signature: (category=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 153, 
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

- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addArray (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addBool (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addMap (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addReal (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addResource (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addString (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.getValue (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.invalidate (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.remove (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.removeValues (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.reserve (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setArray (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setBool (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setMap (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setReal (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setResource (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setString (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.transaction (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7OverlapCtrlMixin — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7WeeklyQuestWidgetPacker — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7WeeklyQuestWidgetPacker.pack (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7WeeklyQuestWidgetPacker — INHERITS → comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IComp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IComp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IComp7WeeklyQuestsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getActions (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getGroups (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.start (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.isStarted (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.MetaRootViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.State — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._constructChild (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._getChild (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._getRoot (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._initChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._registerChild (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._setChild (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_PROPERTY → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.dependencies (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — DECLARES_PROPERTY → comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.dependents (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__getQuestsState (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getLeftToNewQuestsTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getQuestsCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getQuestsType (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getServerTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getState (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getTotalQuestsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setLeftToNewQuestsTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setQuestsCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setServerTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setTotalQuestsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__getQuestsState (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onMarkAsViewed (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onPollServerTime (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onWeeklyQuestsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__setPrevQuestData (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__updateQuestData (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._rawUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._updateViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — INHERITS → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:53Z | runtime_introspection | Read-only REPL inventory: 168 symbols and 167 relationships.
