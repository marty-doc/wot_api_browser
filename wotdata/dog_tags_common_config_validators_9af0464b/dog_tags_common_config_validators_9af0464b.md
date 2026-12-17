# dog_tags_common.config.validators runtime API

- Module: dog_tags_common.config.validators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:08Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### dog_tags_common.config.validators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "DEDICATION_GRADES", 
    "RANKED_SKILL_GRADES", 
    "SKILL_GRADES", 
    "STARTING_COMPONENT_TYPES", 
    "TRIUMPH_GRADES", 
    "ValidateException", 
    "absolute_import", 
    "typing", 
    "validateBase", 
    "validateCommon", 
    "validateCoupled", 
    "validateDedication", 
    "validateDedicationUnlock", 
    "validateRankedSkill", 
    "validateSkill", 
    "validateStartingComponent", 
    "validateTriumph", 
    "validateTriumphMedal", 
    "validateViewType"
  ]
}

### dog_tags_common.config.validators.DEDICATION_GRADES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dog_tags_common.config.validators.RANKED_SKILL_GRADES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dog_tags_common.config.validators.SKILL_GRADES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dog_tags_common.config.validators.TRIUMPH_GRADES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dog_tags_common.config.validators.ValidateException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CANNOT_BE_DEFAULT", 
    "DEFAULT_HIDDEN", 
    "DEFAULT_WRONG_GRADES", 
    "ERR_STR", 
    "HAS_GRADES", 
    "HAS_UNLOCK_KEY", 
    "PREFIX", 
    "SHOULD_BE_DEFAULT_OR_HAS_UNLOCK_KEY", 
    "STARTING_COMPONENT_INVALID_TYPE", 
    "STARTING_COMPONENT_NON_DEFAULT", 
    "STARTING_COMPONENT_WRONG_DATA", 
    "UNLOCK_KEY_AND_EXTERNAL_UNLOCK", 
    "WRONG_COUPLED_COMPONENT_ID", 
    "WRONG_NUMBER_OF_GRADES", 
    "WRONG_TYPE_VIEW_COMBINATION"
  ], 
  "bases": [
    "dog_tags_common.config.common.DogTagsException"
  ]
}

### dog_tags_common.config.validators.validateBase

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/validators.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.validators.validateCommon

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/validators.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.validators.validateCoupled

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/validators.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.validators.validateDedication

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/validators.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.validators.validateDedicationUnlock

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/validators.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.validators.validateRankedSkill

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/validators.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.validators.validateSkill

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/validators.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.validators.validateStartingComponent

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/validators.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.validators.validateTriumph

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/validators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.validators.validateTriumphMedal

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/validators.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.validators.validateViewType

- Kind: function
- Signature: (component, viewType, purpose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "component", 
      "viewType", 
      "purpose"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/validators.py", 
    "first_line": 100, 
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

- dog_tags_common.config.validators.ValidateException — INHERITS → dog_tags_common.config.common.DogTagsException (Runtime class __bases__)
- dog_tags_common.config.validators — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:08Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 2 relationships.
