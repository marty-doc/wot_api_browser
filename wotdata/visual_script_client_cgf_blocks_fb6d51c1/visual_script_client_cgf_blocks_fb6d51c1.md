# visual_script_client.cgf_blocks runtime API

- Module: visual_script_client.cgf_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:09Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### visual_script_client.cgf_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "Block", 
    "CGF", 
    "CGFClientMeta", 
    "CGFMeta", 
    "GameObjectWrapper", 
    "GenericComponents", 
    "GetVehicleAppearanceGameObject", 
    "GetVehicleGameObject", 
    "HierarchySingletonMixin", 
    "IS_VS_EDITOR", 
    "LOG_WARNING", 
    "OnVehiclePassengerInfo", 
    "RAC", 
    "ROCKET_ACCELERATION_STATE", 
    "RocketAcceleratorEvents", 
    "RocketAcceleratorSettings", 
    "SLOT_TYPE", 
    "SimulatedVehicle", 
    "UNKNOWN_VEHICLE_ID", 
    "Vehicle", 
    "VehiclePassengerInfoWatcher", 
    "_extractRACComponent", 
    "_logger", 
    "absolute_import", 
    "cgf_helpers", 
    "dependencyImporter", 
    "errorVScript", 
    "hasVehiclePassengerCtrl", 
    "logging", 
    "tankStructure", 
    "typing", 
    "weakref"
  ]
}

### visual_script_client.cgf_blocks.ASPECT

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

### visual_script_client.cgf_blocks.Block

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

### visual_script_client.cgf_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.Block", 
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

### visual_script_client.cgf_blocks.CGFClientMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "blockAspects"
  ], 
  "bases": [
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

### visual_script_client.cgf_blocks.CGFClientMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.CGFClientMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.CGFMeta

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

### visual_script_client.cgf_blocks.CGFMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.CGFMeta", 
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

### visual_script_client.cgf_blocks.CGFMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.CGFMeta", 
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

### visual_script_client.cgf_blocks.CGFMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.CGFMeta", 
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

### visual_script_client.cgf_blocks.CGFMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.CGFMeta", 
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

### visual_script_client.cgf_blocks.GameObjectWrapper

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

### visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_exec", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.cgf_blocks.CGFClientMeta", 
    "visual_script_client.cgf_blocks.HierarchySingletonMixin"
  ]
}

### visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.GetVehicleGameObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_exec", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.cgf_blocks.CGFClientMeta", 
    "visual_script_client.cgf_blocks.HierarchySingletonMixin"
  ]
}

### visual_script_client.cgf_blocks.GetVehicleGameObject._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.GetVehicleGameObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.GetVehicleGameObject.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.GetVehicleGameObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.HierarchySingletonMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_setHierarchySingleton"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.cgf_blocks.HierarchySingletonMixin._setHierarchySingleton

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.HierarchySingletonMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.IS_VS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script_client.cgf_blocks.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnVehiclePassengerInfo__onVehiclePassengerUpdate", 
    "_OnVehiclePassengerInfo__onVehiclePassengerUpdating", 
    "_OnVehiclePassengerInfo__subscribe", 
    "_OnVehiclePassengerInfo__subscribeVehicle", 
    "_OnVehiclePassengerInfo__unsubscribe", 
    "_OnVehiclePassengerInfo__updateVehicleInfoByPassenger", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.cgf_blocks.CGFClientMeta", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher"
  ]
}

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__onVehiclePassengerUpdate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.OnVehiclePassengerInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__onVehiclePassengerUpdating

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.OnVehiclePassengerInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.OnVehiclePassengerInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__subscribeVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.OnVehiclePassengerInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.OnVehiclePassengerInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__updateVehicleInfoByPassenger

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.OnVehiclePassengerInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.OnVehiclePassengerInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.ROCKET_ACCELERATION_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "DEPLOYING", 
    "DISABLED", 
    "EMPTY", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

### visual_script_client.cgf_blocks.ROCKET_ACCELERATION_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.ROCKET_ACCELERATION_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.RocketAcceleratorEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_RocketAcceleratorEvents__activate", 
    "_RocketAcceleratorEvents__deactivate", 
    "_RocketAcceleratorEvents__onStateChange", 
    "_RocketAcceleratorEvents__onTryActivate", 
    "_RocketAcceleratorEvents__onWrongState", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.cgf_blocks.CGFClientMeta"
  ]
}

### visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__onStateChange

- Kind: method
- Signature: (self, status, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorEvents", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "status", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__onTryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__onWrongState

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.cgf_blocks.RocketAcceleratorEvents.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.RocketAcceleratorSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_RocketAcceleratorSettings__execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.cgf_blocks.CGFClientMeta"
  ]
}

### visual_script_client.cgf_blocks.RocketAcceleratorSettings._RocketAcceleratorSettings__execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.RocketAcceleratorSettings.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.SLOT_TYPE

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

### visual_script_client.cgf_blocks.UNKNOWN_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getVehiclePassengerCtrl", 
    "getVehiclePassengerCurrentVehicleID", 
    "startVehiclePassengerLateListening", 
    "startVehiclePassengerListening", 
    "stopVehiclePassengerListening"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher"
  ]
}

### visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_mixins.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.startVehiclePassengerListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.stopVehiclePassengerListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.cgf_blocks._extractRACComponent

- Kind: function
- Signature: (gameObjectLink)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gameObjectLink"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/cgf_blocks.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.cgf_blocks._logger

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

### visual_script_client.cgf_blocks.dependencyImporter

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

### visual_script_client.cgf_blocks.errorVScript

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

### visual_script_client.cgf_blocks.hasVehiclePassengerCtrl

- Kind: function
- Signature: (ctrlName=passengerCtrl, defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctrlName", 
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "passengerCtrl", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 11, 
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

- visual_script_client.cgf_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — DECLARES_METHOD → visual_script_client.cgf_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.cgf_blocks.CGFClientMeta — DECLARES_METHOD → visual_script_client.cgf_blocks.CGFClientMeta.blockAspects (Runtime class dictionary)
- visual_script_client.cgf_blocks.CGFClientMeta — INHERITS → visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- visual_script_client.cgf_blocks.CGFMeta — DECLARES_METHOD → visual_script_client.cgf_blocks.CGFMeta.blockAspects (Runtime class dictionary)
- visual_script_client.cgf_blocks.CGFMeta — DECLARES_METHOD → visual_script_client.cgf_blocks.CGFMeta.blockCategory (Runtime class dictionary)
- visual_script_client.cgf_blocks.CGFMeta — DECLARES_METHOD → visual_script_client.cgf_blocks.CGFMeta.blockColor (Runtime class dictionary)
- visual_script_client.cgf_blocks.CGFMeta — DECLARES_METHOD → visual_script_client.cgf_blocks.CGFMeta.blockIcon (Runtime class dictionary)
- visual_script_client.cgf_blocks.CGFMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.cgf_blocks.GameObjectWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject — DECLARES_METHOD → visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject._exec (Runtime class dictionary)
- visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject — DECLARES_METHOD → visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject.validate (Runtime class dictionary)
- visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject — INHERITS → visual_script_client.cgf_blocks.CGFClientMeta (Runtime class __bases__)
- visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject — INHERITS → visual_script_client.cgf_blocks.HierarchySingletonMixin (Runtime class __bases__)
- visual_script_client.cgf_blocks.GetVehicleGameObject — DECLARES_METHOD → visual_script_client.cgf_blocks.GetVehicleGameObject._exec (Runtime class dictionary)
- visual_script_client.cgf_blocks.GetVehicleGameObject — DECLARES_METHOD → visual_script_client.cgf_blocks.GetVehicleGameObject.validate (Runtime class dictionary)
- visual_script_client.cgf_blocks.GetVehicleGameObject — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.cgf_blocks.GetVehicleGameObject — INHERITS → visual_script_client.cgf_blocks.CGFClientMeta (Runtime class __bases__)
- visual_script_client.cgf_blocks.GetVehicleGameObject — INHERITS → visual_script_client.cgf_blocks.HierarchySingletonMixin (Runtime class __bases__)
- visual_script_client.cgf_blocks.HierarchySingletonMixin — DECLARES_METHOD → visual_script_client.cgf_blocks.HierarchySingletonMixin._setHierarchySingleton (Runtime class dictionary)
- visual_script_client.cgf_blocks.HierarchySingletonMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo — DECLARES_METHOD → visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__onVehiclePassengerUpdate (Runtime class dictionary)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo — DECLARES_METHOD → visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__onVehiclePassengerUpdating (Runtime class dictionary)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo — DECLARES_METHOD → visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__subscribe (Runtime class dictionary)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo — DECLARES_METHOD → visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__subscribeVehicle (Runtime class dictionary)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo — DECLARES_METHOD → visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__unsubscribe (Runtime class dictionary)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo — DECLARES_METHOD → visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__updateVehicleInfoByPassenger (Runtime class dictionary)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo — DECLARES_METHOD → visual_script_client.cgf_blocks.OnVehiclePassengerInfo.blockAspects (Runtime class dictionary)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo — INHERITS → visual_script_client.cgf_blocks.CGFClientMeta (Runtime class __bases__)
- visual_script_client.cgf_blocks.ROCKET_ACCELERATION_STATE — DECLARES_METHOD → visual_script_client.cgf_blocks.ROCKET_ACCELERATION_STATE.toString (Runtime class dictionary)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents — DECLARES_METHOD → visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__activate (Runtime class dictionary)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents — DECLARES_METHOD → visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__deactivate (Runtime class dictionary)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents — DECLARES_METHOD → visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__onStateChange (Runtime class dictionary)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents — DECLARES_METHOD → visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__onTryActivate (Runtime class dictionary)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents — DECLARES_METHOD → visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__onWrongState (Runtime class dictionary)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents — DECLARES_METHOD → visual_script_client.cgf_blocks.RocketAcceleratorEvents.blockAspects (Runtime class dictionary)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents — INHERITS → visual_script_client.cgf_blocks.CGFClientMeta (Runtime class __bases__)
- visual_script_client.cgf_blocks.RocketAcceleratorSettings — DECLARES_METHOD → visual_script_client.cgf_blocks.RocketAcceleratorSettings._RocketAcceleratorSettings__execute (Runtime class dictionary)
- visual_script_client.cgf_blocks.RocketAcceleratorSettings — DECLARES_METHOD → visual_script_client.cgf_blocks.RocketAcceleratorSettings.blockAspects (Runtime class dictionary)
- visual_script_client.cgf_blocks.RocketAcceleratorSettings — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.cgf_blocks.RocketAcceleratorSettings — INHERITS → visual_script_client.cgf_blocks.CGFClientMeta (Runtime class __bases__)
- visual_script_client.cgf_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher — DECLARES_METHOD → visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl (Runtime class dictionary)
- visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher — DECLARES_METHOD → visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID (Runtime class dictionary)
- visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher — DECLARES_METHOD → visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening (Runtime class dictionary)
- visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher — DECLARES_METHOD → visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.startVehiclePassengerListening (Runtime class dictionary)
- visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher — DECLARES_METHOD → visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.stopVehiclePassengerListening (Runtime class dictionary)
- visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher (Runtime class __bases__)
- visual_script_client.cgf_blocks — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- visual_script_client.cgf_blocks — IMPORTS → BigWorld (Runtime module namespace reference)
- visual_script_client.cgf_blocks — IMPORTS → CGF (Runtime module namespace reference)
- visual_script_client.cgf_blocks — IMPORTS → GenericComponents (Runtime module namespace reference)
- visual_script_client.cgf_blocks — IMPORTS → SimulatedVehicle (Runtime module namespace reference)
- visual_script_client.cgf_blocks — IMPORTS → Vehicle (Runtime module namespace reference)
- visual_script_client.cgf_blocks — IMPORTS → cgf_common.cgf_helpers (Runtime module namespace reference)
- visual_script_client.cgf_blocks — IMPORTS → cgf_components.rocket_acceleration_component (Runtime module namespace reference)
- visual_script_client.cgf_blocks — IMPORTS → logging (Runtime module namespace reference)
- visual_script_client.cgf_blocks — IMPORTS → typing (Runtime module namespace reference)
- visual_script_client.cgf_blocks — IMPORTS → vehicle_systems.tankStructure (Runtime module namespace reference)
- visual_script_client.cgf_blocks — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:09Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 80 relationships.
