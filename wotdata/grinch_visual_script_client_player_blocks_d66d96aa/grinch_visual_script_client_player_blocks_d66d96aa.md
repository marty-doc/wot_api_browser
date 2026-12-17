# grinch.visual_script_client.player_blocks runtime API

- Module: grinch.visual_script_client.player_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:52Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### grinch.visual_script_client.player_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "ChangeMissileLauncherState", 
    "SLOT_TYPE", 
    "VehicleMeta", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### grinch.visual_script_client.player_blocks.ASPECT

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

### grinch.visual_script_client.player_blocks.Block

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

### grinch.visual_script_client.player_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.Block", 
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

### grinch.visual_script_client.player_blocks.ChangeMissileLauncherState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_execute", 
    "blockAspects", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### grinch.visual_script_client.player_blocks.ChangeMissileLauncherState._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.ChangeMissileLauncherState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/player_blocks.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.player_blocks.ChangeMissileLauncherState.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.ChangeMissileLauncherState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/player_blocks.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.player_blocks.ChangeMissileLauncherState.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.ChangeMissileLauncherState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/player_blocks.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.player_blocks.SLOT_TYPE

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

### grinch.visual_script_client.player_blocks.VehicleMeta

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

### grinch.visual_script_client.player_blocks.VehicleMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.VehicleMeta", 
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

### grinch.visual_script_client.player_blocks.VehicleMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.VehicleMeta", 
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

### grinch.visual_script_client.player_blocks.VehicleMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.player_blocks.VehicleMeta", 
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

### grinch.visual_script_client.player_blocks._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.visual_script_client.player_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block._getInitParams (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block._getSlots (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block._writeLog (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block.blockId (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block.captionText (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block.onFinishScript (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block.onStartScript (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block.planName (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block.validate (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.player_blocks.Block.validateAllRequired (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- grinch.visual_script_client.player_blocks.ChangeMissileLauncherState — DECLARES_METHOD → grinch.visual_script_client.player_blocks.ChangeMissileLauncherState._execute (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.ChangeMissileLauncherState — DECLARES_METHOD → grinch.visual_script_client.player_blocks.ChangeMissileLauncherState.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.ChangeMissileLauncherState — DECLARES_METHOD → grinch.visual_script_client.player_blocks.ChangeMissileLauncherState.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.ChangeMissileLauncherState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.player_blocks.ChangeMissileLauncherState — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- grinch.visual_script_client.player_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.player_blocks.VehicleMeta — DECLARES_METHOD → grinch.visual_script_client.player_blocks.VehicleMeta.blockCategory (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.VehicleMeta — DECLARES_METHOD → grinch.visual_script_client.player_blocks.VehicleMeta.blockColor (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.VehicleMeta — DECLARES_METHOD → grinch.visual_script_client.player_blocks.VehicleMeta.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.player_blocks.VehicleMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- grinch.visual_script_client.player_blocks — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.visual_script_client.player_blocks — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:52Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 30 relationships.
