# visual_script.debug_manager_blocks_base runtime API

- Module: visual_script.debug_manager_blocks_base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:02Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### visual_script.debug_manager_blocks_base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "COLORS", 
    "DEFAULT_COLOR", 
    "DebugManager", 
    "DebugManagerBlock", 
    "DebugManagerBlockMeta", 
    "Meta", 
    "SLOT_TYPE", 
    "absolute_import", 
    "errorVScript", 
    "int32ToUint32", 
    "isGroupEnabled", 
    "setGroupEnabled", 
    "uint32toInt32"
  ]
}

### visual_script.debug_manager_blocks_base.ASPECT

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

### visual_script.debug_manager_blocks_base.Block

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

### visual_script.debug_manager_blocks_base.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Block", 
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

### visual_script.debug_manager_blocks_base.COLORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BLUE", 
    "DARK_BLUE", 
    "DARK_GREEN", 
    "DEFAULT", 
    "GREEN", 
    "RED", 
    "WHITE", 
    "ZERO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.debug_manager_blocks_base.DebugManagerBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createDataInputSlot", 
    "_eventSlotsEnabled", 
    "_execute", 
    "_groupAutoEnable", 
    "_nameSlotEnabled", 
    "_slotGetValue", 
    "captionText"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.debug_manager_blocks_base.DebugManagerBlockMeta"
  ]
}

### visual_script.debug_manager_blocks_base.DebugManagerBlock._createDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotName", 
      "slotType", 
      "slotDefaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "String", 
      ""
    ], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.DebugManagerBlock._eventSlotsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.DebugManagerBlock._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.DebugManagerBlock._groupAutoEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.DebugManagerBlock._nameSlotEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.DebugManagerBlock._slotGetValue

- Kind: method
- Signature: (self, slotName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.DebugManagerBlock.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.DebugManagerBlockMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script.debug_manager_blocks_base.DebugManagerBlockMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlockMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.DebugManagerBlockMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlockMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.DebugManagerBlockMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlockMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.Meta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.debug_manager_blocks_base.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.SLOT_TYPE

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

### visual_script.debug_manager_blocks_base.errorVScript

- Kind: function
- Signature: (owner, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "owner", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/misc.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.int32ToUint32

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.isGroupEnabled

- Kind: function
- Signature: (groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.setGroupEnabled

- Kind: function
- Signature: (groupID, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupID", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks_base.uint32toInt32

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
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

- visual_script.debug_manager_blocks_base.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block._getInitParams (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block._getSlots (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block._writeLog (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block.blockId (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block.captionText (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block.onFinishScript (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block.onStartScript (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block.planName (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block.validate (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Block.validateAllRequired (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.debug_manager_blocks_base.COLORS — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.debug_manager_blocks_base.DebugManagerBlockMeta — DECLARES_METHOD → visual_script.debug_manager_blocks_base.DebugManagerBlockMeta.blockAspects (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlockMeta — DECLARES_METHOD → visual_script.debug_manager_blocks_base.DebugManagerBlockMeta.blockCategory (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlockMeta — DECLARES_METHOD → visual_script.debug_manager_blocks_base.DebugManagerBlockMeta.blockColor (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlockMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.debug_manager_blocks_base.DebugManagerBlock — DECLARES_METHOD → visual_script.debug_manager_blocks_base.DebugManagerBlock._createDataInputSlot (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlock — DECLARES_METHOD → visual_script.debug_manager_blocks_base.DebugManagerBlock._eventSlotsEnabled (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlock — DECLARES_METHOD → visual_script.debug_manager_blocks_base.DebugManagerBlock._execute (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlock — DECLARES_METHOD → visual_script.debug_manager_blocks_base.DebugManagerBlock._groupAutoEnable (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlock — DECLARES_METHOD → visual_script.debug_manager_blocks_base.DebugManagerBlock._nameSlotEnabled (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlock — DECLARES_METHOD → visual_script.debug_manager_blocks_base.DebugManagerBlock._slotGetValue (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlock — DECLARES_METHOD → visual_script.debug_manager_blocks_base.DebugManagerBlock.captionText (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlock — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.debug_manager_blocks_base.DebugManagerBlock — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlockMeta (Runtime class __bases__)
- visual_script.debug_manager_blocks_base.Meta — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Meta.blockAspects (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Meta — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Meta.blockCategory (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Meta — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Meta.blockColor (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Meta — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Meta.blockIcon (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Meta — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Meta.blockModule (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Meta — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Meta.blockName (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Meta — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Meta.initParams (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Meta — DECLARES_METHOD → visual_script.debug_manager_blocks_base.Meta.mode (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.debug_manager_blocks_base.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.debug_manager_blocks_base — IMPORTS → DebugManager (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:02Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 43 relationships.
