# comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip runtime API

- Module: comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:08Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "Comp7WeeklyQuestPacker", 
    "IComp7WeeklyQuestsController", 
    "R", 
    "State", 
    "ViewImpl", 
    "ViewSettings", 
    "WeeklyQuestWidgetTooltip", 
    "WeeklyQuestWidgetTooltipModel", 
    "absolute_import", 
    "dependency", 
    "fillIntsArray", 
    "fillViewModelsArray", 
    "getComp7BonusPacker", 
    "packQuestBonuses"
  ]
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker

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

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker.getData

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker.pack

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.IComp7WeeklyQuestsController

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

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.IComp7WeeklyQuestsController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.IComp7WeeklyQuestsController"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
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

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__getQuestsState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "QUESTS_PER_WEEK", 
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getDescription", 
    "getQuestNumbersToRewards", 
    "getQuestNumbersToRewardsType", 
    "getQuestsPassed", 
    "getState", 
    "getTimeToNewQuests", 
    "getTotalQuests", 
    "setBonuses", 
    "setDescription", 
    "setQuestNumbersToRewards", 
    "setQuestsPassed", 
    "setState", 
    "setTimeToNewQuests", 
    "setTotalQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getQuestNumbersToRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getQuestNumbersToRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getQuestsPassed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getTimeToNewQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getTotalQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setQuestNumbersToRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setQuestsPassed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setTimeToNewQuests

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setTotalQuests

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.fillIntsArray

- Kind: function
- Signature: (numbers, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.getComp7BonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.packQuestBonuses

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

- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker.getData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker.pack (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.IComp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.IComp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.IComp7WeeklyQuestsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.State — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getBonusesType (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getQuestNumbersToRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getQuestNumbersToRewardsType (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getQuestsPassed (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getTimeToNewQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getTotalQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setQuestNumbersToRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setQuestsPassed (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setTimeToNewQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setTotalQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__getQuestsState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:08Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 55 relationships.
