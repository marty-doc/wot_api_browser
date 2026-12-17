# cgf_components.sequence_components runtime API

- Module: cgf_components.sequence_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:48Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### cgf_components.sequence_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CGF", 
    "SequencePauseComponent", 
    "SequenceSnapshotComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

### cgf_components.sequence_components.SequencePauseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.sequence_components.SequenceSnapshotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.sequence_components.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- cgf_components.sequence_components.SequencePauseComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.sequence_components.SequenceSnapshotComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.sequence_components — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:48Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
