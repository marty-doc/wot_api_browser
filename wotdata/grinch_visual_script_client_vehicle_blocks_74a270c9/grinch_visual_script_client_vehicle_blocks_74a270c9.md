# grinch.visual_script_client.vehicle_blocks runtime API

- Module: grinch.visual_script_client.vehicle_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:53Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### grinch.visual_script_client.vehicle_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "HasDamagedModules", 
    "SLOT_TYPE", 
    "VehicleMeta", 
    "absolute_import"
  ]
}

### grinch.visual_script_client.vehicle_blocks.ASPECT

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

### grinch.visual_script_client.vehicle_blocks.Block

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

### grinch.visual_script_client.vehicle_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.Block", 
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

### grinch.visual_script_client.vehicle_blocks.HasDamagedModules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### grinch.visual_script_client.vehicle_blocks.HasDamagedModules._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.HasDamagedModules", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/vehicle_blocks.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.vehicle_blocks.HasDamagedModules.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.HasDamagedModules", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/vehicle_blocks.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.vehicle_blocks.SLOT_TYPE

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

### grinch.visual_script_client.vehicle_blocks.VehicleMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### grinch.visual_script_client.vehicle_blocks.VehicleMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.VehicleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.vehicle_blocks.VehicleMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.VehicleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.vehicle_blocks.VehicleMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.vehicle_blocks.VehicleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/vehicle_blocks.py", 
    "first_line": 30, 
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

- grinch.visual_script_client.vehicle_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block._getInitParams (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block._getSlots (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block._writeLog (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block.blockId (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block.captionText (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block.onFinishScript (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block.onStartScript (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block.planName (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block.validate (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.Block.validateAllRequired (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- grinch.visual_script_client.vehicle_blocks.HasDamagedModules — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.HasDamagedModules._execute (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.HasDamagedModules — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.HasDamagedModules.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.HasDamagedModules — INHERITS → visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.vehicle_blocks.HasDamagedModules — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- grinch.visual_script_client.vehicle_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.vehicle_blocks.VehicleMeta — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.VehicleMeta.blockCategory (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.VehicleMeta — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.VehicleMeta.blockColor (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.VehicleMeta — DECLARES_METHOD → grinch.visual_script_client.vehicle_blocks.VehicleMeta.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.vehicle_blocks.VehicleMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:53Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 27 relationships.
