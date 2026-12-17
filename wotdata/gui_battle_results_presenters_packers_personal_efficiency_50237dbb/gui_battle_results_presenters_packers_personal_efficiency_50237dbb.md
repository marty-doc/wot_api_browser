# gui.battle_results.presenters.packers.personal_efficiency runtime API

- Module: gui.battle_results.presenters.packers.personal_efficiency
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:20Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.personal_efficiency

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DetailedPersonalEfficiencyItemModel", 
    "EFFICIENCY_ITEMS_TO_PROPERTIES", 
    "IBattleResultsPacker", 
    "PersonalEfficiency", 
    "PersonalEfficiencyModel", 
    "ValueType", 
    "_RECORD", 
    "typing"
  ]
}

### gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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

### gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.getParamType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.setParamType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker.updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "ctx", 
      "isFullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DEFAULT_PARAMS", 
    "_EFFICIENCY_ITEM_MODEL_CLS", 
    "_PARAMETERS", 
    "_VALUE_EXTRACTORS", 
    "_VALUE_TYPES", 
    "_createParameterModel", 
    "_getParameterList", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency._createParameterModel

- Kind: method
- Signature: (cls, parameter, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "parameter", 
      "vehicleInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/personal_efficiency.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency._getParameterList

- Kind: method
- Signature: (cls, vehicle, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/personal_efficiency.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/personal_efficiency.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getParamType", 
    "getValue", 
    "getValueType", 
    "setParamType", 
    "setValue", 
    "setValueType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/personal_efficiency_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.getParamType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/personal_efficiency_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/personal_efficiency_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.getValueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/personal_efficiency_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.setParamType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/personal_efficiency_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/personal_efficiency_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.setValueType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/personal_efficiency_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_efficiency.ValueType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "INTEGER", 
    "NON_NEGATIVE_INTEGER", 
    "TIME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.battle_results.presenters.packers.personal_efficiency._RECORD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.getParamType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.getValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.setParamType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel.setValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.DetailedPersonalEfficiencyItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.IBattleResultsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.getParamType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.getValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.getValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.setParamType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.setValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel.setValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiencyModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency._createParameterModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency._getParameterList (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_efficiency.PersonalEfficiency — INHERITS → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_efficiency.ValueType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_efficiency._RECORD — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_efficiency — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:20Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 24 relationships.
