# unit_helpers.ExtrasHandler runtime API

- Module: unit_helpers.ExtrasHandler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:06Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### unit_helpers.ExtrasHandler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ClanBattleExtrasHandler", 
    "EmptyExtrasHandler", 
    "ExternalExtrasHandler", 
    "SimpleExtrasHandler", 
    "SquadExtrasHandler", 
    "absolute_import", 
    "pickle"
  ]
}

### unit_helpers.ExtrasHandler.ClanBattleExtrasHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "new", 
    "updateUnitExtras"
  ], 
  "bases": [
    "unit_helpers.ExtrasHandler.SimpleExtrasHandler"
  ]
}

### unit_helpers.ExtrasHandler.ClanBattleExtrasHandler.new

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_helpers.ExtrasHandler.ClanBattleExtrasHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/unit_helpers/ExtrasHandler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_helpers.ExtrasHandler.ClanBattleExtrasHandler.updateUnitExtras

- Kind: method
- Signature: (self, extras, updateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_helpers.ExtrasHandler.ClanBattleExtrasHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extras", 
      "updateStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/unit_helpers/ExtrasHandler.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_helpers.ExtrasHandler.EmptyExtrasHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "new", 
    "pack", 
    "reset", 
    "unpack", 
    "updateUnitExtras"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### unit_helpers.ExtrasHandler.EmptyExtrasHandler.new

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_helpers.ExtrasHandler.EmptyExtrasHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/unit_helpers/ExtrasHandler.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_helpers.ExtrasHandler.EmptyExtrasHandler.pack

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_helpers.ExtrasHandler.EmptyExtrasHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extras"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/unit_helpers/ExtrasHandler.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_helpers.ExtrasHandler.EmptyExtrasHandler.reset

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_helpers.ExtrasHandler.EmptyExtrasHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extras"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/unit_helpers/ExtrasHandler.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_helpers.ExtrasHandler.EmptyExtrasHandler.unpack

- Kind: method
- Signature: (self, extrasStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_helpers.ExtrasHandler.EmptyExtrasHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extrasStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/unit_helpers/ExtrasHandler.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_helpers.ExtrasHandler.EmptyExtrasHandler.updateUnitExtras

- Kind: method
- Signature: (self, extras, updateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_helpers.ExtrasHandler.EmptyExtrasHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extras", 
      "updateStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/unit_helpers/ExtrasHandler.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_helpers.ExtrasHandler.ExternalExtrasHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "new"
  ], 
  "bases": [
    "unit_helpers.ExtrasHandler.SimpleExtrasHandler"
  ]
}

### unit_helpers.ExtrasHandler.ExternalExtrasHandler.new

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_helpers.ExtrasHandler.ExternalExtrasHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/unit_helpers/ExtrasHandler.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_helpers.ExtrasHandler.SimpleExtrasHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "pack", 
    "reset", 
    "unpack", 
    "updateUnitExtras"
  ], 
  "bases": [
    "unit_helpers.ExtrasHandler.EmptyExtrasHandler"
  ]
}

### unit_helpers.ExtrasHandler.SimpleExtrasHandler.pack

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_helpers.ExtrasHandler.SimpleExtrasHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extras"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/unit_helpers/ExtrasHandler.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_helpers.ExtrasHandler.SimpleExtrasHandler.reset

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_helpers.ExtrasHandler.SimpleExtrasHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extras"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/unit_helpers/ExtrasHandler.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_helpers.ExtrasHandler.SimpleExtrasHandler.unpack

- Kind: method
- Signature: (self, extrasStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_helpers.ExtrasHandler.SimpleExtrasHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extrasStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/unit_helpers/ExtrasHandler.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_helpers.ExtrasHandler.SimpleExtrasHandler.updateUnitExtras

- Kind: method
- Signature: (self, extras, updateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "unit_helpers.ExtrasHandler.SimpleExtrasHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extras", 
      "updateStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/unit_helpers/ExtrasHandler.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### unit_helpers.ExtrasHandler.SquadExtrasHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "unit_helpers.ExtrasHandler.SimpleExtrasHandler"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- unit_helpers.ExtrasHandler.ClanBattleExtrasHandler — DECLARES_METHOD → unit_helpers.ExtrasHandler.ClanBattleExtrasHandler.new (Runtime class dictionary)
- unit_helpers.ExtrasHandler.ClanBattleExtrasHandler — DECLARES_METHOD → unit_helpers.ExtrasHandler.ClanBattleExtrasHandler.updateUnitExtras (Runtime class dictionary)
- unit_helpers.ExtrasHandler.ClanBattleExtrasHandler — INHERITS → unit_helpers.ExtrasHandler.SimpleExtrasHandler (Runtime class __bases__)
- unit_helpers.ExtrasHandler.EmptyExtrasHandler — DECLARES_METHOD → unit_helpers.ExtrasHandler.EmptyExtrasHandler.new (Runtime class dictionary)
- unit_helpers.ExtrasHandler.EmptyExtrasHandler — DECLARES_METHOD → unit_helpers.ExtrasHandler.EmptyExtrasHandler.pack (Runtime class dictionary)
- unit_helpers.ExtrasHandler.EmptyExtrasHandler — DECLARES_METHOD → unit_helpers.ExtrasHandler.EmptyExtrasHandler.reset (Runtime class dictionary)
- unit_helpers.ExtrasHandler.EmptyExtrasHandler — DECLARES_METHOD → unit_helpers.ExtrasHandler.EmptyExtrasHandler.unpack (Runtime class dictionary)
- unit_helpers.ExtrasHandler.EmptyExtrasHandler — DECLARES_METHOD → unit_helpers.ExtrasHandler.EmptyExtrasHandler.updateUnitExtras (Runtime class dictionary)
- unit_helpers.ExtrasHandler.EmptyExtrasHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- unit_helpers.ExtrasHandler.ExternalExtrasHandler — DECLARES_METHOD → unit_helpers.ExtrasHandler.ExternalExtrasHandler.new (Runtime class dictionary)
- unit_helpers.ExtrasHandler.ExternalExtrasHandler — INHERITS → unit_helpers.ExtrasHandler.SimpleExtrasHandler (Runtime class __bases__)
- unit_helpers.ExtrasHandler.SimpleExtrasHandler — DECLARES_METHOD → unit_helpers.ExtrasHandler.SimpleExtrasHandler.pack (Runtime class dictionary)
- unit_helpers.ExtrasHandler.SimpleExtrasHandler — DECLARES_METHOD → unit_helpers.ExtrasHandler.SimpleExtrasHandler.reset (Runtime class dictionary)
- unit_helpers.ExtrasHandler.SimpleExtrasHandler — DECLARES_METHOD → unit_helpers.ExtrasHandler.SimpleExtrasHandler.unpack (Runtime class dictionary)
- unit_helpers.ExtrasHandler.SimpleExtrasHandler — DECLARES_METHOD → unit_helpers.ExtrasHandler.SimpleExtrasHandler.updateUnitExtras (Runtime class dictionary)
- unit_helpers.ExtrasHandler.SimpleExtrasHandler — INHERITS → unit_helpers.ExtrasHandler.EmptyExtrasHandler (Runtime class __bases__)
- unit_helpers.ExtrasHandler.SquadExtrasHandler — INHERITS → unit_helpers.ExtrasHandler.SimpleExtrasHandler (Runtime class __bases__)
- unit_helpers.ExtrasHandler — IMPORTS → future.moves.pickle (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:06Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 18 relationships.
