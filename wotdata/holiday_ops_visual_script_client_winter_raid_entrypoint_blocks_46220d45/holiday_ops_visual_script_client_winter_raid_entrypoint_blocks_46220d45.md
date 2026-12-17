# holiday_ops.visual_script_client.winter_raid_entrypoint_blocks runtime API

- Module: holiday_ops.visual_script_client.winter_raid_entrypoint_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:52Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "EntrypointState", 
    "GetWinterRaidState", 
    "NewYearMeta", 
    "OnWinterRaidStateChanged", 
    "PeriodType", 
    "VScriptEnum", 
    "WinterRaidEntrypointStateEnum", 
    "_getEntrypointState", 
    "absolute_import", 
    "dependency", 
    "dependencyImporter", 
    "grinch_skeletons_battle_controller", 
    "grinch_skeletons_progression_controller", 
    "periodic_battles_models", 
    "typing"
  ]
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.ASPECT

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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block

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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block", 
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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.EntrypointState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "OPEN", 
    "POST_BATTLES", 
    "PRE_BATTLES", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.GetWinterRaidState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_GetWinterRaidState__grinchCtrl", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.GetWinterRaidState._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.GetWinterRaidState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/winter_raid_entrypoint_blocks.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta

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

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OnWinterRaidStateChanged__grinchCtrl", 
    "onFinishScript", 
    "onStartScript", 
    "update"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/winter_raid_entrypoint_blocks.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/winter_raid_entrypoint_blocks.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged.update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/winter_raid_entrypoint_blocks.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.PeriodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_enum"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/winter_raid_entrypoint_blocks.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/winter_raid_entrypoint_blocks.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/winter_raid_entrypoint_blocks.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks._getEntrypointState

- Kind: function
- Signature: (grinchCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "grinchCtrl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/winter_raid_entrypoint_blocks.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.dependencyImporter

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

- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._getInitParams (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._getSlots (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block._writeLog (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.blockId (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.captionText (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.planName (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.validate (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block.validateAllRequired (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.EntrypointState — INHERITS → enum.IntEnum (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.GetWinterRaidState — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.GetWinterRaidState._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.GetWinterRaidState — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.GetWinterRaidState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockAspects (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockCategory (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockColor (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta.blockIcon (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.NewYearMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged.update (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.OnWinterRaidStateChanged — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.PeriodType — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.slotType (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.vs_aspects (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.vs_enum (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum.vs_name (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.VScriptEnum — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum.slotType (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum.vs_aspects (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum — DECLARES_METHOD → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum.vs_enum (Runtime class dictionary)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks.WinterRaidEntrypointStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks — IMPORTS → grinch.skeletons.battle_controller (Runtime module namespace reference)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks — IMPORTS → grinch_progression.skeletons.game_controller (Runtime module namespace reference)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks — IMPORTS → gui.periodic_battles.models (Runtime module namespace reference)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.visual_script_client.winter_raid_entrypoint_blocks — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:52Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 48 relationships.
