# comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip runtime API

- Module: comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:47Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BaseQuestTooltip", 
    "BattleQuestTooltip", 
    "DailyQuestUIDataPacker", 
    "EventInfoModel", 
    "R", 
    "ViewSettings", 
    "WidgetQuestModel", 
    "absolute_import", 
    "fillViewModelsArray", 
    "getComp7LightBonusPacker", 
    "packMissionItem", 
    "packQuestBonuses"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_finalize", 
    "_getRewardsSortKey", 
    "_getSettings", 
    "_itemsCache", 
    "_onLoading", 
    "_packBonuses", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip._fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip._getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip._getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip._packBonuses

- Kind: method
- Signature: (self, model, data, bonusPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BattleQuestTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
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

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BattleQuestTooltip._fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BattleQuestTooltip"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BattleQuestTooltip._getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BattleQuestTooltip"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BattleQuestTooltip._getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BattleQuestTooltip"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.DailyQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_resolveQuestIcon", 
    "eventsCache", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.DailyQuestUIDataPacker._resolveQuestIcon

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.DailyQuestUIDataPacker"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.DailyQuestUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.DailyQuestUIDataPacker"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel._getActiveDateTimeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel._getDailyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel._getDateTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel._getTillTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel._getWeeklyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel.getDailyProgressResetTimeDelta

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel.getTimerMsg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings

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

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.getCommonConditionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.getCountdown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.getMissionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.getSpecialConditionIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.getSpecialConditionIdsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.setCommonConditionId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.setCountdown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.setMissionType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.setSpecialConditionIds

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.getComp7LightBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.packMissionItem

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.packQuestBonuses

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

- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip._fillViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip._getSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip._packBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BaseQuestTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BattleQuestTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BattleQuestTooltip._fillViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BattleQuestTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BattleQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BattleQuestTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BattleQuestTooltip._getSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.BattleQuestTooltip — INHERITS → gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.DailyQuestUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.DailyQuestUIDataPacker._resolveQuestIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.DailyQuestUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.DailyQuestUIDataPacker.pack (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.DailyQuestUIDataPacker — INHERITS → gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel._getDateTimeString (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel._getStatus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel._getTillTimeString (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel.getTimerMsg (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.EventInfoModel — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings.flags (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings.model (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings.proxy (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.getBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.getBonusesType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.getCommonConditionId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.getCountdown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.getMissionType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.getSpecialConditionIds (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.getSpecialConditionIdsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.setBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.setCommonConditionId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.setCountdown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.setMissionType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel.setSpecialConditionIds (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quest_tooltip.WidgetQuestModel — INHERITS → gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:47Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 45 relationships.
