# bwpydevd runtime API

- Module: bwpydevd
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:08Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### bwpydevd

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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
  "attribute_count": 7, 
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
  "owner_class": "bwpydevd.BWConfig"
}

### bwpydevd.BWConfig.readBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bwpydevd.BWConfig"
}

### bwpydevd.BWConfig.readInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bwpydevd.BWConfig"
}

### bwpydevd.BWConfig.readString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bwpydevd.BWConfig"
}

### bwpydevd.BWConfigWrapper

- Kind: function
- Signature: (fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
}

### bwpydevd.startPyDevD

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bwpydevd.stopPyDevD

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:38:20Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 10 relationships.
