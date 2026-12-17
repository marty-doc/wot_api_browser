# gui.battle_results.presenters.packers.team.statistics_packer runtime API

- Module: gui.battle_results.presenters.packers.team.statistics_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:21Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.team.statistics_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DetailedStatsParameterModel", 
    "IStatisticsPacker", 
    "REGULAR_PARAMETERS", 
    "RegularParamType", 
    "SimpleStatsParameterModel", 
    "SoftException", 
    "Statistics", 
    "deepcopy", 
    "typing"
  ]
}

### gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getDetails", 
    "getDetailsType", 
    "setDetails"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.simple_stats_parameter_model.SimpleStatsParameterModel"
  ]
}

### gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_stats_parameter_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel.getDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_stats_parameter_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel.getDetailsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_stats_parameter_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel.setDetails

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_stats_parameter_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.IStatisticsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.team.statistics_packer.IStatisticsPacker.packModel

- Kind: method
- Signature: (cls, model, info, battleResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.IStatisticsPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "info", 
      "battleResult"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.RegularParamType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ARTILLERYSTRIKE", 
    "CAPTUREPOINTSVAL", 
    "DAMAGEASSISTED", 
    "DAMAGEASSISTEDSELF", 
    "DAMAGEASSISTEDSTUN", 
    "DAMAGEASSISTEDSTUNSELF", 
    "DAMAGEBLOCKEDBYARMOR", 
    "DAMAGEDEALT", 
    "DAMAGEDKILLED", 
    "DIRECTHITSRECEIVED", 
    "EXPLOSIONHITS", 
    "EXPLOSIONHITSRECEIVED", 
    "HITS", 
    "MILEAGE", 
    "NODAMAGEDIRECTHITSRECEIVED", 
    "PIERCINGSRECEIVED", 
    "SHOTS", 
    "SNIPERDAMAGEDEALT", 
    "SPOTTED", 
    "STUNDURATION", 
    "STUNNUM", 
    "TEAMHITSDAMAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getLabel", 
    "getLabelKey", 
    "getParamValueType", 
    "getValue", 
    "getValueType", 
    "setLabel", 
    "setLabelKey", 
    "setParamValueType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/simple_stats_parameter_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/simple_stats_parameter_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getLabelKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/simple_stats_parameter_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getParamValueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/simple_stats_parameter_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/simple_stats_parameter_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getValueType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/simple_stats_parameter_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/simple_stats_parameter_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setLabelKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/simple_stats_parameter_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setParamValueType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/simple_stats_parameter_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/simple_stats_parameter_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.SoftException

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

### gui.battle_results.presenters.packers.team.statistics_packer.Statistics

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_STATS_PARAMETERS", 
    "_Statistics__ALL_PARAMETERS", 
    "_Statistics__packDetails", 
    "_Statistics__packParameter", 
    "_Statistics__packValue", 
    "_getAllParameters", 
    "_packParamLabel", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IStatisticsPacker"
  ]
}

### gui.battle_results.presenters.packers.team.statistics_packer.Statistics._Statistics__packDetails

- Kind: method
- Signature: (cls, detailsModel, paramType, info, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.Statistics", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "detailsModel", 
      "paramType", 
      "info", 
      "battleResults"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/statistics_packer.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.Statistics._Statistics__packParameter

- Kind: method
- Signature: (cls, model, paramSettings, info, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.Statistics", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "paramSettings", 
      "info", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/statistics_packer.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.Statistics._Statistics__packValue

- Kind: method
- Signature: (cls, model, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.Statistics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "values"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/statistics_packer.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.Statistics._getAllParameters

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.Statistics", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/statistics_packer.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.Statistics._packParamLabel

- Kind: method
- Signature: (cls, model, paramSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.Statistics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "paramSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/statistics_packer.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.Statistics.packModel

- Kind: method
- Signature: (cls, model, info, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.team.statistics_packer.Statistics", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "info", 
      "battleResults"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/team/statistics_packer.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.team.statistics_packer.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "memo", 
      "_nil"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 145, 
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

- gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel.getDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel.getDetailsType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel.setDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.DetailedStatsParameterModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.simple_stats_parameter_model.SimpleStatsParameterModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.statistics_packer.IStatisticsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.IStatisticsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.IStatisticsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.statistics_packer.RegularParamType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getLabelKey (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getParamValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.getValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setLabelKey (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setParamValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel.setValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.SimpleStatsParameterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.statistics_packer.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.statistics_packer.Statistics — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.Statistics._Statistics__packDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.Statistics — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.Statistics._Statistics__packParameter (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.Statistics — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.Statistics._Statistics__packValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.Statistics — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.Statistics._getAllParameters (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.Statistics — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.Statistics._packParamLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.Statistics — DECLARES_METHOD → gui.battle_results.presenters.packers.team.statistics_packer.Statistics.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.team.statistics_packer.Statistics — INHERITS → gui.battle_results.presenters.packers.interfaces.IStatisticsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.team.statistics_packer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:21Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 28 relationships.
