# tutorial.data.has_id runtime API

- Module: tutorial.data.has_id
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:45Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### tutorial.data.has_id

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HasID", 
    "HasIDAndTarget", 
    "HasTargetID", 
    "IHasID", 
    "IHasTargetID"
  ]
}

### tutorial.data.has_id.HasID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getID", 
    "getType", 
    "setID"
  ], 
  "bases": [
    "tutorial.data.has_id.IHasID"
  ]
}

### tutorial.data.has_id.HasID.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.has_id.HasID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/has_id.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.has_id.HasID.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.has_id.HasID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/has_id.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.has_id.HasID.setID

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.has_id.HasID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/has_id.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.has_id.HasIDAndTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.has_id.HasID", 
    "tutorial.data.has_id.HasTargetID"
  ]
}

### tutorial.data.has_id.HasTargetID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTargetID", 
    "setTargetID"
  ], 
  "bases": [
    "tutorial.data.has_id.IHasTargetID"
  ]
}

### tutorial.data.has_id.HasTargetID.getTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.has_id.HasTargetID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/has_id.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.has_id.HasTargetID.setTargetID

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.has_id.HasTargetID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/has_id.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.has_id.IHasID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "getID", 
    "setID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.has_id.IHasID.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.has_id.IHasID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/has_id.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.has_id.IHasID.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.has_id.IHasID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/has_id.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.has_id.IHasID.setID

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.has_id.IHasID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/has_id.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.has_id.IHasTargetID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTargetID", 
    "setTargetID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.has_id.IHasTargetID.getTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.has_id.IHasTargetID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/has_id.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.data.has_id.IHasTargetID.setTargetID

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.has_id.IHasTargetID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/has_id.py", 
    "first_line": 16, 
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

- tutorial.data.has_id.HasIDAndTarget — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.has_id.HasIDAndTarget — INHERITS → tutorial.data.has_id.HasTargetID (Runtime class __bases__)
- tutorial.data.has_id.HasID — DECLARES_METHOD → tutorial.data.has_id.HasID.getID (Runtime class dictionary)
- tutorial.data.has_id.HasID — DECLARES_METHOD → tutorial.data.has_id.HasID.getType (Runtime class dictionary)
- tutorial.data.has_id.HasID — DECLARES_METHOD → tutorial.data.has_id.HasID.setID (Runtime class dictionary)
- tutorial.data.has_id.HasID — INHERITS → tutorial.data.has_id.IHasID (Runtime class __bases__)
- tutorial.data.has_id.HasTargetID — DECLARES_METHOD → tutorial.data.has_id.HasTargetID.getTargetID (Runtime class dictionary)
- tutorial.data.has_id.HasTargetID — DECLARES_METHOD → tutorial.data.has_id.HasTargetID.setTargetID (Runtime class dictionary)
- tutorial.data.has_id.HasTargetID — INHERITS → tutorial.data.has_id.IHasTargetID (Runtime class __bases__)
- tutorial.data.has_id.IHasID — DECLARES_METHOD → tutorial.data.has_id.IHasID.clear (Runtime class dictionary)
- tutorial.data.has_id.IHasID — DECLARES_METHOD → tutorial.data.has_id.IHasID.getID (Runtime class dictionary)
- tutorial.data.has_id.IHasID — DECLARES_METHOD → tutorial.data.has_id.IHasID.setID (Runtime class dictionary)
- tutorial.data.has_id.IHasID — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.data.has_id.IHasTargetID — DECLARES_METHOD → tutorial.data.has_id.IHasTargetID.getTargetID (Runtime class dictionary)
- tutorial.data.has_id.IHasTargetID — DECLARES_METHOD → tutorial.data.has_id.IHasTargetID.setTargetID (Runtime class dictionary)
- tutorial.data.has_id.IHasTargetID — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:45Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 16 relationships.
