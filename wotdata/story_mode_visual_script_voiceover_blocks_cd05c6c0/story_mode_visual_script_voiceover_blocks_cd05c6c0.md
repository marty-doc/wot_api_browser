# story_mode.visual_script.voiceover_blocks runtime API

- Module: story_mode.visual_script.voiceover_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:26Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### story_mode.visual_script.voiceover_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Block", 
    "PlayVoiceover", 
    "SLOT_TYPE", 
    "SoundMeta", 
    "StopVoiceover", 
    "absolute_import"
  ]
}

### story_mode.visual_script.voiceover_blocks.Block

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

### story_mode.visual_script.voiceover_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.Block", 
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

### story_mode.visual_script.voiceover_blocks.PlayVoiceover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execute", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

### story_mode.visual_script.voiceover_blocks.PlayVoiceover._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.PlayVoiceover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/voiceover_blocks.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.voiceover_blocks.PlayVoiceover.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.PlayVoiceover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/voiceover_blocks.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.voiceover_blocks.SLOT_TYPE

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

### story_mode.visual_script.voiceover_blocks.SoundMeta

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

### story_mode.visual_script.voiceover_blocks.SoundMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.SoundMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.voiceover_blocks.SoundMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.SoundMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.voiceover_blocks.SoundMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.SoundMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.voiceover_blocks.SoundMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.SoundMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.voiceover_blocks.StopVoiceover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

### story_mode.visual_script.voiceover_blocks.StopVoiceover._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.voiceover_blocks.StopVoiceover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/voiceover_blocks.py", 
    "first_line": 98, 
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

- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block._getInitParams (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block._getSlots (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block._writeLog (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block.blockId (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block.captionText (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block.onFinishScript (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block.onStartScript (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block.planName (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block.validate (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.Block.validateAllRequired (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- story_mode.visual_script.voiceover_blocks.PlayVoiceover — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.PlayVoiceover._execute (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.PlayVoiceover — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.PlayVoiceover.validate (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.PlayVoiceover — INHERITS → visual_script.block.Block (Runtime class __bases__)
- story_mode.visual_script.voiceover_blocks.PlayVoiceover — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- story_mode.visual_script.voiceover_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.visual_script.voiceover_blocks.SoundMeta — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.SoundMeta.blockAspects (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.SoundMeta — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.SoundMeta.blockCategory (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.SoundMeta — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.SoundMeta.blockColor (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.SoundMeta — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.SoundMeta.blockIcon (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.SoundMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- story_mode.visual_script.voiceover_blocks.StopVoiceover — DECLARES_METHOD → story_mode.visual_script.voiceover_blocks.StopVoiceover._execute (Runtime class dictionary)
- story_mode.visual_script.voiceover_blocks.StopVoiceover — INHERITS → visual_script.block.Block (Runtime class __bases__)
- story_mode.visual_script.voiceover_blocks.StopVoiceover — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:26Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 30 relationships.
