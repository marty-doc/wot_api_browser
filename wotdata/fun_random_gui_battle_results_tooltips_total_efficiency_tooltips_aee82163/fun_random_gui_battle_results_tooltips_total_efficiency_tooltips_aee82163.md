# fun_random.gui.battle_results.tooltips.total_efficiency_tooltips runtime API

- Module: fun_random.gui.battle_results.tooltips.total_efficiency_tooltips
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:16Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "CapturePointsParameter", 
    "DamageAssistedParameter", 
    "DamageBlockedByArmorParameter", 
    "DamageDealtParameter", 
    "DefencePointsParameter", 
    "EfficiencyParamConstants", 
    "EfficiencyTooltipsPacker", 
    "FunEfficiencyTooltipsPacker", 
    "FunTotalCapturePointsParameter", 
    "FunTotalDamageAssistedParameter", 
    "FunTotalDamageBlockedByArmorParameter", 
    "FunTotalDamageDealtParameter", 
    "FunTotalDefencePointsParameter", 
    "FunTotalKillsParameter", 
    "FunTotalSpottedParameter", 
    "FunTotalStunParameter", 
    "KillsParameter", 
    "R", 
    "SoftException", 
    "SpottedParameter", 
    "StunParameter", 
    "_FUN_PARAMETERS_TO_TOOLTIP_MAP", 
    "_STR_PATH", 
    "absolute_import", 
    "typing"
  ]
}

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.CapturePointsParameter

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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.CapturePointsParameter.getValues

- Kind: method
- Signature: (cls, playerResult, isAdditionalValuesVisible, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.CapturePointsParameter", 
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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageAssistedParameter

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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageAssistedParameter.getValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageAssistedParameter", 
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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageBlockedByArmorParameter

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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageBlockedByArmorParameter.getValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageBlockedByArmorParameter", 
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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageDealtParameter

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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageDealtParameter.getValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageDealtParameter", 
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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DefencePointsParameter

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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DefencePointsParameter.getValues

- Kind: method
- Signature: (cls, playerResult, isAdditionalValuesVisible, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DefencePointsParameter", 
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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyParamConstants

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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyParamConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyParamConstants", 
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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyTooltipsPacker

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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyTooltipsPacker._EfficiencyTooltipsPacker__packDetails

- Kind: method
- Signature: (detailsModel, values, labels)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyTooltipsPacker", 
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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyTooltipsPacker._getEfficiencyParameter

- Kind: method
- Signature: (paramType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyTooltipsPacker", 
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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyTooltipsPacker.packTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyTooltipsPacker", 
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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunEfficiencyTooltipsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TOOLTIPS", 
    "packTooltip"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker"
  ]
}

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunEfficiencyTooltipsPacker.packTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunEfficiencyTooltipsPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/tooltips/total_efficiency_tooltips.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalCapturePointsParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_TITLE"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter"
  ]
}

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalDamageAssistedParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_TITLE"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter"
  ]
}

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalDamageBlockedByArmorParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_TITLE"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter"
  ]
}

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalDamageDealtParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_TITLE"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter"
  ]
}

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalDefencePointsParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_TITLE"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter"
  ]
}

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalKillsParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_TITLE"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter"
  ]
}

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalSpottedParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_TITLE"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter"
  ]
}

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalStunParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_TITLE"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter"
  ]
}

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.KillsParameter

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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.KillsParameter.getStatuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.KillsParameter", 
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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.SoftException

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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.SpottedParameter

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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.StunParameter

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

### fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.StunParameter.getValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.StunParameter", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.CapturePointsParameter — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.CapturePointsParameter.getValues (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.CapturePointsParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageAssistedParameter — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageAssistedParameter.getValues (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageAssistedParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageBlockedByArmorParameter — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageBlockedByArmorParameter.getValues (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageBlockedByArmorParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageDealtParameter — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageDealtParameter.getValues (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DamageDealtParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DefencePointsParameter — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DefencePointsParameter.getValues (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.DefencePointsParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyParamConstants — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyParamConstants._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyParamConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyTooltipsPacker — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyTooltipsPacker._EfficiencyTooltipsPacker__packDetails (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyTooltipsPacker — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyTooltipsPacker._getEfficiencyParameter (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyTooltipsPacker — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyTooltipsPacker.packTooltip (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.EfficiencyTooltipsPacker — INHERITS → gui.battle_results.presenters.packers.interfaces.ITooltipPacker (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunEfficiencyTooltipsPacker — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunEfficiencyTooltipsPacker.packTooltip (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunEfficiencyTooltipsPacker — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalCapturePointsParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalDamageAssistedParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalDamageBlockedByArmorParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalDamageDealtParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalDefencePointsParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalKillsParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalSpottedParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.FunTotalStunParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.KillsParameter — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.KillsParameter.getStatuses (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.KillsParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.SpottedParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.StunParameter — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.StunParameter.getValues (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips.StunParameter — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.total_efficiency_tooltips — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:16Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 33 relationships.
