# grinch_common.visual_script_common.cgf_blocks runtime API

- Module: grinch_common.visual_script_common.cgf_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:01Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### grinch_common.visual_script_common.cgf_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "CGF", 
    "CGFMeta", 
    "GenericComponents", 
    "GrinchAttachPosition", 
    "SLOT_TYPE", 
    "absolute_import", 
    "dependencyImporter"
  ]
}

### grinch_common.visual_script_common.cgf_blocks.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.visual_script_common.cgf_blocks.Block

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

### grinch_common.visual_script_common.cgf_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block", 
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

### grinch_common.visual_script_common.cgf_blocks.CGFMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.CGFMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/cgf_blocks.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.CGFMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/cgf_blocks.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.CGFMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/cgf_blocks.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.CGFMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/cgf_blocks.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_execute", 
    "blockAspects", 
    "blockCategory"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

### grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/visual_script_common/cgf_blocks.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/visual_script_common/cgf_blocks.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/visual_script_common/cgf_blocks.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.visual_script_common.cgf_blocks.SLOT_TYPE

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

### grinch_common.visual_script_common.cgf_blocks.dependencyImporter

- Kind: function
- Signature: (*modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dependency.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch_common.visual_script_common.cgf_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block._getInitParams (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block._getSlots (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block._writeLog (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block.blockId (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block.captionText (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block.onFinishScript (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block.onStartScript (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block.planName (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block.validate (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.Block.validateAllRequired (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- grinch_common.visual_script_common.cgf_blocks.CGFMeta — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockAspects (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.CGFMeta — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockCategory (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.CGFMeta — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockColor (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.CGFMeta — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockIcon (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.CGFMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition._execute (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition.blockAspects (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition — DECLARES_METHOD → grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition.blockCategory (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition — INHERITS → visual_script.block.Block (Runtime class __bases__)
- grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition — INHERITS → visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- grinch_common.visual_script_common.cgf_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.visual_script_common.cgf_blocks — IMPORTS → CGF (Runtime module namespace reference)
- grinch_common.visual_script_common.cgf_blocks — IMPORTS → GenericComponents (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:01Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 31 relationships.
