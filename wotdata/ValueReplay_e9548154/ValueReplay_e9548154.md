# ValueReplay runtime API

- Module: ValueReplay
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:10Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### ValueReplay

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "attribute_count": 0, 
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
  "attribute_count": 4, 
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
  "owner_class": "ValueReplay.BitCoder", 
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

### ValueReplay.BitCoder.emplace

- Kind: method
- Signature: (self, *fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.BitCoder", 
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

### ValueReplay.BitCoder.extract

- Kind: method
- Signature: (self, bitField)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.BitCoder", 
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

### ValueReplay.BitCoder.mask

- Kind: method
- Signature: (bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.BitCoder", 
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

### ValueReplay.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "attribute_count": 34, 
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
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initial", 
      "value", 
      "coeff", 
      "op"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay._ValueReplay__checkParam

- Kind: method
- Signature: (self, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "param"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay._ValueReplay__getFactorValue

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay._ValueReplay__opAdd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "_", 
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay._ValueReplay__opAddCoeff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "coeff", 
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay._ValueReplay__opFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "_", 
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay._ValueReplay__opMul

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "_", 
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay._ValueReplay__opSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "_", 
      "_1"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay._ValueReplay__opSub

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "_", 
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay._ValueReplay__opSubCoeff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "coeff", 
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay._ValueReplay__opTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_1", 
      "_2", 
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay._ValueReplay__setInitial

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay._ValueReplay__validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "param1", 
      "param2", 
      "initial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay.addMultipliedValue

- Kind: method
- Signature: (self, other, coeff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "coeff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay.applyFactorToTag

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay.getDiffForTag

- Kind: method
- Signature: (self, seekForTagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seekForTagName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay.makeStepCompDescr

- Kind: method
- Signature: (op, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "op", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay.parseStepCompDescr

- Kind: method
- Signature: (packedStep)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedStep"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "coeff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay.tag

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplay.unpack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplayConnector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "ValueReplay.ValueReplayConnector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cont", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplayConnector._ValueReplayConnector__getSecondValueByName

- Kind: method
- Signature: (self, cont, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplayConnector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cont", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplayConnector._ValueReplayConnector__splitName

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplayConnector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplayConnector.index

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplayConnector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "item2"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplayConnector.indexToNames

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplayConnector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplayConnector.makeIndex

- Kind: method
- Signature: (paramIndex, paramSubIndex, secondParamIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplayConnector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "paramIndex", 
      "paramSubIndex", 
      "secondParamIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.ValueReplayConnector.parseIndex

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ValueReplay.ValueReplayConnector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.makeFactor10

- Kind: function
- Signature: (factor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "factor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.makeFactor100

- Kind: function
- Signature: (factor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "factor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/past/utils/__init__.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ValueReplay.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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

- 2026-12-17T13:14:10Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 38 relationships.
