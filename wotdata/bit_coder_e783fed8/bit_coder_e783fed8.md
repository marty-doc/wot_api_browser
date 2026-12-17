# bit_coder runtime API

- Module: bit_coder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:51Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### bit_coder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BitCoder", 
    "absolute_import"
  ]
}

### bit_coder.BitCoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "checkFit", 
    "emplace", 
    "extract", 
    "mask"
  ], 
  "bases": []
}

### bit_coder.BitCoder.checkFit

- Kind: method
- Signature: (self, fieldIndex, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bit_coder.BitCoder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fieldIndex", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/bit_coder.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bit_coder.BitCoder.emplace

- Kind: method
- Signature: (self, *fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bit_coder.BitCoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/bit_coder.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### bit_coder.BitCoder.extract

- Kind: method
- Signature: (self, bitField)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bit_coder.BitCoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bitField"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/bit_coder.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bit_coder.BitCoder.mask

- Kind: method
- Signature: (bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bit_coder.BitCoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/bit_coder.py", 
    "first_line": 10, 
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

- bit_coder.BitCoder — DECLARES_METHOD → bit_coder.BitCoder.checkFit (Runtime class dictionary)
- bit_coder.BitCoder — DECLARES_METHOD → bit_coder.BitCoder.emplace (Runtime class dictionary)
- bit_coder.BitCoder — DECLARES_METHOD → bit_coder.BitCoder.extract (Runtime class dictionary)
- bit_coder.BitCoder — DECLARES_METHOD → bit_coder.BitCoder.mask (Runtime class dictionary)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:51Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.
