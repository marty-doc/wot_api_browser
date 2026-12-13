# gui.impl.lobby.battle_results.tooltips_packers runtime API

- Module: gui.impl.lobby.battle_results.tooltips_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:54:32Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.tooltips_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseCaptureInfoModel", 
    "BattleEfficiencyTooltipsPacker", 
    "CapturePointsParameter", 
    "DETAILED_PARAMETERS_TO_TOOLTIP_MAP", 
    "DamageAssistedParameter", 
    "DamageBlockedByArmorParameter", 
    "DamageDealtParameter", 
    "DefencePointsParameter", 
    "DetailedPersonalEfficiencyItemModel", 
    "EfficiencyTooltipsPacker", 
    "KillsParameter", 
    "SpottedParameter", 
    "StunParameter", 
    "inspect"
  ]
}

### gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CAPTURE_POINTS", 
    "DROPPED_CAPTURE_POINTS", 
    "_initialize", 
    "getCapturePoints", 
    "getDroppedCapturePoints", 
    "setCapturePoints", 
    "setDroppedCapturePoints"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel"
}

### gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.getCapturePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel"
}

### gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.getDroppedCapturePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel"
}

### gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.setCapturePoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel"
}

### gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.setDroppedCapturePoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel"
}

### gui.impl.lobby.battle_results.tooltips_packers.BattleEfficiencyTooltipsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TOOLTIPS", 
    "_getEfficiencyParameter"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker"
  ]
}

### gui.impl.lobby.battle_results.tooltips_packers.BattleEfficiencyTooltipsPacker._getEfficiencyParameter

- Kind: method
- Signature: (paramType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.BattleEfficiencyTooltipsPacker"
}

### gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter.getValues

- Kind: method
- Signature: (cls, playerResult, isAdditionalValuesVisible, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter"
}

### gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter.getValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter"
}

### gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter.getValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter"
}

### gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter.getValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter"
}

### gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter.getValues

- Kind: method
- Signature: (cls, playerResult, isAdditionalValuesVisible, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter"
}

### gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CRITICAL_DAMAGE", 
    "DAMAGE_ASSISTED", 
    "DAMAGE_BLOCKED_BY_ARMOR", 
    "DAMAGE_DEALT", 
    "KILLED", 
    "NO_DAMAGE_DIRECT_HITS_RECIEVEVD", 
    "PIERCINGS", 
    "RICKOCHETS_RECEIVED", 
    "SPOTTED", 
    "STUN", 
    "STUN_COUNT", 
    "_initialize", 
    "getParamType", 
    "getValue", 
    "setParamType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel"
}

### gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.getParamType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel"
}

### gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel"
}

### gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.setParamType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel"
}

### gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel"
}

### gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker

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

### gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker._EfficiencyTooltipsPacker__packDetails

- Kind: method
- Signature: (detailsModel, values, labels)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker"
}

### gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker._getEfficiencyParameter

- Kind: method
- Signature: (paramType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker"
}

### gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker.packTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker"
}

### gui.impl.lobby.battle_results.tooltips_packers.KillsParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.KillsParameter.getStatuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.KillsParameter"
}

### gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.StunParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.StunParameter.getValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.StunParameter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.getCapturePoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.getDroppedCapturePoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.setCapturePoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.setDroppedCapturePoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.BattleEfficiencyTooltipsPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.BattleEfficiencyTooltipsPacker._getEfficiencyParameter (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.BattleEfficiencyTooltipsPacker — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter.getValues (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter.getValues (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter.getValues (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter.getValues (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter.getValues (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.getParamType (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.getValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.setParamType (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.setValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker._EfficiencyTooltipsPacker__packDetails (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker._getEfficiencyParameter (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker.packTooltip (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker — INHERITS → gui.battle_results.presenters.packers.interfaces.ITooltipPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.KillsParameter — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.KillsParameter.getStatuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.KillsParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.StunParameter — DECLARES_METHOD → gui.impl.lobby.battle_results.tooltips_packers.StunParameter.getValues (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.StunParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers — IMPORTS → inspect (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:32Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 34 relationships.
