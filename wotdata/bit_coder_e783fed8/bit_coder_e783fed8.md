# bit_coder runtime API

- Module: bit_coder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:05Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### bit_coder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 7, 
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
  "owner_class": "bit_coder.BitCoder"
}

### bit_coder.BitCoder.emplace

- Kind: method
- Signature: (self, *fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bit_coder.BitCoder"
}

### bit_coder.BitCoder.extract

- Kind: method
- Signature: (self, bitField)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bit_coder.BitCoder"
}

### bit_coder.BitCoder.mask

- Kind: method
- Signature: (bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bit_coder.BitCoder"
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

- 2026-12-12T22:38:18Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.
