# visual_script_client.sound_blocks runtime API

- Module: visual_script_client.sound_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:13Z
- Symbols: 91
- Resources: 0

## Runtime symbols

### visual_script_client.sound_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ASPECT", 
    "BattleReplay", 
    "BigWorld", 
    "Block", 
    "Create2DSound", 
    "Create3DSound", 
    "EDITOR_TYPE", 
    "GetSoundName", 
    "IsSoundPlaying", 
    "Meta", 
    "MusicControllerWWISE", 
    "PlayCombatMusic", 
    "PlayGlobalSound", 
    "PlaySound", 
    "PlaySoundOnVehicleSoundObject", 
    "SLOT_TYPE", 
    "ScheduleDelayedSound2D", 
    "SetGlobalSoundRTPC", 
    "SetGlobalSoundState", 
    "SetGlobalSoundSwitch", 
    "SetMusicSkipArenaChanges", 
    "SetMutedSounds", 
    "SetSoundRTPC", 
    "SetSoundSwitch", 
    "SoundGroups", 
    "SoundMeta", 
    "StopSound", 
    "TriggerSoundOnEngine", 
    "Vehicular", 
    "_logger", 
    "absolute_import", 
    "arrayOf", 
    "dependencyImporter", 
    "errorVScript", 
    "helpers", 
    "logging", 
    "tankStructure"
  ]
}

### visual_script_client.sound_blocks.ASPECT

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

### visual_script_client.sound_blocks.Block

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

### visual_script_client.sound_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Block", 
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

### visual_script_client.sound_blocks.Create2DSound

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

### visual_script_client.sound_blocks.Create2DSound._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Create2DSound", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.Create3DSound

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

### visual_script_client.sound_blocks.Create3DSound._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Create3DSound", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.EDITOR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.sound_blocks.GetSoundName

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

### visual_script_client.sound_blocks.GetSoundName._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.GetSoundName", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.IsSoundPlaying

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

### visual_script_client.sound_blocks.IsSoundPlaying._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.IsSoundPlaying", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.Meta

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

### visual_script_client.sound_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Meta", 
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

### visual_script_client.sound_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Meta", 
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

### visual_script_client.sound_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Meta", 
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

### visual_script_client.sound_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Meta", 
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

### visual_script_client.sound_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Meta", 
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

### visual_script_client.sound_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Meta", 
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

### visual_script_client.sound_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Meta", 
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

### visual_script_client.sound_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.Meta", 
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

### visual_script_client.sound_blocks.PlayCombatMusic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doMute", 
    "_doPlay", 
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

### visual_script_client.sound_blocks.PlayCombatMusic._doMute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.PlayCombatMusic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.PlayCombatMusic._doPlay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.PlayCombatMusic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.PlayCombatMusic._execute

- Kind: method
- Signature: (self, play)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.PlayCombatMusic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "play"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.PlayCombatMusic.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.PlayCombatMusic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.PlayGlobalSound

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

### visual_script_client.sound_blocks.PlayGlobalSound._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.PlayGlobalSound", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.PlaySound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_PlaySound__onSoundEnd", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

### visual_script_client.sound_blocks.PlaySound._PlaySound__onSoundEnd

- Kind: method
- Signature: (self, sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.PlaySound", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.PlaySound._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.PlaySound", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.PlaySoundOnVehicleSoundObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TANK_SOUND_OBJ_NAME_TO_INDEX", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

### visual_script_client.sound_blocks.PlaySoundOnVehicleSoundObject._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.PlaySoundOnVehicleSoundObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.SLOT_TYPE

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

### visual_script_client.sound_blocks.ScheduleDelayedSound2D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ScheduleDelayedSound2D__cancelTimer", 
    "_ScheduleDelayedSound2D__initDefaults", 
    "_ScheduleDelayedSound2D__playSound", 
    "_ScheduleDelayedSound2D__playSoundAfterDelay", 
    "_ScheduleDelayedSound2D__start", 
    "_ScheduleDelayedSound2D__startTimer", 
    "_ScheduleDelayedSound2D__stop", 
    "_ScheduleDelayedSound2D__stopSound", 
    "captionText", 
    "onFinishScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__cancelTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__initDefaults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__playSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__playSoundAfterDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__startTimer

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__stopSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.ScheduleDelayedSound2D.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.ScheduleDelayedSound2D.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.SetGlobalSoundRTPC

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_setValue"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

### visual_script_client.sound_blocks.SetGlobalSoundRTPC._setValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.SetGlobalSoundRTPC", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.SetGlobalSoundState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_setValue"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

### visual_script_client.sound_blocks.SetGlobalSoundState._setValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.SetGlobalSoundState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.SetGlobalSoundSwitch

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_setValue"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

### visual_script_client.sound_blocks.SetGlobalSoundSwitch._setValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.SetGlobalSoundSwitch", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.SetMusicSkipArenaChanges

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
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

### visual_script_client.sound_blocks.SetMusicSkipArenaChanges._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.SetMusicSkipArenaChanges", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.SetMusicSkipArenaChanges.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.SetMusicSkipArenaChanges", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.SetMutedSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_execute", 
    "blockAspects", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

### visual_script_client.sound_blocks.SetMutedSounds._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.SetMutedSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.SetMutedSounds.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.SetMutedSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.SetMutedSounds.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.SetMutedSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.SetSoundRTPC

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_setValue"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

### visual_script_client.sound_blocks.SetSoundRTPC._setValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.SetSoundRTPC", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.SetSoundSwitch

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_setValue"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

### visual_script_client.sound_blocks.SetSoundSwitch._setValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.SetSoundSwitch", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.SoundMeta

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

### visual_script_client.sound_blocks.SoundMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.SoundMeta", 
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

### visual_script_client.sound_blocks.SoundMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.SoundMeta", 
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

### visual_script_client.sound_blocks.SoundMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.SoundMeta", 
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

### visual_script_client.sound_blocks.SoundMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.SoundMeta", 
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

### visual_script_client.sound_blocks.StopSound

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

### visual_script_client.sound_blocks.StopSound._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.StopSound", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.TriggerSoundOnEngine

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

### visual_script_client.sound_blocks.TriggerSoundOnEngine._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.sound_blocks.TriggerSoundOnEngine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/sound_blocks.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks._logger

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

### visual_script_client.sound_blocks.arrayOf

- Kind: function
- Signature: (slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "slotType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/slot_types.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.sound_blocks.dependencyImporter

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

### visual_script_client.sound_blocks.errorVScript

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script_client.sound_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — DECLARES_METHOD → visual_script_client.sound_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.sound_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.sound_blocks.Create2DSound — DECLARES_METHOD → visual_script_client.sound_blocks.Create2DSound._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.Create2DSound — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.Create2DSound — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.Create3DSound — DECLARES_METHOD → visual_script_client.sound_blocks.Create3DSound._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.Create3DSound — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.Create3DSound — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.sound_blocks.GetSoundName — DECLARES_METHOD → visual_script_client.sound_blocks.GetSoundName._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.GetSoundName — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.GetSoundName — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.IsSoundPlaying — DECLARES_METHOD → visual_script_client.sound_blocks.IsSoundPlaying._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.IsSoundPlaying — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.IsSoundPlaying — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.Meta — DECLARES_METHOD → visual_script_client.sound_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.sound_blocks.Meta — DECLARES_METHOD → visual_script_client.sound_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.sound_blocks.Meta — DECLARES_METHOD → visual_script_client.sound_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.sound_blocks.Meta — DECLARES_METHOD → visual_script_client.sound_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.sound_blocks.Meta — DECLARES_METHOD → visual_script_client.sound_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.sound_blocks.Meta — DECLARES_METHOD → visual_script_client.sound_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.sound_blocks.Meta — DECLARES_METHOD → visual_script_client.sound_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.sound_blocks.Meta — DECLARES_METHOD → visual_script_client.sound_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.sound_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.sound_blocks.PlayCombatMusic — DECLARES_METHOD → visual_script_client.sound_blocks.PlayCombatMusic._doMute (Runtime class dictionary)
- visual_script_client.sound_blocks.PlayCombatMusic — DECLARES_METHOD → visual_script_client.sound_blocks.PlayCombatMusic._doPlay (Runtime class dictionary)
- visual_script_client.sound_blocks.PlayCombatMusic — DECLARES_METHOD → visual_script_client.sound_blocks.PlayCombatMusic._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.PlayCombatMusic — DECLARES_METHOD → visual_script_client.sound_blocks.PlayCombatMusic.blockAspects (Runtime class dictionary)
- visual_script_client.sound_blocks.PlayCombatMusic — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.PlayCombatMusic — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.PlayGlobalSound — DECLARES_METHOD → visual_script_client.sound_blocks.PlayGlobalSound._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.PlayGlobalSound — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.PlayGlobalSound — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.PlaySoundOnVehicleSoundObject — DECLARES_METHOD → visual_script_client.sound_blocks.PlaySoundOnVehicleSoundObject._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.PlaySoundOnVehicleSoundObject — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.PlaySoundOnVehicleSoundObject — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.PlaySound — DECLARES_METHOD → visual_script_client.sound_blocks.PlaySound._PlaySound__onSoundEnd (Runtime class dictionary)
- visual_script_client.sound_blocks.PlaySound — DECLARES_METHOD → visual_script_client.sound_blocks.PlaySound._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.PlaySound — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.PlaySound — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D — DECLARES_METHOD → visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__cancelTimer (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D — DECLARES_METHOD → visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__initDefaults (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D — DECLARES_METHOD → visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__playSound (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D — DECLARES_METHOD → visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__playSoundAfterDelay (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D — DECLARES_METHOD → visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__start (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D — DECLARES_METHOD → visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__startTimer (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D — DECLARES_METHOD → visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__stop (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D — DECLARES_METHOD → visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__stopSound (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D — DECLARES_METHOD → visual_script_client.sound_blocks.ScheduleDelayedSound2D.captionText (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D — DECLARES_METHOD → visual_script_client.sound_blocks.ScheduleDelayedSound2D.onFinishScript (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SetGlobalSoundRTPC — DECLARES_METHOD → visual_script_client.sound_blocks.SetGlobalSoundRTPC._setValue (Runtime class dictionary)
- visual_script_client.sound_blocks.SetGlobalSoundRTPC — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.SetGlobalSoundRTPC — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SetGlobalSoundState — DECLARES_METHOD → visual_script_client.sound_blocks.SetGlobalSoundState._setValue (Runtime class dictionary)
- visual_script_client.sound_blocks.SetGlobalSoundState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.SetGlobalSoundState — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SetGlobalSoundSwitch — DECLARES_METHOD → visual_script_client.sound_blocks.SetGlobalSoundSwitch._setValue (Runtime class dictionary)
- visual_script_client.sound_blocks.SetGlobalSoundSwitch — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.SetGlobalSoundSwitch — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SetMusicSkipArenaChanges — DECLARES_METHOD → visual_script_client.sound_blocks.SetMusicSkipArenaChanges._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.SetMusicSkipArenaChanges — DECLARES_METHOD → visual_script_client.sound_blocks.SetMusicSkipArenaChanges.blockAspects (Runtime class dictionary)
- visual_script_client.sound_blocks.SetMusicSkipArenaChanges — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.SetMusicSkipArenaChanges — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SetMutedSounds — DECLARES_METHOD → visual_script_client.sound_blocks.SetMutedSounds._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.SetMutedSounds — DECLARES_METHOD → visual_script_client.sound_blocks.SetMutedSounds.blockAspects (Runtime class dictionary)
- visual_script_client.sound_blocks.SetMutedSounds — DECLARES_METHOD → visual_script_client.sound_blocks.SetMutedSounds.validate (Runtime class dictionary)
- visual_script_client.sound_blocks.SetMutedSounds — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.SetMutedSounds — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SetSoundRTPC — DECLARES_METHOD → visual_script_client.sound_blocks.SetSoundRTPC._setValue (Runtime class dictionary)
- visual_script_client.sound_blocks.SetSoundRTPC — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.SetSoundRTPC — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SetSoundSwitch — DECLARES_METHOD → visual_script_client.sound_blocks.SetSoundSwitch._setValue (Runtime class dictionary)
- visual_script_client.sound_blocks.SetSoundSwitch — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.SetSoundSwitch — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SoundMeta — DECLARES_METHOD → visual_script_client.sound_blocks.SoundMeta.blockAspects (Runtime class dictionary)
- visual_script_client.sound_blocks.SoundMeta — DECLARES_METHOD → visual_script_client.sound_blocks.SoundMeta.blockCategory (Runtime class dictionary)
- visual_script_client.sound_blocks.SoundMeta — DECLARES_METHOD → visual_script_client.sound_blocks.SoundMeta.blockColor (Runtime class dictionary)
- visual_script_client.sound_blocks.SoundMeta — DECLARES_METHOD → visual_script_client.sound_blocks.SoundMeta.blockIcon (Runtime class dictionary)
- visual_script_client.sound_blocks.SoundMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.sound_blocks.StopSound — DECLARES_METHOD → visual_script_client.sound_blocks.StopSound._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.StopSound — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.StopSound — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.TriggerSoundOnEngine — DECLARES_METHOD → visual_script_client.sound_blocks.TriggerSoundOnEngine._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.TriggerSoundOnEngine — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.TriggerSoundOnEngine — INHERITS → visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- visual_script_client.sound_blocks — IMPORTS → BattleReplay (Runtime module namespace reference)
- visual_script_client.sound_blocks — IMPORTS → BigWorld (Runtime module namespace reference)
- visual_script_client.sound_blocks — IMPORTS → MusicControllerWWISE (Runtime module namespace reference)
- visual_script_client.sound_blocks — IMPORTS → SoundGroups (Runtime module namespace reference)
- visual_script_client.sound_blocks — IMPORTS → Vehicular (Runtime module namespace reference)
- visual_script_client.sound_blocks — IMPORTS → helpers (Runtime module namespace reference)
- visual_script_client.sound_blocks — IMPORTS → logging (Runtime module namespace reference)
- visual_script_client.sound_blocks — IMPORTS → vehicle_systems.tankStructure (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:13Z | runtime_introspection | Read-only REPL inventory: 91 symbols and 113 relationships.
