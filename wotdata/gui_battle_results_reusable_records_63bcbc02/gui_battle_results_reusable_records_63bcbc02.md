# gui.battle_results.reusable.records runtime API

- Module: gui.battle_results.reusable.records
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:28Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### gui.battle_results.reusable.records

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CoefficientReplayRecord", 
    "FactorReplayRecord", 
    "LOG_ERROR", 
    "RawRecords", 
    "RecordsIterator", 
    "ReplayRecord", 
    "ReplayRecords", 
    "ResultRecord", 
    "SubReplayRecord", 
    "ValueReplay", 
    "_SUPPORTED_OPS", 
    "collectReplayRecordMap", 
    "convertFactorToPercent", 
    "makeReplayValueRound", 
    "operator"
  ]
}

### gui.battle_results.reusable.records.CoefficientReplayRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecord"
  ]
}

### gui.battle_results.reusable.records.CoefficientReplayRecord.getRecord

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.CoefficientReplayRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.FactorReplayRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFactor", 
    "getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecord"
  ]
}

### gui.battle_results.reusable.records.FactorReplayRecord.getFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.FactorReplayRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.FactorReplayRecord.getRecord

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.FactorReplayRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.reusable.records.RawRecords

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_records", 
    "getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ResultRecord"
  ]
}

### gui.battle_results.reusable.records.RawRecords.getRecord

- Kind: method
- Signature: (self, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.RawRecords", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.RecordsIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_indexes", 
    "_rebuild", 
    "_seq", 
    "_sum", 
    "addRecords", 
    "findRecord", 
    "getFactor", 
    "getRecord", 
    "next"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ResultRecord"
  ]
}

### gui.battle_results.reusable.records.RecordsIterator._rebuild

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.RecordsIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.RecordsIterator._sum

- Kind: method
- Signature: (self, method, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.RecordsIterator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 7, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.RecordsIterator.addRecords

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.RecordsIterator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.RecordsIterator.findRecord

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.RecordsIterator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.RecordsIterator.getFactor

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.RecordsIterator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.RecordsIterator.getRecord

- Kind: method
- Signature: (self, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.RecordsIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.RecordsIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.RecordsIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.ReplayRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_diff", 
    "_getFactor", 
    "_name", 
    "_value", 
    "getName", 
    "getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ResultRecord"
  ]
}

### gui.battle_results.reusable.records.ReplayRecord._getFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.ReplayRecord.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.ReplayRecord.getRecord

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.ReplayRecords

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_addRecord", 
    "_getRecord", 
    "_records", 
    "findRecord", 
    "getFactor", 
    "getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ResultRecord"
  ]
}

### gui.battle_results.reusable.records.ReplayRecords._addRecord

- Kind: method
- Signature: (self, op, name, value, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecords", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "op", 
      "name", 
      "value", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.ReplayRecords._getRecord

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecords", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.ReplayRecords.findRecord

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecords", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.ReplayRecords.getFactor

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecords", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.ReplayRecords.getRecord

- Kind: method
- Signature: (self, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ReplayRecords", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.ResultRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "findRecord", 
    "getFactor", 
    "getRecord"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.records.ResultRecord.findRecord

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ResultRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.ResultRecord.getFactor

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ResultRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.ResultRecord.getRecord

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ResultRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.SubReplayRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecord"
  ]
}

### gui.battle_results.reusable.records.SubReplayRecord.getRecord

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.SubReplayRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.ValueReplay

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

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__addCoeffImpl

- Kind: method
- Signature: (self, initial, value, coeff, op)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__checkParam

- Kind: method
- Signature: (self, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__getFactorValue

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opAdd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opAddCoeff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opMul

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opSub

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opSubCoeff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__opTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__setInitial

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay._ValueReplay__validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay.addMultipliedValue

- Kind: method
- Signature: (self, other, coeff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay.applyFactorToTag

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay.getDiffForTag

- Kind: method
- Signature: (self, seekForTagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay.makeStepCompDescr

- Kind: method
- Signature: (op, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay.parseStepCompDescr

- Kind: method
- Signature: (packedStep)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay.recordName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.records.ValueReplay"
}

### gui.battle_results.reusable.records.ValueReplay.subMultipliedValue

- Kind: method
- Signature: (self, other, coeff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay.tag

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.ValueReplay.unpack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.records.ValueReplay", 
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

### gui.battle_results.reusable.records.collectReplayRecordMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.convertFactorToPercent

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.records.makeReplayValueRound

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/records.py", 
    "first_line": 14, 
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

- gui.battle_results.reusable.records.CoefficientReplayRecord — DECLARES_METHOD → gui.battle_results.reusable.records.CoefficientReplayRecord.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.CoefficientReplayRecord — INHERITS → gui.battle_results.reusable.records.ReplayRecord (Runtime class __bases__)
- gui.battle_results.reusable.records.FactorReplayRecord — DECLARES_METHOD → gui.battle_results.reusable.records.FactorReplayRecord.getFactor (Runtime class dictionary)
- gui.battle_results.reusable.records.FactorReplayRecord — DECLARES_METHOD → gui.battle_results.reusable.records.FactorReplayRecord.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.FactorReplayRecord — INHERITS → gui.battle_results.reusable.records.ReplayRecord (Runtime class __bases__)
- gui.battle_results.reusable.records.RawRecords — DECLARES_METHOD → gui.battle_results.reusable.records.RawRecords.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.RawRecords — INHERITS → gui.battle_results.reusable.records.ResultRecord (Runtime class __bases__)
- gui.battle_results.reusable.records.RecordsIterator — DECLARES_METHOD → gui.battle_results.reusable.records.RecordsIterator._rebuild (Runtime class dictionary)
- gui.battle_results.reusable.records.RecordsIterator — DECLARES_METHOD → gui.battle_results.reusable.records.RecordsIterator._sum (Runtime class dictionary)
- gui.battle_results.reusable.records.RecordsIterator — DECLARES_METHOD → gui.battle_results.reusable.records.RecordsIterator.addRecords (Runtime class dictionary)
- gui.battle_results.reusable.records.RecordsIterator — DECLARES_METHOD → gui.battle_results.reusable.records.RecordsIterator.findRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.RecordsIterator — DECLARES_METHOD → gui.battle_results.reusable.records.RecordsIterator.getFactor (Runtime class dictionary)
- gui.battle_results.reusable.records.RecordsIterator — DECLARES_METHOD → gui.battle_results.reusable.records.RecordsIterator.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.RecordsIterator — DECLARES_METHOD → gui.battle_results.reusable.records.RecordsIterator.next (Runtime class dictionary)
- gui.battle_results.reusable.records.RecordsIterator — INHERITS → gui.battle_results.reusable.records.ResultRecord (Runtime class __bases__)
- gui.battle_results.reusable.records.ReplayRecords — DECLARES_METHOD → gui.battle_results.reusable.records.ReplayRecords._addRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecords — DECLARES_METHOD → gui.battle_results.reusable.records.ReplayRecords._getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecords — DECLARES_METHOD → gui.battle_results.reusable.records.ReplayRecords.findRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecords — DECLARES_METHOD → gui.battle_results.reusable.records.ReplayRecords.getFactor (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecords — DECLARES_METHOD → gui.battle_results.reusable.records.ReplayRecords.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecords — INHERITS → gui.battle_results.reusable.records.ResultRecord (Runtime class __bases__)
- gui.battle_results.reusable.records.ReplayRecord — DECLARES_METHOD → gui.battle_results.reusable.records.ReplayRecord._getFactor (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecord — DECLARES_METHOD → gui.battle_results.reusable.records.ReplayRecord.getName (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecord — DECLARES_METHOD → gui.battle_results.reusable.records.ReplayRecord.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.ReplayRecord — INHERITS → gui.battle_results.reusable.records.ResultRecord (Runtime class __bases__)
- gui.battle_results.reusable.records.ResultRecord — DECLARES_METHOD → gui.battle_results.reusable.records.ResultRecord.findRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.ResultRecord — DECLARES_METHOD → gui.battle_results.reusable.records.ResultRecord.getFactor (Runtime class dictionary)
- gui.battle_results.reusable.records.ResultRecord — DECLARES_METHOD → gui.battle_results.reusable.records.ResultRecord.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.ResultRecord — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.records.SubReplayRecord — DECLARES_METHOD → gui.battle_results.reusable.records.SubReplayRecord.getRecord (Runtime class dictionary)
- gui.battle_results.reusable.records.SubReplayRecord — INHERITS → gui.battle_results.reusable.records.ReplayRecord (Runtime class __bases__)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay._ValueReplay__addCoeffImpl (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay._ValueReplay__checkParam (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay._ValueReplay__getFactorValue (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay._ValueReplay__opAdd (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay._ValueReplay__opAddCoeff (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay._ValueReplay__opFactor (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay._ValueReplay__opMul (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay._ValueReplay__opSet (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay._ValueReplay__opSub (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay._ValueReplay__opSubCoeff (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay._ValueReplay__opTag (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay._ValueReplay__setInitial (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay._ValueReplay__validate (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay.addMultipliedValue (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay.applyFactorToTag (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay.getDiffForTag (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay.makeStepCompDescr (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay.pack (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay.parseStepCompDescr (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay.subMultipliedValue (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay.tag (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.records.ValueReplay.unpack (Runtime class dictionary)
- gui.battle_results.reusable.records.ValueReplay — DECLARES_PROPERTY → gui.battle_results.reusable.records.ValueReplay.recordName (Runtime property descriptor)
- gui.battle_results.reusable.records — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:28Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 55 relationships.
