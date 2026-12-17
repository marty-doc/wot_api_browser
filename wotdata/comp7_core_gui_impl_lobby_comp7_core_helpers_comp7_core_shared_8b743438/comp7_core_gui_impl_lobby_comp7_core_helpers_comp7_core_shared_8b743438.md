# comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared runtime API

- Module: comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:34Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "EventBannerState", 
    "INACTIVE_PRIME_TIMES", 
    "PeriodType", 
    "PrimeTimeStatus", 
    "_SEASON_END_DURATION_DAYS", 
    "_SEASON_START_DURATION_DAYS", 
    "absolute_import", 
    "getCurrentSeasonState", 
    "getEventBannerState", 
    "getModeSeasonState", 
    "getProgressionYearState", 
    "isKnownBattleType", 
    "time_utils"
  ]
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared.EventBannerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared.EventBannerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/constants/event_banner_state.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared.PeriodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared._SEASON_END_DURATION_DAYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared._SEASON_START_DURATION_DAYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared.getCurrentSeasonState

- Kind: function
- Signature: (modeController, seasonStateClazz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "modeController", 
      "seasonStateClazz"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/comp7_core_helpers/comp7_core_shared.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared.getEventBannerState

- Kind: function
- Signature: (modeController, seasonStateClazz, selectorBattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "modeController", 
      "seasonStateClazz", 
      "selectorBattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/comp7_core_helpers/comp7_core_shared.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared.getModeSeasonState

- Kind: function
- Signature: (modeController, seasonStateClazz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "modeController", 
      "seasonStateClazz"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/comp7_core_helpers/comp7_core_shared.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared.getProgressionYearState

- Kind: function
- Signature: (modeController, yearStateClazz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "modeController", 
      "yearStateClazz"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/comp7_core_helpers/comp7_core_shared.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared.isKnownBattleType

- Kind: function
- Signature: (bType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/SelectorBattleTypesUtils.py", 
    "first_line": 19, 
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

- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared.EventBannerState — DECLARES_METHOD → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared.EventBannerState._initialize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared.PeriodType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:34Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 5 relationships.
