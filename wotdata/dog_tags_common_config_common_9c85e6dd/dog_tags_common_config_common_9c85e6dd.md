# dog_tags_common.config.common runtime API

- Module: dog_tags_common.config.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:07Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### dog_tags_common.config.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BotDogTagStrategy", 
    "ComponentNumberType", 
    "ComponentPurpose", 
    "ComponentViewType", 
    "DEDICATION_GRADES", 
    "DEFAULT_BOT_STRATEGY", 
    "DEFAULT_BOT_STRATEGY_DEVELOP", 
    "DEFAULT_GRADE", 
    "DOG_TAGS_FILE", 
    "DOG_TAGS_SCHEMA_FILE", 
    "DogTagsException", 
    "Enum", 
    "MAX_GRADE", 
    "NO_PROGRESS", 
    "ParameterType", 
    "ParseException", 
    "RANKED_SKILL_GRADES", 
    "SEND_NEW_GRADING_NOTIFICATION", 
    "SKILL_GRADES", 
    "STARTING_COMPONENT_TYPES", 
    "SoftException", 
    "TRIUMPH_GRADES", 
    "ValidateException", 
    "Visibility", 
    "absolute_import"
  ]
}

### dog_tags_common.config.common.BotDogTagStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT", 
    "RANDOM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### dog_tags_common.config.common.ComponentNumberType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "NUMBER", 
    "PERCENTAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### dog_tags_common.config.common.ComponentPurpose

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BASE", 
    "COUPLED", 
    "DEDICATION", 
    "RANKED_SKILL", 
    "SKILL", 
    "TRIUMPH", 
    "TRIUMPH_MEDAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### dog_tags_common.config.common.ComponentViewType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### dog_tags_common.config.common.ComponentViewType.getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.config.common.ComponentViewType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/common.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.common.DEDICATION_GRADES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dog_tags_common.config.common.DEFAULT_BOT_STRATEGY

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "__objclass__", 
      "type": "enum.EnumMeta"
    }, 
    {
      "name": "_value_", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_name_", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "dog_tags_common.config.common.BotDogTagStrategy"
}

### dog_tags_common.config.common.DEFAULT_BOT_STRATEGY_DEVELOP

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "__objclass__", 
      "type": "enum.EnumMeta"
    }, 
    {
      "name": "_value_", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_name_", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "dog_tags_common.config.common.BotDogTagStrategy"
}

### dog_tags_common.config.common.DEFAULT_GRADE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dog_tags_common.config.common.DOG_TAGS_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dog_tags_common.config.common.DOG_TAGS_SCHEMA_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dog_tags_common.config.common.DogTagsException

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

### dog_tags_common.config.common.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dog_tags_common.config.common.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.config.common.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.common.MAX_GRADE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dog_tags_common.config.common.NO_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dog_tags_common.config.common.ParameterType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BOOL", 
    "FLOAT_LIST", 
    "INT", 
    "INT_LIST", 
    "NUMBER_TYPE", 
    "STR", 
    "STR_LIST", 
    "TYPE", 
    "VIEW_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### dog_tags_common.config.common.ParseException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CAN_NOT_OPEN_XML", 
    "ERR_STR", 
    "PARAM_DUPLICITY", 
    "PATH", 
    "PREFIX", 
    "STARTING_COMPONENT_DUPLICITY", 
    "STARTING_COMPONENT_INVALID_ID", 
    "TAG_DUPLICITY", 
    "WRONG_PARAM_VALUE", 
    "XML_VALIDATION_FAILED"
  ], 
  "bases": [
    "dog_tags_common.config.common.DogTagsException"
  ]
}

### dog_tags_common.config.common.RANKED_SKILL_GRADES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dog_tags_common.config.common.SKILL_GRADES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dog_tags_common.config.common.SoftException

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

### dog_tags_common.config.common.TRIUMPH_GRADES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dog_tags_common.config.common.ValidateException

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

### dog_tags_common.config.common.Visibility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "SERVER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- dog_tags_common.config.common.BotDogTagStrategy — INHERITS → enum.Enum (Runtime class __bases__)
- dog_tags_common.config.common.ComponentNumberType — INHERITS → enum.Enum (Runtime class __bases__)
- dog_tags_common.config.common.ComponentPurpose — INHERITS → enum.Enum (Runtime class __bases__)
- dog_tags_common.config.common.ComponentViewType — DECLARES_METHOD → dog_tags_common.config.common.ComponentViewType.getTabIdx (Runtime class dictionary)
- dog_tags_common.config.common.ComponentViewType — INHERITS → enum.Enum (Runtime class __bases__)
- dog_tags_common.config.common.DogTagsException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- dog_tags_common.config.common.Enum — DECLARES_METHOD → dog_tags_common.config.common.Enum._convert (Runtime class dictionary)
- dog_tags_common.config.common.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- dog_tags_common.config.common.ParameterType — INHERITS → enum.Enum (Runtime class __bases__)
- dog_tags_common.config.common.ParseException — INHERITS → dog_tags_common.config.common.DogTagsException (Runtime class __bases__)
- dog_tags_common.config.common.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- dog_tags_common.config.common.ValidateException — INHERITS → dog_tags_common.config.common.DogTagsException (Runtime class __bases__)
- dog_tags_common.config.common.Visibility — INHERITS → enum.Enum (Runtime class __bases__)
- dog_tags_common.config.common — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.config.common.BotDogTagStrategy (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:07Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 15 relationships.
