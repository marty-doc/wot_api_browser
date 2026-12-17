# material_kinds runtime API

- Module: material_kinds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:45Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### material_kinds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "EFFECT_MATERIALS", 
    "EFFECT_MATERIAL_IDS_BY_NAMES", 
    "EFFECT_MATERIAL_INDEXES_BY_IDS", 
    "EFFECT_MATERIAL_INDEXES_BY_NAMES", 
    "EFFECT_MATERIAL_NAMES_BY_INDEXES", 
    "EFFECT_MATERIAL_PROPERTIES", 
    "IDS_BY_NAMES", 
    "NAMES_BY_IDS", 
    "NOT_GROUND_MATERIALS", 
    "ResMgr", 
    "SoftException", 
    "_EFFECT_MATERIALS_FILE", 
    "_MATERIAL_KINDS_FILE", 
    "_init", 
    "_raiseWrongXml", 
    "absolute_import", 
    "getWaterMatKind", 
    "intern"
  ]
}

### material_kinds.SoftException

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

### material_kinds._EFFECT_MATERIALS_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### material_kinds._MATERIAL_KINDS_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### material_kinds._init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/material_kinds.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### material_kinds._raiseWrongXml

- Kind: function
- Signature: (fileName, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fileName", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/material_kinds.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### material_kinds.getWaterMatKind

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/material_kinds.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### material_kinds.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "intern(string) -> string\n\n``Intern'' the given string.  This enters the string in the (global)\ntable of interned strings whose purpose is to speed up dictionary lookups.\nReturn the string itself or the previously interned string object with the\nsame value.", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- material_kinds.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- material_kinds — IMPORTS → ResMgr (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:45Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 2 relationships.
