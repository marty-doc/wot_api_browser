# BasicMine runtime API

- Module: BasicMine
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:25Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### BasicMine

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BasicMine", 
    "EntityWorldObject", 
    "absolute_import", 
    "loadMines"
  ]
}

### BasicMine.BasicMine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_loadWorldObject", 
    "_registerWorldObject", 
    "set_isActivated", 
    "set_isDetonated", 
    "set_isMarkerEnabled"
  ], 
  "bases": [
    "entity_world_object.EntityWorldObject"
  ]
}

### BasicMine.BasicMine._loadWorldObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.BasicMine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/BasicMine.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BasicMine.BasicMine._registerWorldObject

- Kind: method
- Signature: (self, worldObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.BasicMine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worldObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/BasicMine.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BasicMine.BasicMine.set_isActivated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.BasicMine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/BasicMine.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BasicMine.BasicMine.set_isDetonated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.BasicMine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/BasicMine.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BasicMine.BasicMine.set_isMarkerEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.BasicMine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/BasicMine.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BasicMine.EntityWorldObject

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

### BasicMine.EntityWorldObject._loadWorldObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.EntityWorldObject", 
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

### BasicMine.EntityWorldObject._registerWorldObject

- Kind: method
- Signature: (self, worldObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.EntityWorldObject", 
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

### BasicMine.EntityWorldObject.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.EntityWorldObject", 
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

### BasicMine.EntityWorldObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.EntityWorldObject", 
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

### BasicMine.loadMines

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- BasicMine.BasicMine — DECLARES_METHOD → BasicMine.BasicMine._loadWorldObject (Runtime class dictionary)
- BasicMine.BasicMine — DECLARES_METHOD → BasicMine.BasicMine._registerWorldObject (Runtime class dictionary)
- BasicMine.BasicMine — DECLARES_METHOD → BasicMine.BasicMine.set_isActivated (Runtime class dictionary)
- BasicMine.BasicMine — DECLARES_METHOD → BasicMine.BasicMine.set_isDetonated (Runtime class dictionary)
- BasicMine.BasicMine — DECLARES_METHOD → BasicMine.BasicMine.set_isMarkerEnabled (Runtime class dictionary)
- BasicMine.BasicMine — INHERITS → entity_world_object.EntityWorldObject (Runtime class __bases__)
- BasicMine.EntityWorldObject — DECLARES_METHOD → BasicMine.EntityWorldObject._loadWorldObject (Runtime class dictionary)
- BasicMine.EntityWorldObject — DECLARES_METHOD → BasicMine.EntityWorldObject._registerWorldObject (Runtime class dictionary)
- BasicMine.EntityWorldObject — DECLARES_METHOD → BasicMine.EntityWorldObject.onEnterWorld (Runtime class dictionary)
- BasicMine.EntityWorldObject — DECLARES_METHOD → BasicMine.EntityWorldObject.onLeaveWorld (Runtime class dictionary)
- BasicMine.EntityWorldObject — INHERITS → BigWorld.Entity (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:25Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 11 relationships.
