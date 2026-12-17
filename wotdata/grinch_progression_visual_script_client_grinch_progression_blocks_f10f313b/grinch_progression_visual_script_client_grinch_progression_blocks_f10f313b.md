# grinch_progression.visual_script_client.grinch_progression_blocks runtime API

- Module: grinch_progression.visual_script_client.grinch_progression_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:23Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### grinch_progression.visual_script_client.grinch_progression_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "GrinchProgressionMeta", 
    "Meta", 
    "SelectGrinchBattle", 
    "absolute_import", 
    "dependency", 
    "dependencyImporter", 
    "grinch_skeletons_battle_controller", 
    "grinch_skeletons_progression_controller", 
    "periodic_battles_models"
  ]
}

### grinch_progression.visual_script_client.grinch_progression_blocks.ASPECT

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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block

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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Block", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta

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

### grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/visual_script_client/grinch_progression_blocks.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/visual_script_client/grinch_progression_blocks.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/visual_script_client/grinch_progression_blocks.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/visual_script_client/grinch_progression_blocks.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.visual_script_client.grinch_progression_blocks.Meta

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

### grinch_progression.visual_script_client.grinch_progression_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Meta", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Meta", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Meta", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Meta", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Meta", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Meta", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Meta", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.Meta", 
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

### grinch_progression.visual_script_client.grinch_progression_blocks.SelectGrinchBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_SelectGrinchBattle__grinchCtrl", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta"
  ]
}

### grinch_progression.visual_script_client.grinch_progression_blocks.SelectGrinchBattle._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.visual_script_client.grinch_progression_blocks.SelectGrinchBattle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/visual_script_client/grinch_progression_blocks.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.visual_script_client.grinch_progression_blocks.dependencyImporter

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

- grinch_progression.visual_script_client.grinch_progression_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block._getInitParams (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block._getSlots (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block._writeLog (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block.blockId (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block.captionText (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block.onFinishScript (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block.onStartScript (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block.planName (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block.validate (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Block.validateAllRequired (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta.blockAspects (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta.blockCategory (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta.blockColor (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta.blockIcon (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- grinch_progression.visual_script_client.grinch_progression_blocks.Meta — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Meta.blockAspects (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Meta — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Meta.blockCategory (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Meta — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Meta.blockColor (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Meta — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Meta.blockIcon (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Meta — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Meta.blockModule (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Meta — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Meta.blockName (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Meta — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Meta.initParams (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Meta — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.Meta.mode (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.visual_script_client.grinch_progression_blocks.SelectGrinchBattle — DECLARES_METHOD → grinch_progression.visual_script_client.grinch_progression_blocks.SelectGrinchBattle._execute (Runtime class dictionary)
- grinch_progression.visual_script_client.grinch_progression_blocks.SelectGrinchBattle — INHERITS → grinch_progression.visual_script_client.grinch_progression_blocks.GrinchProgressionMeta (Runtime class __bases__)
- grinch_progression.visual_script_client.grinch_progression_blocks.SelectGrinchBattle — INHERITS → visual_script.block.Block (Runtime class __bases__)
- grinch_progression.visual_script_client.grinch_progression_blocks — IMPORTS → grinch.skeletons.battle_controller (Runtime module namespace reference)
- grinch_progression.visual_script_client.grinch_progression_blocks — IMPORTS → grinch_progression.skeletons.game_controller (Runtime module namespace reference)
- grinch_progression.visual_script_client.grinch_progression_blocks — IMPORTS → gui.periodic_battles.models (Runtime module namespace reference)
- grinch_progression.visual_script_client.grinch_progression_blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:23Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 39 relationships.
