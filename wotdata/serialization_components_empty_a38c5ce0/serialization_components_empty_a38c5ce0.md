# serialization.components.empty runtime API

- Module: serialization.components.empty
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:12Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### serialization.components.empty

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EmptyComponent", 
    "SerializableComponent", 
    "absolute_import"
  ]
}

### serialization.components.empty.EmptyComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### serialization.components.empty.SerializableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SerializableComponent__eq", 
    "_SerializableComponent__writeStr", 
    "copy", 
    "customType", 
    "fields", 
    "isFilled", 
    "preview", 
    "to_dict", 
    "weak_eq"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serialization.components.empty.SerializableComponent._SerializableComponent__eq

- Kind: method
- Signature: (self, other, ignoreFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.components.empty.SerializableComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "ignoreFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.components.empty.SerializableComponent._SerializableComponent__writeStr

- Kind: method
- Signature: (self, stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.components.empty.SerializableComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stream"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.components.empty.SerializableComponent.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.components.empty.SerializableComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.components.empty.SerializableComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.components.empty.SerializableComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.components.empty.SerializableComponent.to_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.components.empty.SerializableComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### serialization.components.empty.SerializableComponent.weak_eq

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "serialization.components.empty.SerializableComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serialization/serializable_component.py", 
    "first_line": 85, 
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

- serialization.components.empty.EmptyComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serialization.components.empty.SerializableComponent — DECLARES_METHOD → serialization.components.empty.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serialization.components.empty.SerializableComponent — DECLARES_METHOD → serialization.components.empty.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serialization.components.empty.SerializableComponent — DECLARES_METHOD → serialization.components.empty.SerializableComponent.copy (Runtime class dictionary)
- serialization.components.empty.SerializableComponent — DECLARES_METHOD → serialization.components.empty.SerializableComponent.isFilled (Runtime class dictionary)
- serialization.components.empty.SerializableComponent — DECLARES_METHOD → serialization.components.empty.SerializableComponent.to_dict (Runtime class dictionary)
- serialization.components.empty.SerializableComponent — DECLARES_METHOD → serialization.components.empty.SerializableComponent.weak_eq (Runtime class dictionary)
- serialization.components.empty.SerializableComponent — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:12Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
