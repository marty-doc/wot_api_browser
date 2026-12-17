# cgf_components.client_worlds_helpers runtime API

- Module: cgf_components.client_worlds_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:29Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### cgf_components.client_worlds_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BattleReplay", 
    "ClientWorld", 
    "IS_UE_EDITOR", 
    "absolute_import", 
    "clientWorldsPredicate", 
    "enum", 
    "getClientWorld", 
    "isPlayerAccount", 
    "isPlayerAvatar"
  ]
}

### cgf_components.client_worlds_helpers.ClientWorld

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AllWorlds", 
    "BATTLE", 
    "EDITOR", 
    "HANGAR", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### cgf_components.client_worlds_helpers.IS_UE_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.client_worlds_helpers.clientWorldsPredicate

- Kind: function
- Signature: (clientWorlds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "clientWorlds"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/client_worlds_helpers.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.client_worlds_helpers.getClientWorld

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
    "filename": "scripts/client/cgf_components/client_worlds_helpers.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.client_worlds_helpers.isPlayerAccount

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.client_worlds_helpers.isPlayerAvatar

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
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

- cgf_components.client_worlds_helpers.ClientWorld — INHERITS → enum.IntEnum (Runtime class __bases__)
- cgf_components.client_worlds_helpers — IMPORTS → BattleReplay (Runtime module namespace reference)
- cgf_components.client_worlds_helpers — IMPORTS → enum (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:29Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 3 relationships.
