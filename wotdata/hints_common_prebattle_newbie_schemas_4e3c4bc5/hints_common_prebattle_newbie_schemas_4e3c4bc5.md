# hints_common.prebattle.newbie.schemas runtime API

- Module: hints_common.prebattle.newbie.schemas
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:28Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### hints_common.prebattle.newbie.schemas

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLES_TYPES", 
    "BaseHintModel", 
    "BaseHintSchema", 
    "GameParamsSchema", 
    "HINT_TYPE_PREFIX", 
    "NewbieHintModel", 
    "NewbieHintSchema", 
    "NewbiePrebattleHintsConfigModel", 
    "ValidationError", 
    "ValidationErrorMessage", 
    "absolute_import", 
    "attrgetter", 
    "configSchema", 
    "fields", 
    "hintSchema", 
    "models", 
    "typing", 
    "validate"
  ]
}

### hints_common.prebattle.newbie.schemas.BaseHintModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_VIEW_CLASS_DELIMITER", 
    "_reprArgs", 
    "hintType", 
    "isEnabledFor", 
    "splitViewClass", 
    "viewClass"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### hints_common.prebattle.newbie.schemas.BaseHintModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.newbie.schemas.BaseHintModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/schemas.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.newbie.schemas.BaseHintModel.isEnabledFor

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.newbie.schemas.BaseHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/schemas.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.newbie.schemas.BaseHintModel.splitViewClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.newbie.schemas.BaseHintModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/schemas.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.newbie.schemas.BaseHintSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "validateRegistered"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### hints_common.prebattle.newbie.schemas.BaseHintSchema.validateRegistered

- Kind: method
- Signature: (self, hints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.newbie.schemas.BaseHintSchema", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/schemas.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.newbie.schemas.GameParamsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_gameParamsKey", 
    "getModel", 
    "gpKey", 
    "readers", 
    "usedInReplay"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### hints_common.prebattle.newbie.schemas.GameParamsSchema.getModel

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.newbie.schemas.GameParamsSchema", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/schema.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### hints_common.prebattle.newbie.schemas.GameParamsSchema.gpKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints_common.prebattle.newbie.schemas.GameParamsSchema"
}

### hints_common.prebattle.newbie.schemas.HINT_TYPE_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### hints_common.prebattle.newbie.schemas.NewbieHintModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_reprArgs", 
    "displayOrder", 
    "isEnabledFor"
  ], 
  "bases": [
    "hints_common.prebattle.schemas.BaseHintModel"
  ]
}

### hints_common.prebattle.newbie.schemas.NewbieHintModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.newbie.schemas.NewbieHintModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/newbie/schemas.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.newbie.schemas.NewbieHintModel.isEnabledFor

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.newbie.schemas.NewbieHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/newbie/schemas.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.newbie.schemas.NewbieHintSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "hints", 
    "validateRegistered"
  ], 
  "bases": [
    "hints_common.prebattle.schemas.BaseHintSchema"
  ]
}

### hints_common.prebattle.newbie.schemas.NewbieHintSchema.validateRegistered

- Kind: method
- Signature: (self, hints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.newbie.schemas.NewbieHintSchema", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/newbie/schemas.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.newbie.schemas.NewbiePrebattleHintsConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_reprArgs", 
    "enabled", 
    "hintDisplayCount"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### hints_common.prebattle.newbie.schemas.NewbiePrebattleHintsConfigModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.newbie.schemas.NewbiePrebattleHintsConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/newbie/schemas.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.newbie.schemas.ValidationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### hints_common.prebattle.newbie.schemas.ValidationErrorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_data", 
    "_indicator", 
    "_str", 
    "data"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### hints_common.prebattle.newbie.schemas.ValidationErrorMessage.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints_common.prebattle.newbie.schemas.ValidationErrorMessage"
}

### hints_common.prebattle.newbie.schemas.attrgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

attrgetter(attr, ...) --> attrgetter object

Return a callable object that fetches the given attribute(s) from its operand.
After f = attrgetter('name'), the call f(r) returns r.name.
After g = attrgetter('name', 'date'), the call g(r) returns (r.name, r.date).
After h = attrgetter('name.first', 'name.last'), the call h(r) returns
(r.name.first, r.name.last).

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### hints_common.prebattle.newbie.schemas.hintSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "hints_common.prebattle.newbie.schemas.NewbieHintSchema"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- hints_common.prebattle.newbie.schemas.BaseHintModel — DECLARES_METHOD → hints_common.prebattle.newbie.schemas.BaseHintModel._reprArgs (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.BaseHintModel — DECLARES_METHOD → hints_common.prebattle.newbie.schemas.BaseHintModel.isEnabledFor (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.BaseHintModel — DECLARES_METHOD → hints_common.prebattle.newbie.schemas.BaseHintModel.splitViewClass (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.BaseHintModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.BaseHintSchema — DECLARES_METHOD → hints_common.prebattle.newbie.schemas.BaseHintSchema.validateRegistered (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.BaseHintSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.GameParamsSchema — DECLARES_METHOD → hints_common.prebattle.newbie.schemas.GameParamsSchema.getModel (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.GameParamsSchema — DECLARES_PROPERTY → hints_common.prebattle.newbie.schemas.GameParamsSchema.gpKey (Runtime property descriptor)
- hints_common.prebattle.newbie.schemas.GameParamsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.NewbieHintModel — DECLARES_METHOD → hints_common.prebattle.newbie.schemas.NewbieHintModel._reprArgs (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.NewbieHintModel — DECLARES_METHOD → hints_common.prebattle.newbie.schemas.NewbieHintModel.isEnabledFor (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.NewbieHintModel — INHERITS → hints_common.prebattle.schemas.BaseHintModel (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.NewbieHintSchema — DECLARES_METHOD → hints_common.prebattle.newbie.schemas.NewbieHintSchema.validateRegistered (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.NewbieHintSchema — INHERITS → hints_common.prebattle.schemas.BaseHintSchema (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.NewbiePrebattleHintsConfigModel — DECLARES_METHOD → hints_common.prebattle.newbie.schemas.NewbiePrebattleHintsConfigModel._reprArgs (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.NewbiePrebattleHintsConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.ValidationErrorMessage — DECLARES_PROPERTY → hints_common.prebattle.newbie.schemas.ValidationErrorMessage.data (Runtime property descriptor)
- hints_common.prebattle.newbie.schemas.ValidationErrorMessage — INHERITS → __builtin__.object (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.ValidationError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.attrgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas — EXPOSES_RUNTIME_INSTANCE → hints_common.prebattle.newbie.schemas.NewbieHintSchema (Instance found in module global namespace)
- hints_common.prebattle.newbie.schemas — IMPORTS → dict2model.fields (Runtime module namespace reference)
- hints_common.prebattle.newbie.schemas — IMPORTS → dict2model.models (Runtime module namespace reference)
- hints_common.prebattle.newbie.schemas — IMPORTS → dict2model.validate (Runtime module namespace reference)
- hints_common.prebattle.newbie.schemas — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:28Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 25 relationships.
