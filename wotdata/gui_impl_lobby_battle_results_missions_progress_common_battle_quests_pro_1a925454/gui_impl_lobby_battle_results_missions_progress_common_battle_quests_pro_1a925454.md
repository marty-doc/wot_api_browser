# gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress runtime API

- Module: gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:15Z
- Symbols: 161
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BackportTooltipWindow", 
    "BattleQuestUIDataPacker", 
    "CommonBattleQuestProgressModel", 
    "CommonBattleQuestsProgressModel", 
    "CommonBattleQuestsProgressPresenter", 
    "EventStatus", 
    "ExtendedTextTooltip", 
    "IEventsCache", 
    "IProgressionCategoryPresenter", 
    "MAX_BONUS_LIMIT", 
    "R", 
    "TokenUIDataPacker", 
    "TooltipData", 
    "ViewComponent", 
    "args2params", 
    "conditions", 
    "constants", 
    "dependency", 
    "getBattleResults", 
    "getDefaultBonusPacker", 
    "getReceivedTokensInfo", 
    "packBonusesWithTokensConvertionIfCompleted", 
    "showBattleQuest", 
    "time_utils"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._fillBonusesArray

- Kind: method
- Signature: (bonusModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._getHeader

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._getHeaderCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._getHeaderWithCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BackportTooltipWindow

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

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getBonusPacker", 
    "_packBonusConds", 
    "_packBonuses", 
    "_packDefaultConds", 
    "_packModel", 
    "_packPostBattleConds", 
    "getTooltipData", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.EventUIDataPacker"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packBonusConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packBonuses

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packDefaultConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packPostBattleConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker.getTooltipData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getAvailable", 
    "getCurrentCompletionCount", 
    "getDefaultMaxCompletionCount", 
    "getGuiDisabled", 
    "getHidden", 
    "getIcon", 
    "getMaxCompletionCount", 
    "getNavigationEnabled", 
    "setAvailable", 
    "setCurrentCompletionCount", 
    "setDefaultMaxCompletionCount", 
    "setGuiDisabled", 
    "setHidden", 
    "setIcon", 
    "setMaxCompletionCount", 
    "setNavigationEnabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.quest_model.QuestModel"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getCurrentCompletionCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getDefaultMaxCompletionCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getGuiDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getMaxCompletionCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getNavigationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setCurrentCompletionCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setDefaultMaxCompletionCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setGuiDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setHidden

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setMaxCompletionCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setNavigationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getCommonQuests", 
    "getCommonQuestsType", 
    "onNavigate", 
    "setCommonQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel.getCommonQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel.getCommonQuestsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel.setCommonQuests

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CommonBattleQuestsProgressPresenter__createModel", 
    "_CommonBattleQuestsProgressPresenter__eventsCache", 
    "_CommonBattleQuestsProgressPresenter__getTooltipData", 
    "_CommonBattleQuestsProgressPresenter__onEventsUpdate", 
    "_CommonBattleQuestsProgressPresenter__onNavigate", 
    "_CommonBattleQuestsProgressPresenter__setQuestNavigationStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "createToolTip", 
    "createToolTipContent", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__createModel

- Kind: method
- Signature: (self, event, pCur, pPrev, isCompleted, questTokensConvertion, questTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onEventsUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onNavigate

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__setQuestNavigationStatus

- Kind: method
- Signature: (self, quest, questModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._updateProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.EventStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "DONE", 
    "LOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache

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

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter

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

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.MAX_BONUS_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TokenUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.EventUIDataPacker"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TokenUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TokenUIDataPacker"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent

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

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.getBattleResults

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.getDefaultBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.getReceivedTokensInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.packBonusesWithTokensConvertionIfCompleted

- Kind: function
- Signature: (pCur, model, event, questTokensConvertion, questTokensCount, tooltipData, bonusPacker, complete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.showBattleQuest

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

- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.AdditionalRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packBonusConds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packDefaultConds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker._packPostBattleConds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker.pack (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.BattleQuestUIDataPacker — INHERITS → gui.shared.missions.packers.events.EventUIDataPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getCurrentCompletionCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getDefaultMaxCompletionCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getGuiDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getHidden (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getMaxCompletionCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.getNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setCurrentCompletionCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setDefaultMaxCompletionCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setGuiDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setHidden (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setMaxCompletionCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel.setNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestProgressModel — INHERITS → gui.impl.gen.view_models.common.missions.quest_model.QuestModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel.getCommonQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel.getCommonQuestsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel.setCommonQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__createModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onEventsUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__setQuestNavigationStatus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.EventStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ExtendedTextTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.IProgressionCategoryPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TokenUIDataPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TokenUIDataPacker.pack (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TokenUIDataPacker — INHERITS → gui.shared.missions.packers.events.EventUIDataPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress — IMPORTS → constants (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress — IMPORTS → gui.server_events.conditions (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:14Z | runtime_introspection | Read-only REPL inventory: 161 symbols and 158 relationships.
