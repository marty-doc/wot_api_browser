# bwpydevd runtime API

- Module: bwpydevd
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:06Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### bwpydevd

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BWConfig", 
    "BWConfigWrapper", 
    "BigWorld", 
    "HAS_BW_CONFIG", 
    "REPLACE_PATHS", 
    "ResMgr", 
    "absolute_import", 
    "bwActiveIde", 
    "bwPyDevDStarted", 
    "bwdebug", 
    "os", 
    "startDebug", 
    "startPyDevD", 
    "stopPyDevD", 
    "sys", 
    "threading"
  ]
}

### bwpydevd.BWConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "debugConfig", 
    "getSections", 
    "readBool", 
    "readInt", 
    "readString"
  ], 
  "bases": []
}

### bwpydevd.BWConfig.getSections

- Kind: method
- Signature: (key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bwpydevd.BWConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/bwpydevd.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bwpydevd.BWConfig.readBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bwpydevd.BWConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/bwpydevd.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bwpydevd.BWConfig.readInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bwpydevd.BWConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/bwpydevd.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bwpydevd.BWConfig.readString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bwpydevd.BWConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/bwpydevd.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bwpydevd.BWConfigWrapper

- Kind: function
- Signature: (fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fn"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/bwpydevd.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bwpydevd.HAS_BW_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### bwpydevd.bwActiveIde

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### bwpydevd.bwPyDevDStarted

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### bwpydevd.startDebug

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/bwpydevd.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### bwpydevd.startPyDevD

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "ide", 
      "host", 
      "port", 
      "suspend", 
      "traceOnlyCurrentThread", 
      "inspectDoubleUnderscore", 
      "pathMappings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "127.0.0.1", 
      "5678", 
      "False", 
      "False", 
      "False", 
      ""
    ], 
    "filename": "scripts/common/bwpydevd.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bwpydevd.stopPyDevD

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
    "filename": "scripts/common/bwpydevd.py", 
    "first_line": 156, 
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

- bwpydevd.BWConfig — DECLARES_METHOD → bwpydevd.BWConfig.getSections (Runtime class dictionary)
- bwpydevd.BWConfig — DECLARES_METHOD → bwpydevd.BWConfig.readBool (Runtime class dictionary)
- bwpydevd.BWConfig — DECLARES_METHOD → bwpydevd.BWConfig.readInt (Runtime class dictionary)
- bwpydevd.BWConfig — DECLARES_METHOD → bwpydevd.BWConfig.readString (Runtime class dictionary)
- bwpydevd — IMPORTS → BigWorld (Runtime module namespace reference)
- bwpydevd — IMPORTS → ResMgr (Runtime module namespace reference)
- bwpydevd — IMPORTS → bwdebug (Runtime module namespace reference)
- bwpydevd — IMPORTS → os (Runtime module namespace reference)
- bwpydevd — IMPORTS → sys (Runtime module namespace reference)
- bwpydevd — IMPORTS → threading (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:06Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 10 relationships.
