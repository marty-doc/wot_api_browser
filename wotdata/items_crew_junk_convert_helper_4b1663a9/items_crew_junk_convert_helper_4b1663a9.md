# items.crew_junk_convert_helper runtime API

- Module: items.crew_junk_convert_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:17Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### items.crew_junk_convert_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BROCHURE_XP", 
    "CREW_BOOK_XP", 
    "GUIDE_XP", 
    "NATIONS_CREW_BOOKS", 
    "VALID_GROUP", 
    "XP_TRASH_LIMIT", 
    "_savingTrashTankmanXP", 
    "absolute_import", 
    "calculateXpFromTankmen", 
    "checkFreeSkills", 
    "checkUnique", 
    "checkXPLimit", 
    "defaultdict", 
    "findJunkTankmen", 
    "getNationBooksFromXp", 
    "isTrashTankman", 
    "tankmen", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

### items.crew_junk_convert_helper.BROCHURE_XP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.crew_junk_convert_helper.CREW_BOOK_XP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.crew_junk_convert_helper.GUIDE_XP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.crew_junk_convert_helper.XP_TRASH_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.crew_junk_convert_helper._savingTrashTankmanXP

- Kind: function
- Signature: (tankmanDescr, cashVehicleNativeType, savingXPByNation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tankmanDescr", 
      "cashVehicleNativeType", 
      "savingXPByNation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/crew_junk_convert_helper.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.crew_junk_convert_helper.calculateXpFromTankmen

- Kind: function
- Signature: (tankmenCompDescrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tankmenCompDescrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/crew_junk_convert_helper.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.crew_junk_convert_helper.checkFreeSkills

- Kind: function
- Signature: (tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tankman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/crew_junk_convert_helper.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.crew_junk_convert_helper.checkUnique

- Kind: function
- Signature: (tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tankman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/crew_junk_convert_helper.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.crew_junk_convert_helper.checkXPLimit

- Kind: function
- Signature: (tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tankman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/crew_junk_convert_helper.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.crew_junk_convert_helper.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### items.crew_junk_convert_helper.findJunkTankmen

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tankmenCompDescrs", 
      "tankmenVehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/crew_junk_convert_helper.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.crew_junk_convert_helper.getNationBooksFromXp

- Kind: function
- Signature: (xpByNation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xpByNation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/crew_junk_convert_helper.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.crew_junk_convert_helper.isTrashTankman

- Kind: function
- Signature: (tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tankman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/crew_junk_convert_helper.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.crew_junk_convert_helper.viewitems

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

- items.crew_junk_convert_helper.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.crew_junk_convert_helper — IMPORTS → items.tankmen (Runtime module namespace reference)
- items.crew_junk_convert_helper — IMPORTS → items.vehicles (Runtime module namespace reference)
- items.crew_junk_convert_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:17Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 4 relationships.
