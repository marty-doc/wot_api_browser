# story_mode.visual_script.vehicle_blocks runtime API

- Module: story_mode.visual_script.vehicle_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:26Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### story_mode.visual_script.vehicle_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "List", 
    "OnPlayerAwarenessStateChange", 
    "OnSMAbilityWrongPoint", 
    "OnSMDistractionAbilityActivated", 
    "OnSMReconAbilityActivated", 
    "OnSMReconAbilitySpottedVehicles", 
    "PlayerEventMeta", 
    "SLOT_TYPE", 
    "SMAwarenessStateEnum", 
    "TYPE_CHECKING", 
    "TunableEventBlock", 
    "TunablePlayerVehicleEventBlock", 
    "absolute_import", 
    "arrayOf", 
    "weakref"
  ]
}

### story_mode.visual_script.vehicle_blocks.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### story_mode.visual_script.vehicle_blocks.OnPlayerAwarenessStateChange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "onAwarenessStateChanged", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### story_mode.visual_script.vehicle_blocks.OnPlayerAwarenessStateChange.onAwarenessStateChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.OnPlayerAwarenessStateChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.visual_script.vehicle_blocks.OnPlayerAwarenessStateChange.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.OnPlayerAwarenessStateChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/vehicle_blocks.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.OnPlayerAwarenessStateChange.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.OnPlayerAwarenessStateChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/vehicle_blocks.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.OnSMAbilityWrongPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "onFinishScript", 
    "onSMAbilityWrongPoint", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### story_mode.visual_script.vehicle_blocks.OnSMAbilityWrongPoint.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.OnSMAbilityWrongPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/vehicle_blocks.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.OnSMAbilityWrongPoint.onSMAbilityWrongPoint

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.OnSMAbilityWrongPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.visual_script.vehicle_blocks.OnSMAbilityWrongPoint.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.OnSMAbilityWrongPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/vehicle_blocks.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.OnSMDistractionAbilityActivated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "onFinishScript", 
    "onSMDistractionAbilityActivated", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### story_mode.visual_script.vehicle_blocks.OnSMDistractionAbilityActivated.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.OnSMDistractionAbilityActivated", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/vehicle_blocks.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.OnSMDistractionAbilityActivated.onSMDistractionAbilityActivated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.OnSMDistractionAbilityActivated", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.visual_script.vehicle_blocks.OnSMDistractionAbilityActivated.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.OnSMDistractionAbilityActivated", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/vehicle_blocks.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.OnSMReconAbilityActivated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "onFinishScript", 
    "onSMReconAbilityActivated", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### story_mode.visual_script.vehicle_blocks.OnSMReconAbilityActivated.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.OnSMReconAbilityActivated", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/vehicle_blocks.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.OnSMReconAbilityActivated.onSMReconAbilityActivated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.OnSMReconAbilityActivated", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.visual_script.vehicle_blocks.OnSMReconAbilityActivated.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.OnSMReconAbilityActivated", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/vehicle_blocks.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.OnSMReconAbilitySpottedVehicles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "onFinishScript", 
    "onSMReconAbilitySpottedVehicles", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### story_mode.visual_script.vehicle_blocks.OnSMReconAbilitySpottedVehicles.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.OnSMReconAbilitySpottedVehicles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/vehicle_blocks.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.OnSMReconAbilitySpottedVehicles.onSMReconAbilitySpottedVehicles

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.OnSMReconAbilitySpottedVehicles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.visual_script.vehicle_blocks.OnSMReconAbilitySpottedVehicles.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.OnSMReconAbilitySpottedVehicles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/vehicle_blocks.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.PlayerEventMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "blockIcon"
  ], 
  "bases": [
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### story_mode.visual_script.vehicle_blocks.PlayerEventMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.PlayerEventMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/player_blocks.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.SLOT_TYPE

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

### story_mode.visual_script.vehicle_blocks.SMAwarenessStateEnum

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

### story_mode.visual_script.vehicle_blocks.SMAwarenessStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.SMAwarenessStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/enums.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.SMAwarenessStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.SMAwarenessStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/enums.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.SMAwarenessStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.SMAwarenessStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/enums.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### story_mode.visual_script.vehicle_blocks.TunableEventBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_isReady", 
    "_push", 
    "eventProcessor", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

### story_mode.visual_script.vehicle_blocks.TunableEventBlock._isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.TunableEventBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.TunableEventBlock._push

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.TunableEventBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.TunableEventBlock.eventProcessor

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.TunableEventBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.TunableEventBlock.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.TunableEventBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/tunable_event_block.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.TunablePlayerVehicleEventBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "blockAspects", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

### story_mode.visual_script.vehicle_blocks.TunablePlayerVehicleEventBlock.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.TunablePlayerVehicleEventBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.TunablePlayerVehicleEventBlock.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.TunablePlayerVehicleEventBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.TunablePlayerVehicleEventBlock.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.vehicle_blocks.TunablePlayerVehicleEventBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/vehicle_common.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.vehicle_blocks.arrayOf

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.visual_script.vehicle_blocks.List — INHERITS → __builtin__.list (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.OnPlayerAwarenessStateChange — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.OnPlayerAwarenessStateChange.onAwarenessStateChanged (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.OnPlayerAwarenessStateChange — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.OnPlayerAwarenessStateChange.onFinishScript (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.OnPlayerAwarenessStateChange — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.OnPlayerAwarenessStateChange.onStartScript (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.OnPlayerAwarenessStateChange — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.OnPlayerAwarenessStateChange — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.OnSMAbilityWrongPoint — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.OnSMAbilityWrongPoint.onFinishScript (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.OnSMAbilityWrongPoint — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.OnSMAbilityWrongPoint.onSMAbilityWrongPoint (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.OnSMAbilityWrongPoint — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.OnSMAbilityWrongPoint.onStartScript (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.OnSMAbilityWrongPoint — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.OnSMAbilityWrongPoint — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.OnSMDistractionAbilityActivated — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.OnSMDistractionAbilityActivated.onFinishScript (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.OnSMDistractionAbilityActivated — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.OnSMDistractionAbilityActivated.onSMDistractionAbilityActivated (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.OnSMDistractionAbilityActivated — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.OnSMDistractionAbilityActivated.onStartScript (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.OnSMDistractionAbilityActivated — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.OnSMDistractionAbilityActivated — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.OnSMReconAbilityActivated — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.OnSMReconAbilityActivated.onFinishScript (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.OnSMReconAbilityActivated — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.OnSMReconAbilityActivated.onSMReconAbilityActivated (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.OnSMReconAbilityActivated — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.OnSMReconAbilityActivated.onStartScript (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.OnSMReconAbilityActivated — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.OnSMReconAbilityActivated — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.OnSMReconAbilitySpottedVehicles — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.OnSMReconAbilitySpottedVehicles.onFinishScript (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.OnSMReconAbilitySpottedVehicles — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.OnSMReconAbilitySpottedVehicles.onSMReconAbilitySpottedVehicles (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.OnSMReconAbilitySpottedVehicles — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.OnSMReconAbilitySpottedVehicles.onStartScript (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.OnSMReconAbilitySpottedVehicles — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.OnSMReconAbilitySpottedVehicles — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.PlayerEventMeta — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.PlayerEventMeta.blockIcon (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.PlayerEventMeta — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.SMAwarenessStateEnum — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.SMAwarenessStateEnum.slotType (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.SMAwarenessStateEnum — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.SMAwarenessStateEnum.vs_aspects (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.SMAwarenessStateEnum — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.SMAwarenessStateEnum.vs_enum (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.SMAwarenessStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.TunableEventBlock — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.TunableEventBlock._isReady (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.TunableEventBlock — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.TunableEventBlock._push (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.TunableEventBlock — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.TunableEventBlock.eventProcessor (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.TunableEventBlock — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.TunableEventBlock.validate (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.TunableEventBlock — INHERITS → visual_script.block.Block (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.TunablePlayerVehicleEventBlock — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.TunablePlayerVehicleEventBlock.blockAspects (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.TunablePlayerVehicleEventBlock — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.TunablePlayerVehicleEventBlock.onFinishScript (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.TunablePlayerVehicleEventBlock — DECLARES_METHOD → story_mode.visual_script.vehicle_blocks.TunablePlayerVehicleEventBlock.onStartScript (Runtime class dictionary)
- story_mode.visual_script.vehicle_blocks.TunablePlayerVehicleEventBlock — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks.TunablePlayerVehicleEventBlock — INHERITS → visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- story_mode.visual_script.vehicle_blocks — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:26Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 45 relationships.
