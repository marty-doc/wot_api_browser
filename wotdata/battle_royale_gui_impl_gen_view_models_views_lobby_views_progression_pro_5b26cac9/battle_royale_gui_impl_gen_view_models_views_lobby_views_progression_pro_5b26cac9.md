# battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model runtime API

- Module: battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:33Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "IntEnum", 
    "MainViews", 
    "ProgressionMainViewModel", 
    "ProgressionViewModel", 
    "ViewModel"
  ]
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.MainViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getProgressionModelType", 
    "getViewType", 
    "progressionModel", 
    "setViewType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_main_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel.getProgressionModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_main_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel.getViewType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_main_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel.progressionModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel"
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel.setViewType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_main_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "battleQuests", 
    "eventInfo", 
    "getBattleQuestsType", 
    "getCalendarTooltipId", 
    "getCurProgressPoints", 
    "getEndTimestamp", 
    "getEventInfoType", 
    "getPointsForLevel", 
    "getPrevProgressPoints", 
    "getProgressLevels", 
    "getProgressLevelsType", 
    "getServerTimestamp", 
    "getStartTimestamp", 
    "getState", 
    "onClose", 
    "pollServerTime", 
    "setCalendarTooltipId", 
    "setCurProgressPoints", 
    "setEndTimestamp", 
    "setPointsForLevel", 
    "setPrevProgressPoints", 
    "setProgressLevels", 
    "setServerTimestamp", 
    "setStartTimestamp", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.battleQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel"
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.eventInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel"
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getBattleQuestsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getCalendarTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getCurProgressPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getEventInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getPrevProgressPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getProgressLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getProgressLevelsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getServerTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getStartTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setCalendarTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setCurProgressPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setEndTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setPointsForLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setPrevProgressPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setProgressLevels

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setServerTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setStartTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/progression/progression_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.MainViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel.getProgressionModelType (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel.getViewType (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel.setViewType (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel — DECLARES_PROPERTY → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel.progressionModel (Runtime property descriptor)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionMainViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getBattleQuestsType (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getCalendarTooltipId (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getCurProgressPoints (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getEndTimestamp (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getEventInfoType (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getPointsForLevel (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getPrevProgressPoints (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getProgressLevels (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getProgressLevelsType (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getServerTimestamp (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getStartTimestamp (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.getState (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setCalendarTooltipId (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setCurProgressPoints (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setEndTimestamp (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setPointsForLevel (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setPrevProgressPoints (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setProgressLevels (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setServerTimestamp (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setStartTimestamp (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.setState (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_PROPERTY → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.battleQuests (Runtime property descriptor)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — DECLARES_PROPERTY → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel.eventInfo (Runtime property descriptor)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ProgressionViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addArrayProperty (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addBoolProperty (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addCommand (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addMapProperty (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addNumberProperty (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addProperty (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addRealProperty (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addResourceProperty (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addStringProperty (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._addViewProperty (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getArray (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getBool (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getMap (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getNumber (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getReal (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getResource (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getString (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getValue (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getView (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._getViewModel (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setArray (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setBool (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setMap (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setNumber (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setReal (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setResource (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setString (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setValue (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setView (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel._setViewModel (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel.commit (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel.hold (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel.rollback (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel.transaction (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.views.progression.progression_main_view_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:33Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 72 relationships.
