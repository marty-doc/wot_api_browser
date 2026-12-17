# comp7_light.gui.battle_results.components.comp7_light_components runtime API

- Module: comp7_light.gui.battle_results.components.comp7_light_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:47Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### comp7_light.gui.battle_results.components.comp7_light_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Comp7LightSortingBlock", 
    "FairplayViolations", 
    "IsDeserterFlag", 
    "R", 
    "STATS_COMP7_LIGHT_SORTING", 
    "SortingBlock", 
    "absolute_import", 
    "backport", 
    "base", 
    "checkIfDeserter", 
    "typing"
  ]
}

### comp7_light.gui.battle_results.components.comp7_light_components.Comp7LightSortingBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.shared.SortingBlock"
  ]
}

### comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AFK", 
    "AFK_NO_WARNING_MSG", 
    "BR_DESERTER", 
    "COMP7_DESERTER", 
    "COMP7_DESERTER_NO_WARNING_MSG", 
    "COMP7_LIGHT_DESERTER", 
    "DESERTER", 
    "EPIC_DESERTER", 
    "EVENT_AFK", 
    "EVENT_DESERTER", 
    "FUN_RANDOM_AFK", 
    "FUN_RANDOM_AFK_NO_WARNING_MSG", 
    "FUN_RANDOM_DESERTER", 
    "GRINCH_AFK", 
    "GRINCH_DESERTER", 
    "LS_AFK", 
    "LS_AFK_WARNING_MSG", 
    "LS_DESERTER", 
    "SUICIDE", 
    "_FairplayViolations__type2violations", 
    "_FairplayViolations__violation2type", 
    "getViolationType", 
    "getViolationsByType", 
    "setViolationType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations.getViolationType

- Kind: method
- Signature: (cls, violationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "violationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations.getViolationsByType

- Kind: method
- Signature: (cls, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "violationType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations.setViolationType

- Kind: method
- Signature: (cls, violationName, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "violationName", 
      "violationType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.components.comp7_light_components.IsDeserterFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### comp7_light.gui.battle_results.components.comp7_light_components.IsDeserterFlag._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.IsDeserterFlag", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/battle_results/components/comp7_light_components.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.components.comp7_light_components.STATS_COMP7_LIGHT_SORTING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SortingBlock__setting", 
    "criteria", 
    "direction", 
    "getVO", 
    "setRecord", 
    "settingKey"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock"
}

### comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock"
}

### comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/shared.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.settingKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock"
}

### comp7_light.gui.battle_results.components.comp7_light_components.checkIfDeserter

- Kind: function
- Signature: (reusable, fairplayViolation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "reusable", 
      "fairplayViolation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_results/components/comp7_core_components.py", 
    "first_line": 15, 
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

- comp7_light.gui.battle_results.components.comp7_light_components.Comp7LightSortingBlock — INHERITS → gui.battle_results.components.shared.SortingBlock (Runtime class __bases__)
- comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations — DECLARES_METHOD → comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations.getViolationType (Runtime class dictionary)
- comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations — DECLARES_METHOD → comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations.getViolationsByType (Runtime class dictionary)
- comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations — DECLARES_METHOD → comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations.setViolationType (Runtime class dictionary)
- comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.battle_results.components.comp7_light_components.IsDeserterFlag — DECLARES_METHOD → comp7_light.gui.battle_results.components.comp7_light_components.IsDeserterFlag._convert (Runtime class dictionary)
- comp7_light.gui.battle_results.components.comp7_light_components.IsDeserterFlag — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock — DECLARES_METHOD → comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.getVO (Runtime class dictionary)
- comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock — DECLARES_METHOD → comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.setRecord (Runtime class dictionary)
- comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock — DECLARES_PROPERTY → comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.criteria (Runtime property descriptor)
- comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock — DECLARES_PROPERTY → comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.direction (Runtime property descriptor)
- comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock — DECLARES_PROPERTY → comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.settingKey (Runtime property descriptor)
- comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7_light.gui.battle_results.components.comp7_light_components — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- comp7_light.gui.battle_results.components.comp7_light_components — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.battle_results.components.comp7_light_components — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:47Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 16 relationships.
