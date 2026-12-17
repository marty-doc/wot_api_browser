# visual_script_client.event_platform_blocks runtime API

- Module: visual_script_client.event_platform_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:10Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### visual_script_client.event_platform_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ASPECT", 
    "AddMarkerAtPoint", 
    "Avatar", 
    "Block", 
    "EventPlatformMeta", 
    "InitParam", 
    "Math", 
    "Meta", 
    "RemoveMarkerAtPoint", 
    "SLOT_TYPE", 
    "absolute_import", 
    "battle_session", 
    "dependency", 
    "dependencyImporter", 
    "range"
  ]
}

### visual_script_client.event_platform_blocks.ASPECT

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

### visual_script_client.event_platform_blocks.AddMarkerAtPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_execute", 
    "blockIcon", 
    "guiSessionProvider"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.event_platform_blocks.EventPlatformMeta"
  ]
}

### visual_script_client.event_platform_blocks.AddMarkerAtPoint._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.AddMarkerAtPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/event_platform_blocks.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.event_platform_blocks.AddMarkerAtPoint.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.AddMarkerAtPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/event_platform_blocks.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.event_platform_blocks.Block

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

### visual_script_client.event_platform_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Block", 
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

### visual_script_client.event_platform_blocks.EventPlatformMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.event_platform_blocks.EventPlatformMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.EventPlatformMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/event_platform_blocks.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.event_platform_blocks.EventPlatformMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.EventPlatformMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/event_platform_blocks.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.event_platform_blocks.EventPlatformMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.EventPlatformMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/event_platform_blocks.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.event_platform_blocks.InitParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.event_platform_blocks.Meta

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

### visual_script_client.event_platform_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Meta", 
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

### visual_script_client.event_platform_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Meta", 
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

### visual_script_client.event_platform_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Meta", 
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

### visual_script_client.event_platform_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Meta", 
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

### visual_script_client.event_platform_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Meta", 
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

### visual_script_client.event_platform_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Meta", 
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

### visual_script_client.event_platform_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Meta", 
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

### visual_script_client.event_platform_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.Meta", 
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

### visual_script_client.event_platform_blocks.RemoveMarkerAtPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute", 
    "blockIcon", 
    "guiSessionProvider", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.event_platform_blocks.EventPlatformMeta"
  ]
}

### visual_script_client.event_platform_blocks.RemoveMarkerAtPoint._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.RemoveMarkerAtPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/event_platform_blocks.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.event_platform_blocks.RemoveMarkerAtPoint.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.RemoveMarkerAtPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/event_platform_blocks.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.event_platform_blocks.RemoveMarkerAtPoint.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.RemoveMarkerAtPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/event_platform_blocks.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.event_platform_blocks.SLOT_TYPE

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

### visual_script_client.event_platform_blocks.dependencyImporter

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

### visual_script_client.event_platform_blocks.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### visual_script_client.event_platform_blocks.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.event_platform_blocks.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.event_platform_blocks.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.event_platform_blocks.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.event_platform_blocks.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.event_platform_blocks.range"
}

### visual_script_client.event_platform_blocks.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.event_platform_blocks.range"
}

### visual_script_client.event_platform_blocks.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.event_platform_blocks.range"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script_client.event_platform_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.event_platform_blocks.AddMarkerAtPoint — DECLARES_METHOD → visual_script_client.event_platform_blocks.AddMarkerAtPoint._execute (Runtime class dictionary)
- visual_script_client.event_platform_blocks.AddMarkerAtPoint — DECLARES_METHOD → visual_script_client.event_platform_blocks.AddMarkerAtPoint.blockIcon (Runtime class dictionary)
- visual_script_client.event_platform_blocks.AddMarkerAtPoint — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.event_platform_blocks.AddMarkerAtPoint — INHERITS → visual_script_client.event_platform_blocks.EventPlatformMeta (Runtime class __bases__)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — DECLARES_METHOD → visual_script_client.event_platform_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.event_platform_blocks.EventPlatformMeta — DECLARES_METHOD → visual_script_client.event_platform_blocks.EventPlatformMeta.blockAspects (Runtime class dictionary)
- visual_script_client.event_platform_blocks.EventPlatformMeta — DECLARES_METHOD → visual_script_client.event_platform_blocks.EventPlatformMeta.blockCategory (Runtime class dictionary)
- visual_script_client.event_platform_blocks.EventPlatformMeta — DECLARES_METHOD → visual_script_client.event_platform_blocks.EventPlatformMeta.blockIcon (Runtime class dictionary)
- visual_script_client.event_platform_blocks.EventPlatformMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.event_platform_blocks.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.event_platform_blocks.Meta — DECLARES_METHOD → visual_script_client.event_platform_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta — DECLARES_METHOD → visual_script_client.event_platform_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta — DECLARES_METHOD → visual_script_client.event_platform_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta — DECLARES_METHOD → visual_script_client.event_platform_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta — DECLARES_METHOD → visual_script_client.event_platform_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta — DECLARES_METHOD → visual_script_client.event_platform_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta — DECLARES_METHOD → visual_script_client.event_platform_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta — DECLARES_METHOD → visual_script_client.event_platform_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.event_platform_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.event_platform_blocks.RemoveMarkerAtPoint — DECLARES_METHOD → visual_script_client.event_platform_blocks.RemoveMarkerAtPoint._execute (Runtime class dictionary)
- visual_script_client.event_platform_blocks.RemoveMarkerAtPoint — DECLARES_METHOD → visual_script_client.event_platform_blocks.RemoveMarkerAtPoint.blockIcon (Runtime class dictionary)
- visual_script_client.event_platform_blocks.RemoveMarkerAtPoint — DECLARES_METHOD → visual_script_client.event_platform_blocks.RemoveMarkerAtPoint.initParams (Runtime class dictionary)
- visual_script_client.event_platform_blocks.RemoveMarkerAtPoint — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.event_platform_blocks.RemoveMarkerAtPoint — INHERITS → visual_script_client.event_platform_blocks.EventPlatformMeta (Runtime class __bases__)
- visual_script_client.event_platform_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.event_platform_blocks.range — DECLARES_METHOD → visual_script_client.event_platform_blocks.range._newrange__getitem_slice (Runtime class dictionary)
- visual_script_client.event_platform_blocks.range — DECLARES_METHOD → visual_script_client.event_platform_blocks.range.count (Runtime class dictionary)
- visual_script_client.event_platform_blocks.range — DECLARES_METHOD → visual_script_client.event_platform_blocks.range.index (Runtime class dictionary)
- visual_script_client.event_platform_blocks.range — DECLARES_PROPERTY → visual_script_client.event_platform_blocks.range.start (Runtime property descriptor)
- visual_script_client.event_platform_blocks.range — DECLARES_PROPERTY → visual_script_client.event_platform_blocks.range.step (Runtime property descriptor)
- visual_script_client.event_platform_blocks.range — DECLARES_PROPERTY → visual_script_client.event_platform_blocks.range.stop (Runtime property descriptor)
- visual_script_client.event_platform_blocks.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- visual_script_client.event_platform_blocks — IMPORTS → Avatar (Runtime module namespace reference)
- visual_script_client.event_platform_blocks — IMPORTS → Math (Runtime module namespace reference)
- visual_script_client.event_platform_blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)
- visual_script_client.event_platform_blocks — IMPORTS → skeletons.gui.battle_session (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:10Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 53 relationships.
