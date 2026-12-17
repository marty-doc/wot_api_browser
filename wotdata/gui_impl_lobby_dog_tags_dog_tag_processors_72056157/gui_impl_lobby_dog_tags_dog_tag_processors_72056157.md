# gui.impl.lobby.dog_tags.dog_tag_processors runtime API

- Module: gui.impl.lobby.dog_tags.dog_tag_processors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:39Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dog_tags.dog_tag_processors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT_GRADE", 
    "EMPTY_PROGRESS_RECORD", 
    "ProgressRecord", 
    "getCoupledDogTagProgress", 
    "typing"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_processors.DEFAULT_GRADE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.dog_tags.dog_tag_processors.EMPTY_PROGRESS_RECORD

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "value", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "grade", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "dog_tags_common.dog_tags_storage.ProgressRecord"
}

### gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ProgressRecord(value, grade)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "grade", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ProgressRecord object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ProgressRecord object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord.grade

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord"
}

### gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord"
}

### gui.impl.lobby.dog_tags.dog_tag_processors.getCoupledDogTagProgress

- Kind: function
- Signature: (accDossierDescr, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "accDossierDescr", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_processors.py", 
    "first_line": 11, 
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

- gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord._asdict (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord._make (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord._replace (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord.grade (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord.value (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_processors.ProgressRecord — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_processors — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.dog_tags_storage.ProgressRecord (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.dog_tag_processors — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:39Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 8 relationships.
