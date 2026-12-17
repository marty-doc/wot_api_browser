# visual_script.qa_education_blocks runtime API

- Module: visual_script.qa_education_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:05Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### visual_script.qa_education_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Block", 
    "CheckTriangleLesson1", 
    "CheckTriangleLesson2", 
    "QAMeta", 
    "SLOT_TYPE", 
    "absolute_import", 
    "division", 
    "math"
  ]
}

### visual_script.qa_education_blocks.Block

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script.qa_education_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "slotType", 
      "editorType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "slotType", 
      "fun"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "fun"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.CheckTriangleLesson1

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ex_c", 
    "_ex_s", 
    "blockCategory", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.qa_blocks.QAMeta"
  ]
}

### visual_script.qa_education_blocks.CheckTriangleLesson1._ex_c

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.CheckTriangleLesson1", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/qa_education_blocks.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.CheckTriangleLesson1._ex_s

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.CheckTriangleLesson1", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/qa_education_blocks.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.CheckTriangleLesson1.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.CheckTriangleLesson1", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/qa_education_blocks.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.CheckTriangleLesson1.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.CheckTriangleLesson1", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/qa_education_blocks.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.CheckTriangleLesson2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ex_a", 
    "_ex_b", 
    "_ex_c", 
    "blockCategory", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.qa_blocks.QAMeta"
  ]
}

### visual_script.qa_education_blocks.CheckTriangleLesson2._ex_a

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.CheckTriangleLesson2", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/qa_education_blocks.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.CheckTriangleLesson2._ex_b

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.CheckTriangleLesson2", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/qa_education_blocks.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.CheckTriangleLesson2._ex_c

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.CheckTriangleLesson2", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/qa_education_blocks.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.CheckTriangleLesson2.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.CheckTriangleLesson2", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/qa_education_blocks.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.CheckTriangleLesson2.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.CheckTriangleLesson2", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/qa_education_blocks.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.QAMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "mode"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script.qa_education_blocks.QAMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.QAMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/qa_blocks.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.QAMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.QAMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/qa_blocks.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.QAMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.QAMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/qa_blocks.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.QAMeta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.qa_education_blocks.QAMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/qa_blocks.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.qa_education_blocks.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block._getSlots (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block._writeLog (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block.blockId (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block.captionText (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block.planName (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block.validate (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — DECLARES_METHOD → visual_script.qa_education_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script.qa_education_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.qa_education_blocks.CheckTriangleLesson1 — DECLARES_METHOD → visual_script.qa_education_blocks.CheckTriangleLesson1._ex_c (Runtime class dictionary)
- visual_script.qa_education_blocks.CheckTriangleLesson1 — DECLARES_METHOD → visual_script.qa_education_blocks.CheckTriangleLesson1._ex_s (Runtime class dictionary)
- visual_script.qa_education_blocks.CheckTriangleLesson1 — DECLARES_METHOD → visual_script.qa_education_blocks.CheckTriangleLesson1.blockCategory (Runtime class dictionary)
- visual_script.qa_education_blocks.CheckTriangleLesson1 — DECLARES_METHOD → visual_script.qa_education_blocks.CheckTriangleLesson1.validate (Runtime class dictionary)
- visual_script.qa_education_blocks.CheckTriangleLesson1 — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.qa_education_blocks.CheckTriangleLesson1 — INHERITS → visual_script.qa_blocks.QAMeta (Runtime class __bases__)
- visual_script.qa_education_blocks.CheckTriangleLesson2 — DECLARES_METHOD → visual_script.qa_education_blocks.CheckTriangleLesson2._ex_a (Runtime class dictionary)
- visual_script.qa_education_blocks.CheckTriangleLesson2 — DECLARES_METHOD → visual_script.qa_education_blocks.CheckTriangleLesson2._ex_b (Runtime class dictionary)
- visual_script.qa_education_blocks.CheckTriangleLesson2 — DECLARES_METHOD → visual_script.qa_education_blocks.CheckTriangleLesson2._ex_c (Runtime class dictionary)
- visual_script.qa_education_blocks.CheckTriangleLesson2 — DECLARES_METHOD → visual_script.qa_education_blocks.CheckTriangleLesson2.blockCategory (Runtime class dictionary)
- visual_script.qa_education_blocks.CheckTriangleLesson2 — DECLARES_METHOD → visual_script.qa_education_blocks.CheckTriangleLesson2.validate (Runtime class dictionary)
- visual_script.qa_education_blocks.CheckTriangleLesson2 — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.qa_education_blocks.CheckTriangleLesson2 — INHERITS → visual_script.qa_blocks.QAMeta (Runtime class __bases__)
- visual_script.qa_education_blocks.QAMeta — DECLARES_METHOD → visual_script.qa_education_blocks.QAMeta.blockCategory (Runtime class dictionary)
- visual_script.qa_education_blocks.QAMeta — DECLARES_METHOD → visual_script.qa_education_blocks.QAMeta.blockColor (Runtime class dictionary)
- visual_script.qa_education_blocks.QAMeta — DECLARES_METHOD → visual_script.qa_education_blocks.QAMeta.blockIcon (Runtime class dictionary)
- visual_script.qa_education_blocks.QAMeta — DECLARES_METHOD → visual_script.qa_education_blocks.QAMeta.mode (Runtime class dictionary)
- visual_script.qa_education_blocks.QAMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.qa_education_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.qa_education_blocks — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:05Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 37 relationships.
