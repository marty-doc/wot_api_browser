# gui.battle_results.presenters.packers.tooltips.efficiency_tooltips runtime API

- Module: gui.battle_results.presenters.packers.tooltips.efficiency_tooltips
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:44:05Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BaseParameter", 
    "CapturePointsParameter", 
    "CriticalDamageGroupModel", 
    "CriticalDamageTooltipModel", 
    "CriticalDamageTooltipPacker", 
    "DEATH_REASON_ALIVE", 
    "DamageAssistedParameter", 
    "DamageBlockedByArmorParameter", 
    "DamageDealtParameter", 
    "DefencePointsParameter", 
    "EfficiencyItemModel", 
    "EfficiencyParamConstants", 
    "EfficiencyTooltipsPacker", 
    "ITooltipPacker", 
    "KillsParameter", 
    "PARAMETERS_TO_TOOLTIP_MAP", 
    "R", 
    "SoftException", 
    "SpottedParameter", 
    "StunParameter", 
    "Unit", 
    "_IMG_PATH", 
    "_STR_PATH", 
    "fillResourcesArray", 
    "getArmorValues", 
    "getAssistValues", 
    "getCapturePointsValues", 
    "getDamageValues", 
    "getDefencePointsValues", 
    "getEnemies", 
    "getEnemyInfo", 
    "getKilledReasons", 
    "getPlayerResults", 
    "getStunValues", 
    "typing"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_ITEM_LABELS", 
    "_STATUS", 
    "_TITLE", 
    "_UNITS_TO_RESOURCE_IDS_MAP", 
    "getDescription", 
    "getIcon", 
    "getLables", 
    "getStatuses", 
    "getTitle", 
    "getValues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getDescription

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getLables

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getStatuses

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getTitle

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getValues

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_ITEM_LABELS", 
    "_TITLE", 
    "getValues"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter.getValues

- Kind: method
- Signature: (cls, playerResult, isAdditionalValuesVisible, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CRITICAL_DEVICES", 
    "DESTROYED_DEVICES", 
    "DESTROYED_TANKMENS", 
    "_initialize", 
    "getDamageGroup", 
    "getValue", 
    "setDamageGroup", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.getDamageGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.setDamageGroup

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CRITICAL_DAMAGE", 
    "_initialize", 
    "getDetails", 
    "getDetailsType", 
    "getParamType", 
    "setDetails", 
    "setParamType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.getDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.getDetailsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.getParamType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.setDetails

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.setParamType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_packDetails", 
    "_packDetailsGroup", 
    "packTooltip"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.ITooltipPacker"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker._packDetails

- Kind: method
- Signature: (cls, detailsModel, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker._packDetailsGroup

- Kind: method
- Signature: (detailsModel, crits, groupType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker.packTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DEATH_REASON_ALIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_ITEM_LABELS", 
    "_TITLE", 
    "getValues"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter.getValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_ITEM_LABELS", 
    "_TITLE", 
    "getValues"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter.getValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_ITEM_LABELS", 
    "_TITLE", 
    "getValues"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter.getValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_ITEM_LABELS", 
    "_TITLE", 
    "getValues"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter.getValues

- Kind: method
- Signature: (cls, playerResult, isAdditionalValuesVisible, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getLabel", 
    "getValue", 
    "getValueType", 
    "setLabel", 
    "setValue", 
    "setValueType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.getValueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.setValueType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyParamConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CAPTURE_POINTS", 
    "DAMAGE_ASSISTED", 
    "DAMAGE_BLOCKED_BY_ARMOR", 
    "DAMAGE_DEALT", 
    "DROPPED_CAPTURE_POINTS", 
    "KILLS", 
    "SPOTTED", 
    "STUN", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyParamConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyParamConstants"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EfficiencyTooltipsPacker__packDetails", 
    "_TOOLTIPS", 
    "_getEfficiencyParameter", 
    "packTooltip"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.ITooltipPacker"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker._EfficiencyTooltipsPacker__packDetails

- Kind: method
- Signature: (detailsModel, values, labels)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker._getEfficiencyParameter

- Kind: method
- Signature: (paramType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker.packTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.ITooltipPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "packTooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.ITooltipPacker.packTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.ITooltipPacker"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_STATUS", 
    "_TITLE", 
    "getStatuses"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter.getStatuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_TITLE"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_ITEM_LABELS", 
    "_TITLE", 
    "getValues"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter.getValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter"
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.Unit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COUNT", 
    "SEC", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.fillResourcesArray

- Kind: function
- Signature: (resources, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getArmorValues

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getAssistValues

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getCapturePointsValues

- Kind: function
- Signature: (playerResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getDamageValues

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getDefencePointsValues

- Kind: function
- Signature: (playerResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getEnemies

- Kind: function
- Signature: (reusable, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getEnemyInfo

- Kind: function
- Signature: (userName, reusable, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getKilledReasons

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getPlayerResults

- Kind: function
- Signature: (battleResults, userName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getStunValues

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

- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getDescription (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getIcon (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getLables (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getStatuses (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getTitle (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter.getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.getDamageGroup (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.getValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.setDamageGroup (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.setValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.getDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.getDetailsType (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.getParamType (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.setDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.setParamType (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker._packDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker._packDetailsGroup (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker.packTooltip (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker — INHERITS → gui.battle_results.presenters.packers.interfaces.ITooltipPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter.getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter.getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter.getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter.getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.getLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.getValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.getValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.setLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.setValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.setValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyParamConstants — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyParamConstants._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyParamConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker._EfficiencyTooltipsPacker__packDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker._getEfficiencyParameter (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker.packTooltip (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker — INHERITS → gui.battle_results.presenters.packers.interfaces.ITooltipPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.ITooltipPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.ITooltipPacker.packTooltip (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.ITooltipPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter.getStatuses (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter — DECLARES_METHOD → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter.getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.Unit — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:05Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 58 relationships.
