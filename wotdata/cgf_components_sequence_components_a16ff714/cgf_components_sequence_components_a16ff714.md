# cgf_components.sequence_components runtime API

- Module: cgf_components.sequence_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:27Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### cgf_components.sequence_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "attribute_count": 8, 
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
  "attribute_count": 8, 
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
  "callable": true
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

- 2026-12-12T22:38:27Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
