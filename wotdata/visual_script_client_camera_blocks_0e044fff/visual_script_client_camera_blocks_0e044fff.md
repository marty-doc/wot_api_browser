# visual_script_client.camera_blocks runtime API

- Module: visual_script_client.camera_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:08Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### visual_script_client.camera_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ASPECT", 
    "ActivateCameraWithOverlay", 
    "Block", 
    "CGF", 
    "CameraMeta", 
    "DeactivateCameraWithOverlay", 
    "GetCamera", 
    "GetCameraName", 
    "InputHandler", 
    "Keys", 
    "Meta", 
    "OnCameraSwitched", 
    "SLOT_TYPE", 
    "SwitchCamera", 
    "absolute_import", 
    "cameras", 
    "dependency", 
    "dependencyImporter", 
    "game_control", 
    "hangar_camera_manager", 
    "lock_overlays", 
    "utils"
  ]
}

### visual_script_client.camera_blocks.ASPECT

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

### visual_script_client.camera_blocks.ActivateCameraWithOverlay

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_execute", 
    "_handleKeyEvent", 
    "blockAspects", 
    "onFinishScript", 
    "onStartScript", 
    "overlay"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.camera_blocks.CameraMeta"
  ]
}

### visual_script_client.camera_blocks.ActivateCameraWithOverlay._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.ActivateCameraWithOverlay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.ActivateCameraWithOverlay._handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.ActivateCameraWithOverlay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.ActivateCameraWithOverlay.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.ActivateCameraWithOverlay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.ActivateCameraWithOverlay.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.ActivateCameraWithOverlay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.ActivateCameraWithOverlay.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.ActivateCameraWithOverlay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.Block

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

### visual_script_client.camera_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Block", 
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

### visual_script_client.camera_blocks.CameraMeta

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

### visual_script_client.camera_blocks.CameraMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.CameraMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.CameraMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.CameraMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.CameraMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.CameraMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.CameraMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.CameraMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.DeactivateCameraWithOverlay

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_execute", 
    "blockAspects", 
    "overlay"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.camera_blocks.CameraMeta"
  ]
}

### visual_script_client.camera_blocks.DeactivateCameraWithOverlay._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.DeactivateCameraWithOverlay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.DeactivateCameraWithOverlay.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.DeactivateCameraWithOverlay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.GetCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDirection", 
    "_getPosition", 
    "hangarSpace"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.camera_blocks.CameraMeta"
  ]
}

### visual_script_client.camera_blocks.GetCamera._getDirection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.GetCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.GetCamera._getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.GetCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.GetCameraName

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
    "visual_script_client.camera_blocks.CameraMeta"
  ]
}

### visual_script_client.camera_blocks.GetCameraName._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.GetCameraName", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.GetCameraName.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.GetCameraName", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.Meta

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

### visual_script_client.camera_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Meta", 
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

### visual_script_client.camera_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Meta", 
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

### visual_script_client.camera_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Meta", 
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

### visual_script_client.camera_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Meta", 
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

### visual_script_client.camera_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Meta", 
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

### visual_script_client.camera_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Meta", 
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

### visual_script_client.camera_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Meta", 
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

### visual_script_client.camera_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.Meta", 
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

### visual_script_client.camera_blocks.OnCameraSwitched

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "_onCameraSwitched", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.camera_blocks.CameraMeta"
  ]
}

### visual_script_client.camera_blocks.OnCameraSwitched._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.OnCameraSwitched", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.OnCameraSwitched._onCameraSwitched

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.OnCameraSwitched", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.OnCameraSwitched.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.OnCameraSwitched", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.SLOT_TYPE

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

### visual_script_client.camera_blocks.SwitchCamera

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
    "visual_script_client.camera_blocks.CameraMeta"
  ]
}

### visual_script_client.camera_blocks.SwitchCamera._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.SwitchCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.SwitchCamera.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.camera_blocks.SwitchCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/camera_blocks.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.camera_blocks.dependencyImporter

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

- visual_script_client.camera_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.camera_blocks.ActivateCameraWithOverlay — DECLARES_METHOD → visual_script_client.camera_blocks.ActivateCameraWithOverlay._execute (Runtime class dictionary)
- visual_script_client.camera_blocks.ActivateCameraWithOverlay — DECLARES_METHOD → visual_script_client.camera_blocks.ActivateCameraWithOverlay._handleKeyEvent (Runtime class dictionary)
- visual_script_client.camera_blocks.ActivateCameraWithOverlay — DECLARES_METHOD → visual_script_client.camera_blocks.ActivateCameraWithOverlay.blockAspects (Runtime class dictionary)
- visual_script_client.camera_blocks.ActivateCameraWithOverlay — DECLARES_METHOD → visual_script_client.camera_blocks.ActivateCameraWithOverlay.onFinishScript (Runtime class dictionary)
- visual_script_client.camera_blocks.ActivateCameraWithOverlay — DECLARES_METHOD → visual_script_client.camera_blocks.ActivateCameraWithOverlay.onStartScript (Runtime class dictionary)
- visual_script_client.camera_blocks.ActivateCameraWithOverlay — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.camera_blocks.ActivateCameraWithOverlay — INHERITS → visual_script_client.camera_blocks.CameraMeta (Runtime class __bases__)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — DECLARES_METHOD → visual_script_client.camera_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.camera_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.camera_blocks.CameraMeta — DECLARES_METHOD → visual_script_client.camera_blocks.CameraMeta.blockAspects (Runtime class dictionary)
- visual_script_client.camera_blocks.CameraMeta — DECLARES_METHOD → visual_script_client.camera_blocks.CameraMeta.blockCategory (Runtime class dictionary)
- visual_script_client.camera_blocks.CameraMeta — DECLARES_METHOD → visual_script_client.camera_blocks.CameraMeta.blockColor (Runtime class dictionary)
- visual_script_client.camera_blocks.CameraMeta — DECLARES_METHOD → visual_script_client.camera_blocks.CameraMeta.blockIcon (Runtime class dictionary)
- visual_script_client.camera_blocks.CameraMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.camera_blocks.DeactivateCameraWithOverlay — DECLARES_METHOD → visual_script_client.camera_blocks.DeactivateCameraWithOverlay._execute (Runtime class dictionary)
- visual_script_client.camera_blocks.DeactivateCameraWithOverlay — DECLARES_METHOD → visual_script_client.camera_blocks.DeactivateCameraWithOverlay.blockAspects (Runtime class dictionary)
- visual_script_client.camera_blocks.DeactivateCameraWithOverlay — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.camera_blocks.DeactivateCameraWithOverlay — INHERITS → visual_script_client.camera_blocks.CameraMeta (Runtime class __bases__)
- visual_script_client.camera_blocks.GetCameraName — DECLARES_METHOD → visual_script_client.camera_blocks.GetCameraName._execute (Runtime class dictionary)
- visual_script_client.camera_blocks.GetCameraName — DECLARES_METHOD → visual_script_client.camera_blocks.GetCameraName.blockAspects (Runtime class dictionary)
- visual_script_client.camera_blocks.GetCameraName — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.camera_blocks.GetCameraName — INHERITS → visual_script_client.camera_blocks.CameraMeta (Runtime class __bases__)
- visual_script_client.camera_blocks.GetCamera — DECLARES_METHOD → visual_script_client.camera_blocks.GetCamera._getDirection (Runtime class dictionary)
- visual_script_client.camera_blocks.GetCamera — DECLARES_METHOD → visual_script_client.camera_blocks.GetCamera._getPosition (Runtime class dictionary)
- visual_script_client.camera_blocks.GetCamera — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.camera_blocks.GetCamera — INHERITS → visual_script_client.camera_blocks.CameraMeta (Runtime class __bases__)
- visual_script_client.camera_blocks.Meta — DECLARES_METHOD → visual_script_client.camera_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.camera_blocks.Meta — DECLARES_METHOD → visual_script_client.camera_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.camera_blocks.Meta — DECLARES_METHOD → visual_script_client.camera_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.camera_blocks.Meta — DECLARES_METHOD → visual_script_client.camera_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.camera_blocks.Meta — DECLARES_METHOD → visual_script_client.camera_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.camera_blocks.Meta — DECLARES_METHOD → visual_script_client.camera_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.camera_blocks.Meta — DECLARES_METHOD → visual_script_client.camera_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.camera_blocks.Meta — DECLARES_METHOD → visual_script_client.camera_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.camera_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.camera_blocks.OnCameraSwitched — DECLARES_METHOD → visual_script_client.camera_blocks.OnCameraSwitched._initialize (Runtime class dictionary)
- visual_script_client.camera_blocks.OnCameraSwitched — DECLARES_METHOD → visual_script_client.camera_blocks.OnCameraSwitched._onCameraSwitched (Runtime class dictionary)
- visual_script_client.camera_blocks.OnCameraSwitched — DECLARES_METHOD → visual_script_client.camera_blocks.OnCameraSwitched.blockAspects (Runtime class dictionary)
- visual_script_client.camera_blocks.OnCameraSwitched — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.camera_blocks.OnCameraSwitched — INHERITS → visual_script_client.camera_blocks.CameraMeta (Runtime class __bases__)
- visual_script_client.camera_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.camera_blocks.SwitchCamera — DECLARES_METHOD → visual_script_client.camera_blocks.SwitchCamera._execute (Runtime class dictionary)
- visual_script_client.camera_blocks.SwitchCamera — DECLARES_METHOD → visual_script_client.camera_blocks.SwitchCamera.blockAspects (Runtime class dictionary)
- visual_script_client.camera_blocks.SwitchCamera — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.camera_blocks.SwitchCamera — INHERITS → visual_script_client.camera_blocks.CameraMeta (Runtime class __bases__)
- visual_script_client.camera_blocks — IMPORTS → AvatarInputHandler.cameras (Runtime module namespace reference)
- visual_script_client.camera_blocks — IMPORTS → CGF (Runtime module namespace reference)
- visual_script_client.camera_blocks — IMPORTS → Keys (Runtime module namespace reference)
- visual_script_client.camera_blocks — IMPORTS → cgf_components.hangar_camera_manager (Runtime module namespace reference)
- visual_script_client.camera_blocks — IMPORTS → gui.InputHandler (Runtime module namespace reference)
- visual_script_client.camera_blocks — IMPORTS → gui.shared.lock_overlays (Runtime module namespace reference)
- visual_script_client.camera_blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)
- visual_script_client.camera_blocks — IMPORTS → skeletons.gui.game_control (Runtime module namespace reference)
- visual_script_client.camera_blocks — IMPORTS → skeletons.gui.shared.utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:08Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 70 relationships.
