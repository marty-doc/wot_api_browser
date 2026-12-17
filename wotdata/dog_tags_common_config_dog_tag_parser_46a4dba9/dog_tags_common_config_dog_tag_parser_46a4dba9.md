# dog_tags_common.config.dog_tag_parser runtime API

- Module: dog_tags_common.config.dog_tag_parser
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:08Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### dog_tags_common.config.dog_tag_parser

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ComponentNumberType", 
    "ComponentPurpose", 
    "ComponentViewType", 
    "DOG_TAGS_FILE", 
    "IS_BASEAPP", 
    "IS_CLIENT", 
    "PARAM_PARSERS", 
    "ParameterType", 
    "ParseException", 
    "ResMgr", 
    "SoftException", 
    "Visibility", 
    "_parseBool", 
    "_parseFloatList", 
    "_parseInt", 
    "_parseIntList", 
    "_parseNumberType", 
    "_parseSection", 
    "_parseStr", 
    "_parseStrList", 
    "_parseType", 
    "_parseViewType", 
    "absolute_import", 
    "dtf", 
    "readDogTags", 
    "typing", 
    "viewitems"
  ]
}

### dog_tags_common.config.dog_tag_parser.ComponentNumberType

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

### dog_tags_common.config.dog_tag_parser.ComponentPurpose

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

### dog_tags_common.config.dog_tag_parser.ComponentViewType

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

### dog_tags_common.config.dog_tag_parser.ComponentViewType.getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.config.dog_tag_parser.ComponentViewType", 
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

### dog_tags_common.config.dog_tag_parser.DOG_TAGS_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dog_tags_common.config.dog_tag_parser.IS_BASEAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### dog_tags_common.config.dog_tag_parser.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### dog_tags_common.config.dog_tag_parser.ParameterType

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

### dog_tags_common.config.dog_tag_parser.ParseException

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

### dog_tags_common.config.dog_tag_parser.SoftException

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

### dog_tags_common.config.dog_tag_parser.Visibility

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

### dog_tags_common.config.dog_tag_parser._parseBool

- Kind: function
- Signature: (attrValue, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "attrValue", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/dog_tag_parser.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.dog_tag_parser._parseFloatList

- Kind: function
- Signature: (attrValue, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "attrValue", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/dog_tag_parser.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.dog_tag_parser._parseInt

- Kind: function
- Signature: (attrValue, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "attrValue", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/dog_tag_parser.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.dog_tag_parser._parseIntList

- Kind: function
- Signature: (attrValue, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "attrValue", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/dog_tag_parser.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.dog_tag_parser._parseNumberType

- Kind: function
- Signature: (attrValue, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "attrValue", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/dog_tag_parser.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.dog_tag_parser._parseSection

- Kind: function
- Signature: (sectionName, section, *builderAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sectionName", 
      "section"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/dog_tag_parser.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### dog_tags_common.config.dog_tag_parser._parseStr

- Kind: function
- Signature: (attrValue, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "attrValue", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/dog_tag_parser.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.dog_tag_parser._parseStrList

- Kind: function
- Signature: (attrValue, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "attrValue", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/dog_tag_parser.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.dog_tag_parser._parseType

- Kind: function
- Signature: (attrValue, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "attrValue", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/dog_tag_parser.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.dog_tag_parser._parseViewType

- Kind: function
- Signature: (attrValue, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "attrValue", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/dog_tag_parser.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.dog_tag_parser.readDogTags

- Kind: function
- Signature: (xmlPath=scripts/item_defs/dog_tags/dog_tags.xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "scripts/item_defs/dog_tags/dog_tags.xml"
    ], 
    "filename": "scripts/common/dog_tags_common/config/dog_tag_parser.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.config.dog_tag_parser.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- dog_tags_common.config.dog_tag_parser.ComponentNumberType — INHERITS → enum.Enum (Runtime class __bases__)
- dog_tags_common.config.dog_tag_parser.ComponentPurpose — INHERITS → enum.Enum (Runtime class __bases__)
- dog_tags_common.config.dog_tag_parser.ComponentViewType — DECLARES_METHOD → dog_tags_common.config.dog_tag_parser.ComponentViewType.getTabIdx (Runtime class dictionary)
- dog_tags_common.config.dog_tag_parser.ComponentViewType — INHERITS → enum.Enum (Runtime class __bases__)
- dog_tags_common.config.dog_tag_parser.ParameterType — INHERITS → enum.Enum (Runtime class __bases__)
- dog_tags_common.config.dog_tag_parser.ParseException — INHERITS → dog_tags_common.config.common.DogTagsException (Runtime class __bases__)
- dog_tags_common.config.dog_tag_parser.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- dog_tags_common.config.dog_tag_parser.Visibility — INHERITS → enum.Enum (Runtime class __bases__)
- dog_tags_common.config.dog_tag_parser — IMPORTS → ResMgr (Runtime module namespace reference)
- dog_tags_common.config.dog_tag_parser — IMPORTS → dog_tags_common.config.dog_tag_framework (Runtime module namespace reference)
- dog_tags_common.config.dog_tag_parser — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:08Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 11 relationships.
