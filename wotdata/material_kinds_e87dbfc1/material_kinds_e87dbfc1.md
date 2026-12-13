# material_kinds runtime API

- Module: material_kinds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:02Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### material_kinds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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
  "attribute_count": 3, 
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
  "callable": true
}

### material_kinds._raiseWrongXml

- Kind: function
- Signature: (fileName, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### material_kinds.getWaterMatKind

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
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

- 2026-12-13T12:34:02Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 2 relationships.
