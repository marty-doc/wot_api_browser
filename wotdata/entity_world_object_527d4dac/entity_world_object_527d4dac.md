# entity_world_object runtime API

- Module: entity_world_object
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:29Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### entity_world_object

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BigWorld", 
    "EntityWorldObject", 
    "absolute_import"
  ]
}

### entity_world_object.EntityWorldObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_loadWorldObject", 
    "_registerWorldObject", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### entity_world_object.EntityWorldObject._loadWorldObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "entity_world_object.EntityWorldObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/entity_world_object.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### entity_world_object.EntityWorldObject._registerWorldObject

- Kind: method
- Signature: (self, worldObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "entity_world_object.EntityWorldObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worldObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/entity_world_object.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### entity_world_object.EntityWorldObject.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "entity_world_object.EntityWorldObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/entity_world_object.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### entity_world_object.EntityWorldObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "entity_world_object.EntityWorldObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/entity_world_object.py", 
    "first_line": 13, 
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

- entity_world_object.EntityWorldObject — DECLARES_METHOD → entity_world_object.EntityWorldObject._loadWorldObject (Runtime class dictionary)
- entity_world_object.EntityWorldObject — DECLARES_METHOD → entity_world_object.EntityWorldObject._registerWorldObject (Runtime class dictionary)
- entity_world_object.EntityWorldObject — DECLARES_METHOD → entity_world_object.EntityWorldObject.onEnterWorld (Runtime class dictionary)
- entity_world_object.EntityWorldObject — DECLARES_METHOD → entity_world_object.EntityWorldObject.onLeaveWorld (Runtime class dictionary)
- entity_world_object.EntityWorldObject — INHERITS → BigWorld.Entity (Runtime class __bases__)
- entity_world_object — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:29Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
