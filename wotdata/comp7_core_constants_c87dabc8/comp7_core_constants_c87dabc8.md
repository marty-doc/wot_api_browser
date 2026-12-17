# comp7_core_constants runtime API

- Module: comp7_core_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:44Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### comp7_core_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ArenaPrebattlePhase", 
    "ConstInjector", 
    "FINISH_REASON", 
    "ROLE_EQUIPMENT_TAG", 
    "SubMode", 
    "absolute_import", 
    "constants", 
    "enum", 
    "injectCommonConstants"
  ]
}

### comp7_core_constants.ArenaPrebattlePhase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "NONE", 
    "PICK", 
    "PREPICK", 
    "VOTING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core_constants.ConstInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "personality"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_constants.FINISH_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DAMAGE_DEALT", 
    "DRAW_RESOLVED_REASONS", 
    "FIRST_KILL", 
    "SURVIVORS_LEFT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.FINISH_REASON", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_core_constants.ROLE_EQUIPMENT_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_core_constants.SubMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "NIGHT_MAPS", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_core_constants.injectCommonConstants

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_constants.py", 
    "first_line": 35, 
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

- comp7_core_constants.ArenaPrebattlePhase — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core_constants.ConstInjector — DECLARES_METHOD → comp7_core_constants.ConstInjector._isEligible (Runtime class dictionary)
- comp7_core_constants.ConstInjector — DECLARES_METHOD → comp7_core_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- comp7_core_constants.ConstInjector — DECLARES_METHOD → comp7_core_constants.ConstInjector.inject (Runtime class dictionary)
- comp7_core_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core_constants.FINISH_REASON — INHERITS → constants.FINISH_REASON (Runtime class __bases__)
- comp7_core_constants.FINISH_REASON — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_core_constants.SubMode — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_core_constants — IMPORTS → constants (Runtime module namespace reference)
- comp7_core_constants — IMPORTS → enum (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:44Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 10 relationships.
