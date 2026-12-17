# battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter runtime API

- Module: battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:01Z
- Symbols: 265
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AllQuestsDoneTooltip", 
    "BRDailyQuestUIDataPacker", 
    "BattleRoayaleQuestsPresenter", 
    "BattleRoyaleOverlapCtrlMixin", 
    "BattleRoyaleProgressionQuestTooltip", 
    "EventInfoModel", 
    "IBRProgressionOnTokensController", 
    "IBattleResultsService", 
    "IBattleRoyaleController", 
    "IEventsCache", 
    "IHangarSpace", 
    "ONE_DAY", 
    "QuestsListModel", 
    "R", 
    "TooltipPositionerMixin", 
    "UserMissionChildPresenter", 
    "UserMissionGroups", 
    "ViewComponent", 
    "WidgetQuestModel", 
    "absolute_import", 
    "dependency", 
    "fillViewModelsArray", 
    "findFirst", 
    "getBonusPacker", 
    "getLastSeenQuestData", 
    "needToUpdateQuestsInModel", 
    "packMissionItem", 
    "packQuestBonuses", 
    "setLastSeenQuestData", 
    "showProgressionView", 
    "time_utils", 
    "typing"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip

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
    "_fillViewModel", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip._fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/all_quests_done_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/all_quests_done_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BRDailyQuestUIDataPacker__resolveQuestIcon", 
    "_packBonuses", 
    "eventsCache", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker._BRDailyQuestUIDataPacker__resolveQuestIcon

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/quests_packer.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker._packBonuses

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/quests_packer.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/quests_packer.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "GROUP", 
    "_BattleRoayaleQuestsPresenter__battleResults", 
    "_BattleRoayaleQuestsPresenter__battleRoyale", 
    "_BattleRoayaleQuestsPresenter__brProgression", 
    "_BattleRoayaleQuestsPresenter__eventsCache", 
    "_BattleRoayaleQuestsPresenter__getAvailability", 
    "_BattleRoayaleQuestsPresenter__getQuests", 
    "_BattleRoayaleQuestsPresenter__getTimeLeft", 
    "_BattleRoayaleQuestsPresenter__handleBattleResultsPosted", 
    "_BattleRoayaleQuestsPresenter__hangarSpace", 
    "_BattleRoayaleQuestsPresenter__initModel", 
    "_BattleRoayaleQuestsPresenter__onMarkAsViewed", 
    "_BattleRoayaleQuestsPresenter__onMissionClick", 
    "_BattleRoayaleQuestsPresenter__onProgressSettingsChanged", 
    "_BattleRoayaleQuestsPresenter__onSpaceCreate", 
    "_BattleRoayaleQuestsPresenter__onSyncCompleted", 
    "_BattleRoayaleQuestsPresenter__onVehicleLoaded", 
    "_BattleRoayaleQuestsPresenter__refresh", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getModel", 
    "_getQuestFromEvent", 
    "_onLoading", 
    "_rawUpdate", 
    "createToolTipContent", 
    "hasDeferModelUpdate", 
    "isVisible", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__handleBattleResultsPosted

- Kind: method
- Signature: (self, reusableInfo, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reusableInfo", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__initModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMarkAsViewed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMissionClick

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onProgressSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onVehicleLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._getModel

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._getQuestFromEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.hasDeferModelUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleOverlapCtrlMixin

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleOverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattleRoyaleProgressionQuestTooltip__battleRoyale", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_getRewardsSortKey", 
    "_getSettings"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip._fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/progression_quest_tooltip.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip._getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/progression_quest_tooltip.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip._getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/progression_quest_tooltip.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getActiveDateTimeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getDailyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getDateTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pCur"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getTillTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getWeeklyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel.getDailyProgressResetTimeDelta

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel.getTimerMsg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PROGRESSION_COMPLETE_TOKEN", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.isFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.saveCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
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
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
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
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonusType", 
      "iconType", 
      "sortDirection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "rating"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getQuests", 
    "getQuestsType", 
    "onMarkAsViewed", 
    "onMissionClick", 
    "setQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/quests_list_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/quests_list_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.getQuestsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/quests_list_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.setQuests

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/quests_list_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Kind: method
- Signature: (self, uniqueID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GROUP", 
    "_notifyVisibilityChanged", 
    "_widgetService", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter._notifyVisibilityChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/base_child_presenter.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/base_child_presenter.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE_PASS", 
    "EVENTS", 
    "MISSIONS", 
    "PERSONAL_MISSIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getCommonConditionId", 
    "getCountdown", 
    "getMissionType", 
    "getSpecialConditionIds", 
    "getSpecialConditionIdsType", 
    "setBonuses", 
    "setCommonConditionId", 
    "setCountdown", 
    "setMissionType", 
    "setSpecialConditionIds"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getCommonConditionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getCountdown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getMissionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getSpecialConditionIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getSpecialConditionIdsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setCommonConditionId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setCountdown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setMissionType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setSpecialConditionIds

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.fillViewModelsArray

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.findFirst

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.getBonusPacker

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
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/bonus_packer.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.getLastSeenQuestData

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
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/br_helpers/account_settings.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.needToUpdateQuestsInModel

- Kind: function
- Signature: (quests, questsInModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "quests", 
      "questsInModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.packMissionItem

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.packQuestBonuses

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
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/bonus_packer.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.setLastSeenQuestData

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
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/br_helpers/account_settings.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.showProgressionView

- Kind: function
- Signature: (activeTab=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "activeTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/shared/event_dispatcher.py", 
    "first_line": 45, 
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

- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip._fillViewModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker._BRDailyQuestUIDataPacker__resolveQuestIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker._packBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker.pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BRDailyQuestUIDataPacker — INHERITS → gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getAvailability (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getTimeLeft (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__handleBattleResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__initModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMissionClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onProgressSettingsChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSpaceCreate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSyncCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onVehicleLoaded (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__refresh (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._getModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._getQuestFromEvent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter._rawUpdate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.isVisible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.hasDeferModelUpdate (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — INHERITS → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoayaleQuestsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleOverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleOverlapCtrlMixin — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip._fillViewModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip._getSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.BattleRoyaleProgressionQuestTooltip — INHERITS → gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getDateTimeString (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getTillTimeString (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel.getTimerMsg (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.EventInfoModel — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBRProgressionOnTokensController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getResultsVO (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.postResult (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.requestEmblem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.requestResults (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.start (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.stop (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isStarted (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.destroy (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getAnchorParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.refreshSpace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.removeVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spaceLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.inited (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isModelLoaded (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isPremium (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.space (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spaceID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spaceInited (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.spacePath (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.videoCameraController (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace.visibilityMask (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.getQuestsType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.setQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter._notifyVisibilityChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter.isVisible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.UserMissionGroups — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getBonusesType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getCommonConditionId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getCountdown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getMissionType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getSpecialConditionIds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getSpecialConditionIdsType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setCommonConditionId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setCountdown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setMissionType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setSpecialConditionIds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel — INHERITS → gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.quests_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:01Z | runtime_introspection | Read-only REPL inventory: 265 symbols and 260 relationships.
