# cgf_client_common.game_object_holder runtime API

- Module: cgf_client_common.game_object_holder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:19Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### cgf_client_common.game_object_holder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CGF", 
    "GameObjectHolder", 
    "absolute_import", 
    "typing"
  ]
}

### cgf_client_common.game_object_holder.GameObjectHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_destroy", 
    "_reset", 
    "gameObject", 
    "spaceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_client_common.game_object_holder.GameObjectHolder._destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_client_common.game_object_holder.GameObjectHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/cgf_client_common/game_object_holder.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_client_common.game_object_holder.GameObjectHolder._reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_client_common.game_object_holder.GameObjectHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/cgf_client_common/game_object_holder.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_client_common.game_object_holder.GameObjectHolder.gameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_client_common.game_object_holder.GameObjectHolder"
}

### cgf_client_common.game_object_holder.GameObjectHolder.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_client_common.game_object_holder.GameObjectHolder"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_client_common.game_object_holder.GameObjectHolder — DECLARES_METHOD → cgf_client_common.game_object_holder.GameObjectHolder._destroy (Runtime class dictionary)
- cgf_client_common.game_object_holder.GameObjectHolder — DECLARES_METHOD → cgf_client_common.game_object_holder.GameObjectHolder._reset (Runtime class dictionary)
- cgf_client_common.game_object_holder.GameObjectHolder — DECLARES_PROPERTY → cgf_client_common.game_object_holder.GameObjectHolder.gameObject (Runtime property descriptor)
- cgf_client_common.game_object_holder.GameObjectHolder — DECLARES_PROPERTY → cgf_client_common.game_object_holder.GameObjectHolder.spaceID (Runtime property descriptor)
- cgf_client_common.game_object_holder.GameObjectHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_client_common.game_object_holder — IMPORTS → CGF (Runtime module namespace reference)
- cgf_client_common.game_object_holder — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:19Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 7 relationships.
