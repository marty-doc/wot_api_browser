# extension_rules runtime API

- Module: extension_rules
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:40Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### extension_rules

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EXTENSION_RULES_FILE", 
    "READ_METHOD", 
    "ResMgr", 
    "SoftException", 
    "absolute_import", 
    "g_cache", 
    "init", 
    "isExtXML", 
    "prepareRuleParams", 
    "re"
  ]
}

### extension_rules.EXTENSION_RULES_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### extension_rules.READ_METHOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "INCLUDE", 
    "INCLUDE_BY_PATH", 
    "MERGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### extension_rules.SoftException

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

### extension_rules.init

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
    "filename": "scripts/common/extension_rules.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_rules.isExtXML

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_rules.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_rules.prepareRuleParams

- Kind: function
- Signature: (params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_rules.py", 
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

- extension_rules.READ_METHOD — INHERITS → __builtin__.object (Runtime class __bases__)
- extension_rules.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- extension_rules — IMPORTS → ResMgr (Runtime module namespace reference)
- extension_rules — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:40Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 4 relationships.
