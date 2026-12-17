# dog_tags_common.components_packer runtime API

- Module: dog_tags_common.components_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:07Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### dog_tags_common.components_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_MASK_GRADE", 
    "_MASK_ID", 
    "_MASK_TEAM", 
    "absolute_import", 
    "pack_component", 
    "typing", 
    "unpack_component"
  ]
}

### dog_tags_common.components_packer.pack_component

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "compId", 
      "grade", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/dog_tags_common/components_packer.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_packer.unpack_component

- Kind: function
- Signature: (packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/components_packer.py", 
    "first_line": 21, 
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

- dog_tags_common.components_packer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:07Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
