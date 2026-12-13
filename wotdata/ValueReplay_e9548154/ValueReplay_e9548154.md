# ValueReplay runtime API

- Module: ValueReplay
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:20Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### ValueReplay

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BattleResults", 
    "BitCoder", 
    "SoftException", 
    "ValueReplay", 
    "ValueReplayConnector", 
    "absolute_import", 
    "battleResultsConfig", 
    "makeFactor10", 
    "makeFactor100", 
    "old_div", 
    "round_py2_style_int", 
    "struct", 
    "viewvalues"
  ]
}

### ValueReplay.BattleResults

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### ValueReplay.BitCoder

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

### ValueReplay.BitCoder.checkFit

- Kind: method
- Signature: (self, fieldIndex, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.BitCoder"
}

### ValueReplay.BitCoder.emplace

- Kind: method
- Signature: (self, *fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.BitCoder"
}

### ValueReplay.BitCoder.extract

- Kind: method
- Signature: (self, bitField)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.BitCoder"
}

### ValueReplay.BitCoder.mask

- Kind: method
- Signature: (bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.BitCoder"
}

### ValueReplay.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### ValueReplay.ValueReplay

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "ADD", 
    "ADDCOEFF", 
    "DIV", 
    "FACTOR", 
    "LAST", 
    "MUL", 
    "SET", 
    "SUB", 
    "SUBCOEFF", 
    "TAG", 
    "_ValueReplay__OPERATORS", 
    "_ValueReplay__addCoeffImpl", 
    "_ValueReplay__checkParam", 
    "_ValueReplay__getFactorValue", 
    "_ValueReplay__opAdd", 
    "_ValueReplay__opAddCoeff", 
    "_ValueReplay__opFactor", 
    "_ValueReplay__opMul", 
    "_ValueReplay__opSet", 
    "_ValueReplay__opSub", 
    "_ValueReplay__opSubCoeff", 
    "_ValueReplay__opTag", 
    "_ValueReplay__setInitial", 
    "_ValueReplay__validate", 
    "addMultipliedValue", 
    "applyFactorToTag", 
    "getDiffForTag", 
    "makeStepCompDescr", 
    "pack", 
    "parseStepCompDescr", 
    "recordName", 
    "subMultipliedValue", 
    "tag", 
    "unpack"
  ], 
  "bases": []
}

### ValueReplay.ValueReplay._ValueReplay__addCoeffImpl

- Kind: method
- Signature: (self, initial, value, coeff, op)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay._ValueReplay__checkParam

- Kind: method
- Signature: (self, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay._ValueReplay__getFactorValue

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay._ValueReplay__opAdd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay._ValueReplay__opAddCoeff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay._ValueReplay__opFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay._ValueReplay__opMul

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay._ValueReplay__opSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay._ValueReplay__opSub

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay._ValueReplay__opSubCoeff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay._ValueReplay__opTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay._ValueReplay__setInitial

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay._ValueReplay__validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay.addMultipliedValue

- Kind: method
- Signature: (self, other, coeff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay.applyFactorToTag

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay.getDiffForTag

- Kind: method
- Signature: (self, seekForTagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay.makeStepCompDescr

- Kind: method
- Signature: (op, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay.parseStepCompDescr

- Kind: method
- Signature: (packedStep)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay.recordName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay.subMultipliedValue

- Kind: method
- Signature: (self, other, coeff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay.tag

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplay.unpack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay"
}

### ValueReplay.ValueReplayConnector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ValueReplayConnector__getSecondValueByIndex", 
    "_ValueReplayConnector__getSecondValueByName", 
    "_ValueReplayConnector__splitName", 
    "_battleResults", 
    "_battleResultsStruct", 
    "_bitCoder", 
    "index", 
    "indexToNames", 
    "makeIndex", 
    "parseIndex"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ValueReplay.ValueReplayConnector._ValueReplayConnector__getSecondValueByIndex

- Kind: method
- Signature: (self, cont, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplayConnector"
}

### ValueReplay.ValueReplayConnector._ValueReplayConnector__getSecondValueByName

- Kind: method
- Signature: (self, cont, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplayConnector"
}

### ValueReplay.ValueReplayConnector._ValueReplayConnector__splitName

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplayConnector"
}

### ValueReplay.ValueReplayConnector.index

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplayConnector"
}

### ValueReplay.ValueReplayConnector.indexToNames

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplayConnector"
}

### ValueReplay.ValueReplayConnector.makeIndex

- Kind: method
- Signature: (paramIndex, paramSubIndex, secondParamIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplayConnector"
}

### ValueReplay.ValueReplayConnector.parseIndex

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplayConnector"
}

### ValueReplay.makeFactor10

- Kind: function
- Signature: (factor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ValueReplay.makeFactor100

- Kind: function
- Signature: (factor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ValueReplay.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ValueReplay.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ValueReplay.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- ValueReplay.BattleResults — INHERITS → __builtin__.dict (Runtime class __bases__)
- ValueReplay.BitCoder — DECLARES_METHOD → ValueReplay.BitCoder.checkFit (Runtime class dictionary)
- ValueReplay.BitCoder — DECLARES_METHOD → ValueReplay.BitCoder.emplace (Runtime class dictionary)
- ValueReplay.BitCoder — DECLARES_METHOD → ValueReplay.BitCoder.extract (Runtime class dictionary)
- ValueReplay.BitCoder — DECLARES_METHOD → ValueReplay.BitCoder.mask (Runtime class dictionary)
- ValueReplay.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- ValueReplay.ValueReplayConnector — DECLARES_METHOD → ValueReplay.ValueReplayConnector._ValueReplayConnector__getSecondValueByIndex (Runtime class dictionary)
- ValueReplay.ValueReplayConnector — DECLARES_METHOD → ValueReplay.ValueReplayConnector._ValueReplayConnector__getSecondValueByName (Runtime class dictionary)
- ValueReplay.ValueReplayConnector — DECLARES_METHOD → ValueReplay.ValueReplayConnector._ValueReplayConnector__splitName (Runtime class dictionary)
- ValueReplay.ValueReplayConnector — DECLARES_METHOD → ValueReplay.ValueReplayConnector.index (Runtime class dictionary)
- ValueReplay.ValueReplayConnector — DECLARES_METHOD → ValueReplay.ValueReplayConnector.indexToNames (Runtime class dictionary)
- ValueReplay.ValueReplayConnector — DECLARES_METHOD → ValueReplay.ValueReplayConnector.makeIndex (Runtime class dictionary)
- ValueReplay.ValueReplayConnector — DECLARES_METHOD → ValueReplay.ValueReplayConnector.parseIndex (Runtime class dictionary)
- ValueReplay.ValueReplayConnector — INHERITS → __builtin__.object (Runtime class __bases__)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay._ValueReplay__addCoeffImpl (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay._ValueReplay__checkParam (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay._ValueReplay__getFactorValue (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay._ValueReplay__opAdd (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay._ValueReplay__opAddCoeff (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay._ValueReplay__opFactor (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay._ValueReplay__opMul (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay._ValueReplay__opSet (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay._ValueReplay__opSub (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay._ValueReplay__opSubCoeff (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay._ValueReplay__opTag (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay._ValueReplay__setInitial (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay._ValueReplay__validate (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay.addMultipliedValue (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay.applyFactorToTag (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay.getDiffForTag (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay.makeStepCompDescr (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay.pack (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay.parseStepCompDescr (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay.subMultipliedValue (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay.tag (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_METHOD → ValueReplay.ValueReplay.unpack (Runtime class dictionary)
- ValueReplay.ValueReplay — DECLARES_PROPERTY → ValueReplay.ValueReplay.recordName (Runtime property descriptor)
- ValueReplay — IMPORTS → struct (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:20Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 38 relationships.
