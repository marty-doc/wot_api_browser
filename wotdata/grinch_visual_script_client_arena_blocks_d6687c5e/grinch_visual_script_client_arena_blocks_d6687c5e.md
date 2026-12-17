# grinch.visual_script_client.arena_blocks runtime API

- Module: grinch.visual_script_client.arena_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:52Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### grinch.visual_script_client.arena_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ASPECT", 
    "ArenaMeta", 
    "BigWorld", 
    "Block", 
    "CGFMeta", 
    "CacheGameObjects", 
    "ClearCacheGameObjects", 
    "DetachFromHierarchy", 
    "DynamicComponentTracker", 
    "GameObjectWrapper", 
    "GetPlayerTeam", 
    "GetVehicleClass", 
    "GrinchClientArenaComponents", 
    "InitParam", 
    "OnDynamicComponentCreatedOnVehicle", 
    "OnDynamicComponentDestroyedOnVehicle", 
    "RetrieveVisualStateGO", 
    "SLOT_TYPE", 
    "StoreVisualStateGO", 
    "WaitForAppearanceLoaded", 
    "_logger", 
    "absolute_import", 
    "arrayOf", 
    "g_playerEvents", 
    "logging", 
    "partial", 
    "safeWeakProxy", 
    "typing"
  ]
}

### grinch.visual_script_client.arena_blocks.ASPECT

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

### grinch.visual_script_client.arena_blocks.ArenaMeta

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

### grinch.visual_script_client.arena_blocks.ArenaMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.ArenaMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/arena_blocks.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.ArenaMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.ArenaMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/arena_blocks.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.ArenaMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.ArenaMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/arena_blocks.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.Block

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

### grinch.visual_script_client.arena_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.Block", 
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

### grinch.visual_script_client.arena_blocks.CGFMeta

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

### grinch.visual_script_client.arena_blocks.CGFMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.CGFMeta", 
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

### grinch.visual_script_client.arena_blocks.CGFMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.CGFMeta", 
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

### grinch.visual_script_client.arena_blocks.CGFMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.CGFMeta", 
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

### grinch.visual_script_client.arena_blocks.CGFMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.CGFMeta", 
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

### grinch.visual_script_client.arena_blocks.CacheGameObjects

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
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

### grinch.visual_script_client.arena_blocks.CacheGameObjects._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.CacheGameObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.CacheGameObjects.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.CacheGameObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.CacheGameObjects.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.CacheGameObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.ClearCacheGameObjects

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
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

### grinch.visual_script_client.arena_blocks.ClearCacheGameObjects._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.ClearCacheGameObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.ClearCacheGameObjects.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.ClearCacheGameObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.ClearCacheGameObjects.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.ClearCacheGameObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.DetachFromHierarchy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_exec", 
    "blockAspects", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

### grinch.visual_script_client.arena_blocks.DetachFromHierarchy._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.DetachFromHierarchy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.DetachFromHierarchy.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.DetachFromHierarchy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.DetachFromHierarchy.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.DetachFromHierarchy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_DynamicComponentTracker__notifyExistingComponents", 
    "_DynamicComponentTracker__onAvatarReady", 
    "_DynamicComponentTracker__onDynamicComponentCreated", 
    "_DynamicComponentTracker__onDynamicComponentDestroyed", 
    "_DynamicComponentTracker__onVehicleEnterWorld", 
    "_DynamicComponentTracker__onVehicleLeaveWorld", 
    "_DynamicComponentTracker__subscribe", 
    "_DynamicComponentTracker__unsubscribe", 
    "blockAspects", 
    "blockIcon", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__notifyExistingComponents

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onVehicleEnterWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onVehicleLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__subscribe

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__unsubscribe

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.DynamicComponentTracker.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.DynamicComponentTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.GameObjectWrapper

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

### grinch.visual_script_client.arena_blocks.GetPlayerTeam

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
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### grinch.visual_script_client.arena_blocks.GetPlayerTeam._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.GetPlayerTeam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.GetPlayerTeam.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.GetPlayerTeam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.GetVehicleClass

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
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### grinch.visual_script_client.arena_blocks.GetVehicleClass._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.GetVehicleClass", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.GetVehicleClass.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.GetVehicleClass", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.GrinchClientArenaComponents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "GRINCH_VISUAL_STATE_GO_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.visual_script_client.arena_blocks.InitParam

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

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_OnDynamicComponentCreatedOnVehicle__onCreated", 
    "blockAspects", 
    "blockIcon", 
    "captionText", 
    "componentName", 
    "initParams", 
    "onFinishScript", 
    "onStartScript", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle._OnDynamicComponentCreatedOnVehicle__onCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.componentName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle"
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OnDynamicComponentDestroyedOnVehicle__onDestroyed", 
    "_OnDynamicComponentDestroyedOnVehicle__onVehicleLeave", 
    "blockAspects", 
    "blockIcon", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle._OnDynamicComponentDestroyedOnVehicle__onDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle._OnDynamicComponentDestroyedOnVehicle__onVehicleLeave

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_RetrieveVisualStateGO__execute", 
    "blockAspects", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO._RetrieveVisualStateGO__execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.SLOT_TYPE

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

### grinch.visual_script_client.arena_blocks.StoreVisualStateGO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_StoreVisualStateGO__execute", 
    "blockAspects", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### grinch.visual_script_client.arena_blocks.StoreVisualStateGO._StoreVisualStateGO__execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.StoreVisualStateGO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.StoreVisualStateGO.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.StoreVisualStateGO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.StoreVisualStateGO.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.StoreVisualStateGO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_doTimeout", 
    "_execute", 
    "_isVehicleAppearanceConstructed", 
    "_onCompoundReady", 
    "_registerCallbacks", 
    "_unsubscribeCallbacks", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._doTimeout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._isVehicleAppearanceConstructed

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._onCompoundReady

- Kind: method
- Signature: (self, vehicle, isCompoundReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "isCompoundReady"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._registerCallbacks

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._unsubscribeCallbacks

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/arena_blocks.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.arena_blocks._logger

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

### grinch.visual_script_client.arena_blocks.arrayOf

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

### grinch.visual_script_client.arena_blocks.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### grinch.visual_script_client.arena_blocks.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.visual_script_client.arena_blocks.safeWeakProxy

- Kind: function
- Signature: (entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/shared_helpers.py", 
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

- grinch.visual_script_client.arena_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.ArenaMeta — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.ArenaMeta.blockCategory (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.ArenaMeta — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.ArenaMeta.blockColor (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.ArenaMeta — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.ArenaMeta.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.ArenaMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block._getInitParams (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block._getSlots (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block._writeLog (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block.blockId (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block.captionText (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block.onFinishScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block.onStartScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block.planName (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block.validate (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.Block.validateAllRequired (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.CGFMeta — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.CGFMeta.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.CGFMeta — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.CGFMeta.blockCategory (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.CGFMeta — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.CGFMeta.blockColor (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.CGFMeta — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.CGFMeta.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.CGFMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.CacheGameObjects — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.CacheGameObjects._execute (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.CacheGameObjects — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.CacheGameObjects.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.CacheGameObjects — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.CacheGameObjects.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.CacheGameObjects — INHERITS → visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.CacheGameObjects — INHERITS → visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.ClearCacheGameObjects — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.ClearCacheGameObjects._execute (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.ClearCacheGameObjects — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.ClearCacheGameObjects.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.ClearCacheGameObjects — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.ClearCacheGameObjects.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.ClearCacheGameObjects — INHERITS → visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.ClearCacheGameObjects — INHERITS → visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.DetachFromHierarchy — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.DetachFromHierarchy._exec (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DetachFromHierarchy — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.DetachFromHierarchy.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DetachFromHierarchy — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.DetachFromHierarchy.validate (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DetachFromHierarchy — INHERITS → visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.DetachFromHierarchy — INHERITS → visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__notifyExistingComponents (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onAvatarReady (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onDynamicComponentCreated (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onDynamicComponentDestroyed (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onVehicleEnterWorld (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__onVehicleLeaveWorld (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__subscribe (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.DynamicComponentTracker._DynamicComponentTracker__unsubscribe (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.DynamicComponentTracker.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.DynamicComponentTracker.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.DynamicComponentTracker.onFinishScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.DynamicComponentTracker.onStartScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.DynamicComponentTracker — INHERITS → visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.GameObjectWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.GetPlayerTeam — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.GetPlayerTeam._execute (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.GetPlayerTeam — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.GetPlayerTeam.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.GetPlayerTeam — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.GetPlayerTeam — INHERITS → visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.GetVehicleClass — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.GetVehicleClass._execute (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.GetVehicleClass — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.GetVehicleClass.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.GetVehicleClass — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.GetVehicleClass — INHERITS → visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.GrinchClientArenaComponents — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle._OnDynamicComponentCreatedOnVehicle__onCreated (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.captionText (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.initParams (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.onFinishScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.onStartScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.validate (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle — DECLARES_PROPERTY → grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle.componentName (Runtime property descriptor)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentCreatedOnVehicle — INHERITS → visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle._OnDynamicComponentDestroyedOnVehicle__onDestroyed (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle._OnDynamicComponentDestroyedOnVehicle__onVehicleLeave (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.onFinishScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle.onStartScript (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.OnDynamicComponentDestroyedOnVehicle — INHERITS → visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO._RetrieveVisualStateGO__execute (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.RetrieveVisualStateGO — INHERITS → visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.StoreVisualStateGO — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.StoreVisualStateGO._StoreVisualStateGO__execute (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.StoreVisualStateGO — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.StoreVisualStateGO.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.StoreVisualStateGO — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.StoreVisualStateGO.blockIcon (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.StoreVisualStateGO — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.StoreVisualStateGO — INHERITS → visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._doTimeout (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._execute (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._isVehicleAppearanceConstructed (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._onCompoundReady (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._registerCallbacks (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded._unsubscribeCallbacks (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded — DECLARES_METHOD → grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded.blockAspects (Runtime class dictionary)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded — INHERITS → visual_script.block.Block (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.WaitForAppearanceLoaded — INHERITS → visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.arena_blocks — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.visual_script_client.arena_blocks — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- grinch.visual_script_client.arena_blocks — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.visual_script_client.arena_blocks — IMPORTS → logging (Runtime module namespace reference)
- grinch.visual_script_client.arena_blocks — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:52Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 112 relationships.
