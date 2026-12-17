# comp7.gui.game_control.comp7_weekly_quests_controller runtime API

- Module: comp7.gui.game_control.comp7_weekly_quests_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:54:01Z
- Symbols: 194
- Resources: 0

## Runtime symbols

### comp7.gui.game_control.comp7_weekly_quests_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "CallbackDelayer", 
    "Comp7ParsedQuestID", 
    "Comp7QuestType", 
    "Comp7WeeklyQuestsController", 
    "Event", 
    "EventManager", 
    "IComp7Controller", 
    "IComp7WeeklyQuestsController", 
    "IEventsCache", 
    "IGlobalListener", 
    "IItemsCache", 
    "IOffersDataProvider", 
    "_Comp7WeeklyQuests", 
    "_Comp7WeeklyQuestsInErrorState", 
    "_filterAndAppend", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "isWeeklyRewardClaimed", 
    "logging", 
    "partial", 
    "time_utils", 
    "typing"
  ]
}

### comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7ParsedQuestID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7ParsedQuestID__questIDMatcher", 
    "extraInfo", 
    "questType", 
    "season"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7ParsedQuestID._Comp7ParsedQuestID__questIDMatcher

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7ParsedQuestID", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "match(string[, pos[, endpos]]) --> match object or None.\n    Matches zero or more characters at the beginning of the string", 
    "kind": "native_callable"
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVITY", 
    "PERIODIC", 
    "RANKS", 
    "TOKENS", 
    "WEEKLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "isVisible"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_Comp7WeeklyQuestsController__addListeners", 
    "_Comp7WeeklyQuestsController__comp7Controller", 
    "_Comp7WeeklyQuestsController__eventsCache", 
    "_Comp7WeeklyQuestsController__getUpdatedQuests", 
    "_Comp7WeeklyQuestsController__itemsCache", 
    "_Comp7WeeklyQuestsController__offersProvider", 
    "_Comp7WeeklyQuestsController__onComp7StatusUpdated", 
    "_Comp7WeeklyQuestsController__onEventsCacheSyncCompleted", 
    "_Comp7WeeklyQuestsController__onOffersUpdated", 
    "_Comp7WeeklyQuestsController__onPrbDispatcherCreated", 
    "_Comp7WeeklyQuestsController__removeListeners", 
    "_Comp7WeeklyQuestsController__setNewQuestsCallback", 
    "_Comp7WeeklyQuestsController__updateQuests", 
    "fini", 
    "getQuests", 
    "onConnected", 
    "onDisconnected", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__getUpdatedQuests

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onComp7StatusUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onEventsCacheSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onOffersUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onPrbDispatcherCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__setNewQuestsCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__updateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### comp7.gui.game_control.comp7_weekly_quests_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.EventManager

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

### comp7.gui.game_control.comp7_weekly_quests_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.EventManager", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.EventManager"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.EventManager", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "retryTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7WeeklyQuestsController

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

### comp7.gui.game_control.comp7_weekly_quests_controller.IComp7WeeklyQuestsController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IComp7WeeklyQuestsController", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache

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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener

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

### comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache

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

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache", 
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

### comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider"
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getTimeToNewQuests", 
    "newQuest", 
    "numBattleQuests", 
    "numBattleQuestsToCompleteByTokenQuestIdx", 
    "numCompletedBattleQuests", 
    "oldQuest", 
    "sortedBattleQuests", 
    "sortedTokenQuests", 
    "timeOfNewQuests"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests.getTimeToNewQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuestsInErrorState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests"
  ]
}

### comp7.gui.game_control.comp7_weekly_quests_controller._filterAndAppend

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "appendToBattle", 
      "appendToToken", 
      "quest", 
      "battleQuestType", 
      "tokenQuestType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:comp7_common_const.Comp7QuestType>", 
      "<default:comp7_common_const.Comp7QuestType>"
    ], 
    "filename": "comp7/scripts/client/comp7/gui/game_control/comp7_weekly_quests_controller.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.game_control.comp7_weekly_quests_controller._logger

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

### comp7.gui.game_control.comp7_weekly_quests_controller.g_playerEvents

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

### comp7.gui.game_control.comp7_weekly_quests_controller.isWeeklyRewardClaimed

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

### comp7.gui.game_control.comp7_weekly_quests_controller.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.delayCallback (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.destroy (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer.stopCallback (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7ParsedQuestID — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7ParsedQuestID._Comp7ParsedQuestID__questIDMatcher (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7ParsedQuestID — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType.isVisible (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7QuestType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__addListeners (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__getUpdatedQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onComp7StatusUpdated (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onEventsCacheSyncCompleted (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onOffersUpdated (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__onPrbDispatcherCreated (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__removeListeners (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__setNewQuestsCallback (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController._Comp7WeeklyQuestsController__updateQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.onConnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.onDisconnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — INHERITS → comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.Comp7WeeklyQuestsController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.EventManager — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.EventManager.clear (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.EventManager — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.EventManager.register (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.EventManager — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.EventManager.hasAnyListener (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.Event — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.Event.clear (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IComp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IComp7WeeklyQuestsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.clear (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getActions (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getCompensation (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getEvents (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getGroups (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getItemAction (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getRentAction (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.init (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.start (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.stop (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.update (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.isStarted (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.prefetcher (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.questsProgress (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache.waitForSync (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.init (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.update (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.items (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getOffer (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.init (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.start (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.stop (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.update (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — DECLARES_PROPERTY → comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider.isSynced (Runtime property descriptor)
- comp7.gui.game_control.comp7_weekly_quests_controller.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuestsInErrorState — INHERITS → comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests — DECLARES_METHOD → comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests.getTimeToNewQuests (Runtime class dictionary)
- comp7.gui.game_control.comp7_weekly_quests_controller._Comp7WeeklyQuests — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_weekly_quests_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.game_control.comp7_weekly_quests_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- comp7.gui.game_control.comp7_weekly_quests_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.game_control.comp7_weekly_quests_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- comp7.gui.game_control.comp7_weekly_quests_controller — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.game_control.comp7_weekly_quests_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:54:01Z | runtime_introspection | Read-only REPL inventory: 194 symbols and 201 relationships.
