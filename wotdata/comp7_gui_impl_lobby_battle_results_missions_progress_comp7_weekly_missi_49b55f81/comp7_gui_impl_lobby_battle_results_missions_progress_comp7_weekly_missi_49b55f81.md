# comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress runtime API

- Module: comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:58Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "Comp7QuestType", 
    "Comp7TokenQuestPacker", 
    "Comp7WeeklyMissionsProgressPresenter", 
    "Comp7WeeklyQuestPacker", 
    "Comp7WeeklyQuestProgressModel", 
    "Comp7WeeklyQuestsProgressModel", 
    "IComp7WeeklyQuestsController", 
    "IProgressionCategoryPresenter", 
    "R", 
    "ViewComponent", 
    "absolute_import", 
    "conditions", 
    "dependency", 
    "fillViewModelsArray", 
    "first", 
    "getBattleResults", 
    "getComp7QuestType", 
    "getComp7WeeklyQuestsCompleteToken", 
    "getReceivedTokensInfo", 
    "getWeeklyPBSBonusPacker", 
    "isComp7Quest", 
    "packQuestBonuses", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7TokenQuestPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7TokenQuestPacker.getData

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7TokenQuestPacker"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_Comp7WeeklyMissionsProgressPresenter__comp7WeeklyQuestsCtrl", 
    "_Comp7WeeklyMissionsProgressPresenter__getEarnedPoints", 
    "_Comp7WeeklyMissionsProgressPresenter__getNeededTokensCount", 
    "_Comp7WeeklyMissionsProgressPresenter__getNextTokenQuest", 
    "_Comp7WeeklyMissionsProgressPresenter__getTokenQuestProgress", 
    "_Comp7WeeklyMissionsProgressPresenter__packBonuses", 
    "_Comp7WeeklyMissionsProgressPresenter__packQuestModel", 
    "_Comp7WeeklyMissionsProgressPresenter__packUncompletedTokenQuestModel", 
    "_Comp7WeeklyMissionsProgressPresenter__updateModel", 
    "_Comp7WeeklyMissionsProgressPresenter__updateRewardsInTooltips", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTip", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getEarnedPoints

- Kind: method
- Signature: (self, data, pCur, pPrev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNeededTokensCount

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNextTokenQuest

- Kind: method
- Signature: (self, currentProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getTokenQuestProgress

- Kind: method
- Signature: (self, questTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packBonuses

- Kind: method
- Signature: (self, model, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packQuestModel

- Kind: method
- Signature: (self, quest, pCur, pPrev, reset, complete, questTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packUncompletedTokenQuestModel

- Kind: method
- Signature: (self, questTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateRewardsInTooltips

- Kind: method
- Signature: (self, qID, packedBonuses, packedTooltips)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_Comp7WeeklyQuestPacker__comp7Controller", 
    "_Comp7WeeklyQuestPacker__getQuestState", 
    "_Comp7WeeklyQuestPacker__hasSuitableVehicles", 
    "_Comp7WeeklyQuestPacker__isComp7Available", 
    "_Comp7WeeklyQuestPacker__isUnavailablePeriod", 
    "getData", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker.getData

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker.pack

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getCurrentProgress", 
    "getDescription", 
    "getEarned", 
    "getIconKey", 
    "getId", 
    "getIsCompleted", 
    "getTotalProgress", 
    "setBonuses", 
    "setCurrentProgress", 
    "setDescription", 
    "setEarned", 
    "setIconKey", 
    "setId", 
    "setIsCompleted", 
    "setTotalProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getEarned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getIconKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getTotalProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setEarned

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setIconKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setIsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setTotalProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getWeeklyQuests", 
    "getWeeklyQuestsType", 
    "setWeeklyQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel.getWeeklyQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel.getWeeklyQuestsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel.setWeeklyQuests

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IComp7WeeklyQuestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getQuests", 
    "onWeeklyQuestsUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IComp7WeeklyQuestsController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IComp7WeeklyQuestsController"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getPathToResource", 
    "getViewAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.getBattleResults

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.getComp7QuestType

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.getComp7WeeklyQuestsCompleteToken

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.getReceivedTokensInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.getWeeklyPBSBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.isComp7Quest

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.packQuestBonuses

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

- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType.isVisible (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7QuestType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7TokenQuestPacker — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7TokenQuestPacker.getData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7TokenQuestPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getEarnedPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNeededTokensCount (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNextTokenQuest (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getTokenQuestProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packQuestModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packUncompletedTokenQuestModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateRewardsInTooltips (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.getPathToResource (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.getViewAlias (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyMissionsProgressPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker.getData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker.pack (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getBonusesType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getCurrentProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getEarned (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getIconKey (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getId (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getIsCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.getTotalProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setCurrentProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setEarned (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setIconKey (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setId (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setIsCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel.setTotalProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel.getWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel.getWeeklyQuestsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel.setWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.Comp7WeeklyQuestsProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IComp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IComp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IComp7WeeklyQuestsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.IProgressionCategoryPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._constructChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._getChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._getRoot (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._initChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._prepareChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._registerChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._removeChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._setChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.setEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.dependencies (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent.dependents (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress — IMPORTS → gui.server_events.conditions (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.missions_progress.comp7_weekly_missions_progress — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:58Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 80 relationships.
