# last_stand.gui.prb_control.entities.squad.entity runtime API

- Module: last_stand.gui.prb_control.entities.squad.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:31Z
- Symbols: 237
- Resources: 0

## Runtime symbols

### last_stand.gui.prb_control.entities.squad.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "CLIENT_UNIT_CMD", 
    "CURRENT_QUEUE_TYPE_KEY", 
    "DialogButtons", 
    "DifficultyLevel", 
    "EventDialogWindow", 
    "FUNCTIONAL_FLAG", 
    "IDifficultyLevelController", 
    "IEventsCache", 
    "ILSController", 
    "ILSVehicleSelectionController", 
    "ILobbyContext", 
    "LOG_ERROR", 
    "LastStandEntryPoint", 
    "LastStandSquadActionsHandler", 
    "LastStandSquadActionsValidator", 
    "LastStandSquadEntity", 
    "LastStandSquadScheduler", 
    "LastStandSquadSettingsCtx", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_TO_DIFFICULTY_LEVEL", 
    "R", 
    "RECENT_PRB_STORAGE", 
    "REQUEST_TYPE", 
    "ResDialogBuilder", 
    "SetDifficultyLevelUnitCtx", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "VehiclesWatcher", 
    "WindowLayer", 
    "absolute_import", 
    "account_helpers", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_eventDispatcher", 
    "getFirstNewStatusUnlockLevel", 
    "json", 
    "prbEntityProperty", 
    "prb_getters", 
    "showHangar", 
    "storage_getter", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.CLIENT_UNIT_CMD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SET_LS_UNIT_DIFFICULTY_LEVEL", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.CURRENT_QUEUE_TYPE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.prb_control.entities.squad.entity.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.DifficultyLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EventDialogWindow__appLoader", 
    "_EventDialogWindow__getContainerManager", 
    "_EventDialogWindow__onViewLoaded", 
    "_EventDialogWindow__resetBlur", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._EventDialogWindow__getContainerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._EventDialogWindow__onViewLoaded

- Kind: method
- Signature: (self, _, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "pyView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._EventDialogWindow__resetBlur

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getCurrentQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getLastSelectedLevel

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getLevelInfo

- Kind: method
- Signature: (self, levelNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "levelNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getLevelsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.selectLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache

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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache", 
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

### last_stand.gui.prb_control.entities.squad.entity.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.IEventsCache"
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController"
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "selectModeVehicle", 
    "selectVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_vehicle_selection_controller.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_vehicle_selection_controller.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.selectModeVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_vehicle_selection_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.selectVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_vehicle_selection_controller.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext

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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ILobbyContext", 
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

### last_stand.gui.prb_control.entities.squad.entity.LOG_ERROR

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

### last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LastStandEntryPoint__difficultyLevelCtrl", 
    "_doCreate", 
    "makeDefCtx", 
    "setExtData"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint._doCreate

- Kind: method
- Signature: (self, unitMgr, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint.setExtData

- Kind: method
- Signature: (self, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_checkVehicleAmmo", 
    "_isSquadHavePlayersInBattle", 
    "_loadWindow", 
    "_updateSquadCtx", 
    "setUnitChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._checkVehicleAmmo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler", 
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

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._isSquadHavePlayersInBattle

- Kind: method
- Signature: (slotPlayer, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slotPlayer", 
      "playerInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._loadWindow

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._updateSquadCtx

- Kind: method
- Signature: (self, initCtx, squadCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "initCtx", 
      "squadCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler.setUnitChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadHangar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_LastStandSquadEntity__createUnitLeaveMeta", 
    "_LastStandSquadEntity__difficultyLevelCtrl", 
    "_LastStandSquadEntity__getLeaveSquadBuilder", 
    "_LastStandSquadEntity__showBuilderDialog", 
    "_LastStandSquadEntity__showEventDisabledDialog", 
    "_LastStandSquadEntity__updateQueueTypeFromUnit", 
    "_LastStandSquadEntity__updateVehiclesWatcher", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_goToHangar", 
    "_onInventoryVehiclesUpdated", 
    "_onLevelsInfoReady", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_setDifficultyLevel", 
    "_showUnitActionNames", 
    "_updateEntityType", 
    "currentQueueType", 
    "doAction", 
    "doBattleQueue", 
    "eventsCache", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "init", 
    "leave", 
    "loadHangar", 
    "lobbyContext", 
    "lsCtrl", 
    "lsVehicleCtrl", 
    "prbEntity", 
    "setReserve", 
    "showDialog", 
    "storage", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unlockCtx", 
      "isSwitching"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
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

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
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

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onInventoryVehiclesUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onLevelsInfoReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onServerSettingChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onUnitMemberVehiclesChanged

- Kind: method
- Signature: (self, accoundDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accoundDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._setDifficultyLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._updateEntityType

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.currentQueueType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.doBattleQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.loadHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity"
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.setReserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "meta", 
      "callback", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitExtraChanged

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extras"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitPlayerRemoved

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playerID", 
      "prevRoleFlags", 
      "nextRoleFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitVehicleChanged

- Kind: method
- Signature: (self, dbID, vehInvID, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehInvID", 
      "vehTypeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/entity.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_doLeave"
  ], 
  "bases": [
    "last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadScheduler._doLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/scheduler.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_arenaUniqueID", 
    "getArenaUniqueID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.LastStandSquadSettingsCtx.getArenaUniqueID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.LastStandSquadSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/ctx.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.RECENT_PRB_STORAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.prb_control.entities.squad.entity.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ResDialogBuilder__showBalance", 
    "_extendTemplate", 
    "setMessagesAndButtons", 
    "setShowBalance"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder._extendTemplate

- Kind: method
- Signature: (self, template)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "template"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder.setMessagesAndButtons

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "message", 
      "buttons", 
      "focusedButtonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:_wulf.ResAccessor>", 
      "submit"
    ], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder.setShowBalance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SetDifficultyLevelUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_queueType", 
    "getQueueType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.SetDifficultyLevelUnitCtx.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SetDifficultyLevelUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/ctx.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_SquadEntity__appLoader", 
    "_SquadEntity__clearCustomVehicleStates", 
    "_SquadEntity__resourceSplitter", 
    "_SquadEntity__showDefaultDialog", 
    "_buildPermissions", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_showUnitActionNames", 
    "_updateVehicleState", 
    "_vehicleStateCondition", 
    "canKeepMode", 
    "doSelectAction", 
    "fini", 
    "getSquadLevelBounds", 
    "hasLockedState", 
    "init", 
    "invalidateVehicleStates", 
    "isBalancedSquadEnabled", 
    "loadHangar", 
    "rejoin", 
    "setVehicle", 
    "showDialog", 
    "unit_onUnitRosterChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Kind: method
- Signature: (self, resourceStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "roles", 
      "flags", 
      "isCurrentPlayer", 
      "isPlayerReady", 
      "hasLockedState"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity"
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState

- Kind: method
- Signature: (self, vehicle, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition

- Kind: method
- Signature: (self, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "v"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "meta", 
      "callback", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "join", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.VehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getUnsuitableVehicles", 
    "itemsCache", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.VehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.entity.VehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onClear"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/vehicles_watcher.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### last_stand.gui.prb_control.entities.squad.entity.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### last_stand.gui.prb_control.entities.squad.entity.getFirstNewStatusUnlockLevel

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
    "filename": "last_stand/scripts/client/last_stand/gui/ls_account_settings.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### last_stand.gui.prb_control.entities.squad.entity.showHangar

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
    "filename": "last_stand/scripts/client/last_stand/gui/shared/event_dispatcher.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.entity.storage_getter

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

### last_stand.gui.prb_control.entities.squad.entity.wg_async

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

### last_stand.gui.prb_control.entities.squad.entity.wg_await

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

- last_stand.gui.prb_control.entities.squad.entity.CLIENT_UNIT_CMD — INHERITS → UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.CLIENT_UNIT_CMD — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.DifficultyLevel — INHERITS → enum.IntEnum (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._EventDialogWindow__getContainerManager (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._EventDialogWindow__onViewLoaded (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._EventDialogWindow__resetBlur (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._finalize (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow._initialize (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.EventDialogWindow — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IDifficultyLevelController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.clear (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getActionEntities (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getActions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getActiveQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAffectedAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAllEvents (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAllQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getBattleQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getBoosterAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getCompensation (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getCurrentEvents (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getDailyQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getEconomicsAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getEvents (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getFutureEvents (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getGroups (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getHiddenQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getItemAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getMotiveQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getPersonalMissions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getPremiumQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getProgressiveReward (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestByID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getRankedQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getRentAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.start (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.stop (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.update (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.dailyQuests (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.isStarted (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.prefetcher (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.questsProgress (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.entity.IEventsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.entity.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.activate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.deactivate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.selectModeVehicle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController.selectVehicle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILSVehicleSelectionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.clear (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getBattlesCount (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getCredentials (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getGuiCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getPeripheryName (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getRegionCode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.getServerSettings (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isAccountComplete (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.setAccountComplete (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.setCredentials (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.setServerSettings (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.update (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.collectUiStats (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.entity.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint._doCreate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint.makeDefCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint.setExtData (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandEntryPoint — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._checkVehicleAmmo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._loadWindow (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler._updateSquadCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler.setUnitChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsHandler — INHERITS → gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadActionsValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._createActionsHandler (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._createScheduler (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._goToHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onLevelsInfoReady (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onServerSettingChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._setDifficultyLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._updateEntityType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.doAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.doBattleQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.getQueueType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.leave (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.loadHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.setReserve (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.showDialog (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity._showUnitActionNames (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.currentQueueType (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity.prbEntity (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadEntity — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadScheduler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadScheduler._doLeave (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadScheduler — INHERITS → last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadSettingsCtx — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.LastStandSquadSettingsCtx.getArenaUniqueID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.LastStandSquadSettingsCtx — INHERITS → gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.QUEUE_TYPE — INHERITS → constants.QUEUE_TYPE (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.QUEUE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder._extendTemplate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder.setShowBalance (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.ResDialogBuilder — INHERITS → gui.impl.dialogs.gf_builders.BaseDialogBuilder (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.SetDifficultyLevelUnitCtx — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SetDifficultyLevelUnitCtx.getQueueType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SetDifficultyLevelUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.SquadEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.VehiclesWatcher — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.entity.VehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.entity.VehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity.storage_getter — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.entity — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- last_stand.gui.prb_control.entities.squad.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- last_stand.gui.prb_control.entities.squad.entity — IMPORTS → account_helpers (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.squad.entity — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.squad.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.squad.entity — IMPORTS → json (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.squad.entity — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:31Z | runtime_introspection | Read-only REPL inventory: 237 symbols and 239 relationships.
