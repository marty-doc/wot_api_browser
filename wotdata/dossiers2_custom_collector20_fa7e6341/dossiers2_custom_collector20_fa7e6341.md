# dossiers2.custom.collector20 runtime API

- Module: dossiers2.custom.collector20
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:16Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### dossiers2.custom.collector20

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COLLECTOR20_BADGE_IDS", 
    "COLLECTOR20_CONFIG_PATH", 
    "COLLECTOR20_MEDAL_ID", 
    "CONFIG_SECTION", 
    "ResMgr", 
    "SoftException", 
    "_g_collector20Config", 
    "_readConfig", 
    "absolute_import", 
    "getCollector20Config", 
    "loadCollector20Config", 
    "makeVehicleTypeCompDescrByName", 
    "typing"
  ]
}

### dossiers2.custom.collector20.COLLECTOR20_CONFIG_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.collector20.COLLECTOR20_MEDAL_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.collector20.CONFIG_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.collector20.SoftException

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

### dossiers2.custom.collector20._readConfig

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
    "filename": "scripts/common/dossiers2/custom/collector20.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.collector20.getCollector20Config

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
    "filename": "scripts/common/dossiers2/custom/collector20.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.collector20.loadCollector20Config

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
    "filename": "scripts/common/dossiers2/custom/collector20.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.custom.collector20.makeVehicleTypeCompDescrByName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4994, 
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

- dossiers2.custom.collector20.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- dossiers2.custom.collector20 — IMPORTS → ResMgr (Runtime module namespace reference)
- dossiers2.custom.collector20 — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:16Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 3 relationships.
