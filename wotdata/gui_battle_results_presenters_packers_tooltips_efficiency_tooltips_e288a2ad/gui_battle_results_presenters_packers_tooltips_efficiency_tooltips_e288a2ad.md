# gui.battle_results.presenters.packers.tooltips.efficiency_tooltips runtime API

- Module: gui.battle_results.presenters.packers.tooltips.efficiency_tooltips
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:22Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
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
  "attribute_count": 12, 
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
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getLables

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getStatuses

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getTitle

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getValues

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "playerResult", 
      "isAdditionalValuesVisible", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/critical_damage_group_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.getDamageGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/critical_damage_group_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/critical_damage_group_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.setDamageGroup

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/critical_damage_group_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/critical_damage_group_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/critical_damage_tooltip_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.getDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/critical_damage_tooltip_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.getDetailsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/critical_damage_tooltip_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.getParamType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/critical_damage_tooltip_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.setDetails

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/critical_damage_tooltip_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.setParamType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/critical_damage_tooltip_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "detailsModel", 
      "battleResults", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker._packDetailsGroup

- Kind: method
- Signature: (detailsModel, crits, groupType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "detailsModel", 
      "crits", 
      "groupType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker.packTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 5, 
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
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "playerResult", 
      "_", 
      "isZeroValuesVisible"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "playerResult", 
      "_", 
      "isZeroValuesVisible"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "playerResult", 
      "_", 
      "isZeroValuesVisible"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "playerResult", 
      "isAdditionalValuesVisible", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/efficiency_item_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/efficiency_item_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/efficiency_item_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.getValueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/efficiency_item_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/efficiency_item_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/efficiency_item_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.setValueType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/tooltips/efficiency_item_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyParamConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyParamConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/efficiency_param_constants.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "detailsModel", 
      "values", 
      "labels"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker._getEfficiencyParameter

- Kind: method
- Signature: (paramType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "paramType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker.packTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.ITooltipPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.ITooltipPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "reusable", 
      "results", 
      "userName", 
      "isZeroValuesVisible"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "attribute_count": 3, 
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
  "attribute_count": 5, 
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
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "playerResult", 
      "_", 
      "isZeroValuesVisible"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.Unit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "resources", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getArmorValues

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "playerResult", 
      "isZeroValuesVisible"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getAssistValues

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "playerResult", 
      "isZeroValuesVisible"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getCapturePointsValues

- Kind: function
- Signature: (playerResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "playerResult"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getDamageValues

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "playerResult", 
      "isZeroValuesVisible"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getDefencePointsValues

- Kind: function
- Signature: (playerResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "playerResult"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getEnemies

- Kind: function
- Signature: (reusable, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "reusable", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/common.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getEnemyInfo

- Kind: function
- Signature: (userName, reusable, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "userName", 
      "reusable", 
      "results"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getKilledReasons

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "reusable", 
      "results", 
      "userName", 
      "isZeroValuesVisible"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getPlayerResults

- Kind: function
- Signature: (battleResults, userName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "battleResults", 
      "userName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getStunValues

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "playerResult", 
      "isZeroValuesVisible"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.py", 
    "first_line": 47, 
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

- 2026-12-17T12:07:22Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 58 relationships.
