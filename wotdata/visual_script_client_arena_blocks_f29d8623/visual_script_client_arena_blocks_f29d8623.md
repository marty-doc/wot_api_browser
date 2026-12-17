# visual_script_client.arena_blocks runtime API

- Module: visual_script_client.arena_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:07Z
- Symbols: 128
- Resources: 0

## Runtime symbols

### visual_script_client.arena_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "ARENA_PERIOD_NAMES", 
    "ASPECT", 
    "ArenaMeta", 
    "ArenaPeriod", 
    "ArenaPeriodStartEvent", 
    "BigWorld", 
    "Block", 
    "ClientArena", 
    "CollideSegment", 
    "CollisionFlags", 
    "GetActiveControlPoints", 
    "GetArenaBorders", 
    "GetControlPoint", 
    "GetControlPointPosition", 
    "GetDataFromStorage", 
    "GetDataFromStorageBase", 
    "GetUDOByName", 
    "GetUDOByNameBase", 
    "GetVehicles", 
    "IS_VS_EDITOR", 
    "InitParam", 
    "List", 
    "Math", 
    "OnBattleRoundFinished", 
    "OnCaptureControlPoint", 
    "SLOT_TYPE", 
    "SetEnvironment", 
    "TEAMS_IN_ARENA", 
    "TunableEventBlock", 
    "absolute_import", 
    "arrayOf", 
    "battle_session", 
    "clientArena", 
    "dependency", 
    "dependencyImporter", 
    "errorVScript", 
    "g_cache", 
    "g_playerEvents", 
    "helpers", 
    "lmap", 
    "weakref"
  ]
}

### visual_script_client.arena_blocks.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### visual_script_client.arena_blocks.ASPECT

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

### visual_script_client.arena_blocks.ArenaMeta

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

### visual_script_client.arena_blocks.ArenaMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaMeta", 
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

### visual_script_client.arena_blocks.ArenaMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaMeta", 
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

### visual_script_client.arena_blocks.ArenaMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaMeta", 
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

### visual_script_client.arena_blocks.ArenaPeriod

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "PlayerArenaDummy", 
    "_arena", 
    "_execIsStart", 
    "_execTimeFromStart", 
    "_execTimeToEnd", 
    "blockAspects", 
    "blockIcon", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### visual_script_client.arena_blocks.ArenaPeriod._arena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod"
}

### visual_script_client.arena_blocks.ArenaPeriod._execIsStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriod._execTimeFromStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriod._execTimeToEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriod.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriod.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriod.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriod.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriod", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriodStartEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ArenaPeriodStartEvent__onPeriodChange", 
    "_ArenaPeriodStartEvent__subscribe", 
    "_ArenaPeriodStartEvent__unsubscribe", 
    "_arena", 
    "_execTimeToEnd", 
    "blockAspects", 
    "blockIcon", 
    "captionText", 
    "initParams", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### visual_script_client.arena_blocks.ArenaPeriodStartEvent._ArenaPeriodStartEvent__onPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "period", 
      "periodEndTime", 
      "periodLength"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriodStartEvent._ArenaPeriodStartEvent__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriodStartEvent._ArenaPeriodStartEvent__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriodStartEvent._arena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent"
}

### visual_script_client.arena_blocks.ArenaPeriodStartEvent._execTimeToEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriodStartEvent.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriodStartEvent.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriodStartEvent.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriodStartEvent.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriodStartEvent.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ArenaPeriodStartEvent.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ArenaPeriodStartEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.Block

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

### visual_script_client.arena_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.Block", 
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

### visual_script_client.arena_blocks.ClientArena

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_execArena", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### visual_script_client.arena_blocks.ClientArena._execArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ClientArena", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.ClientArena.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.ClientArena", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.CollideSegment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_collide", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### visual_script_client.arena_blocks.CollideSegment._collide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.CollideSegment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.CollideSegment.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.CollideSegment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.CollisionFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "TRIANGLE_BLENDED", 
    "TRIANGLE_CAMERANOCOLLIDE", 
    "TRIANGLE_COLLISIONFLAG_MASK", 
    "TRIANGLE_DOUBLESIDED", 
    "TRIANGLE_MATERIALKIND_MASK", 
    "TRIANGLE_MATERIALKIND_SHIFT", 
    "TRIANGLE_NOCOLLIDE", 
    "TRIANGLE_NOT_IN_BSP", 
    "TRIANGLE_PROJECTILENOCOLLIDE", 
    "TRIANGLE_TERRAIN", 
    "TRIANGLE_TRANSPARENT", 
    "TRIANGLE_WATER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.arena_blocks.GetActiveControlPoints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "TeamBase", 
    "_CACHE", 
    "_execValue", 
    "blockAspects", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### visual_script_client.arena_blocks.GetActiveControlPoints._execValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetActiveControlPoints", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetActiveControlPoints.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetActiveControlPoints", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetActiveControlPoints.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetActiveControlPoints", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetArenaBorders

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_arena", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### visual_script_client.arena_blocks.GetArenaBorders._arena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.arena_blocks.GetArenaBorders"
}

### visual_script_client.arena_blocks.GetArenaBorders.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetArenaBorders", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetControlPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "TeamBase", 
    "_CACHE", 
    "_execValue", 
    "blockAspects", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### visual_script_client.arena_blocks.GetControlPoint._execValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetControlPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetControlPoint.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetControlPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetControlPoint.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetControlPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetControlPointPosition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DELTA_Y", 
    "_execValue", 
    "blockAspects", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### visual_script_client.arena_blocks.GetControlPointPosition._execValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetControlPointPosition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetControlPointPosition.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetControlPointPosition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetControlPointPosition.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetControlPointPosition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetDataFromStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_exec", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.arena_blocks.GetDataFromStorageBase"
  ]
}

### visual_script_client.arena_blocks.GetDataFromStorage._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetDataFromStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetDataFromStorage.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetDataFromStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetDataFromStorageBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_exec", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### visual_script_client.arena_blocks.GetDataFromStorageBase._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetDataFromStorageBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/arena_blocks.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetDataFromStorageBase.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetDataFromStorageBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/arena_blocks.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetUDOByName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_UDOTypes", 
    "_getUDOsOfType", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.arena_blocks.GetUDOByNameBase"
  ]
}

### visual_script_client.arena_blocks.GetUDOByName._getUDOsOfType

- Kind: method
- Signature: (self, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByName", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetUDOByName.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByName", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetUDOByNameBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_UDOTypes", 
    "_allValidUDOs", 
    "_getAll", 
    "_getFirst", 
    "_getUDOsOfType", 
    "blockIcon", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### visual_script_client.arena_blocks.GetUDOByNameBase._allValidUDOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByNameBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/arena_blocks.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetUDOByNameBase._getAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByNameBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/arena_blocks.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetUDOByNameBase._getFirst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByNameBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/arena_blocks.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetUDOByNameBase._getUDOsOfType

- Kind: method
- Signature: (self, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByNameBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/arena_blocks.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetUDOByNameBase.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByNameBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/arena_blocks.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetUDOByNameBase.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByNameBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/arena_blocks.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetUDOByNameBase.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetUDOByNameBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/arena_blocks.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetVehicles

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
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### visual_script_client.arena_blocks.GetVehicles._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetVehicles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetVehicles.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetVehicles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.GetVehicles.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.GetVehicles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.IS_VS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script_client.arena_blocks.InitParam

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

### visual_script_client.arena_blocks.List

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

### visual_script_client.arena_blocks.OnBattleRoundFinished

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onRoundFinished", 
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

### visual_script_client.arena_blocks.OnBattleRoundFinished._onRoundFinished

- Kind: method
- Signature: (self, winnerTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnBattleRoundFinished", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "winnerTeam", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.OnBattleRoundFinished.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnBattleRoundFinished", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.OnBattleRoundFinished.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnBattleRoundFinished", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.OnBattleRoundFinished.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnBattleRoundFinished", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.OnBattleRoundFinished.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnBattleRoundFinished", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.OnCaptureControlPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callCompleted", 
    "_callStarted", 
    "_callStopped", 
    "_callUpdated", 
    "_capturingInfoUpdate", 
    "_getInvadersCount", 
    "_getPoints", 
    "_isCurrControlPoint", 
    "_onCaptured", 
    "arena", 
    "blockAspects", 
    "blockIcon", 
    "onFinishScript", 
    "onStartScript", 
    "validate"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### visual_script_client.arena_blocks.OnCaptureControlPoint._callCompleted

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint", 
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

### visual_script_client.arena_blocks.OnCaptureControlPoint._callStarted

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint", 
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

### visual_script_client.arena_blocks.OnCaptureControlPoint._callStopped

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint", 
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

### visual_script_client.arena_blocks.OnCaptureControlPoint._callUpdated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint", 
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

### visual_script_client.arena_blocks.OnCaptureControlPoint._capturingInfoUpdate

- Kind: method
- Signature: (self, team, baseID, lastData, currData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "team", 
      "baseID", 
      "lastData", 
      "currData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.OnCaptureControlPoint._getInvadersCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.OnCaptureControlPoint._getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.OnCaptureControlPoint._isCurrControlPoint

- Kind: method
- Signature: (self, baseID, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "baseID", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.OnCaptureControlPoint._onCaptured

- Kind: method
- Signature: (self, team, baseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "baseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.OnCaptureControlPoint.arena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint"
}

### visual_script_client.arena_blocks.OnCaptureControlPoint.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.OnCaptureControlPoint.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.OnCaptureControlPoint.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.OnCaptureControlPoint.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.OnCaptureControlPoint.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.OnCaptureControlPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.SLOT_TYPE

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

### visual_script_client.arena_blocks.SetEnvironment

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

### visual_script_client.arena_blocks.SetEnvironment._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.SetEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.SetEnvironment.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.SetEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/arena_blocks.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.arena_blocks.TEAMS_IN_ARENA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ANY_TEAM", 
    "MAX_TEAMS", 
    "MIN_TEAMS"
  ], 
  "bases": []
}

### visual_script_client.arena_blocks.TunableEventBlock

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

### visual_script_client.arena_blocks.TunableEventBlock._isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.TunableEventBlock", 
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

### visual_script_client.arena_blocks.TunableEventBlock._push

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.TunableEventBlock", 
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

### visual_script_client.arena_blocks.TunableEventBlock.eventProcessor

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.TunableEventBlock", 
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

### visual_script_client.arena_blocks.TunableEventBlock.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.arena_blocks.TunableEventBlock", 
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

### visual_script_client.arena_blocks.arrayOf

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

### visual_script_client.arena_blocks.dependencyImporter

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

### visual_script_client.arena_blocks.errorVScript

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

### visual_script_client.arena_blocks.g_playerEvents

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

### visual_script_client.arena_blocks.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script_client.arena_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.arena_blocks.ArenaMeta — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaMeta.blockCategory (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaMeta — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaMeta.blockColor (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaMeta — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaMeta.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriodStartEvent._ArenaPeriodStartEvent__onPeriodChange (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriodStartEvent._ArenaPeriodStartEvent__subscribe (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriodStartEvent._ArenaPeriodStartEvent__unsubscribe (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriodStartEvent._execTimeToEnd (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriodStartEvent.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriodStartEvent.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriodStartEvent.captionText (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriodStartEvent.initParams (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriodStartEvent.onFinishScript (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriodStartEvent.onStartScript (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent — DECLARES_PROPERTY → visual_script_client.arena_blocks.ArenaPeriodStartEvent._arena (Runtime property descriptor)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.ArenaPeriodStartEvent — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.ArenaPeriod — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriod._execIsStart (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriod — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriod._execTimeFromStart (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriod — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriod._execTimeToEnd (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriod — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriod.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriod — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriod.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriod — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriod.captionText (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriod — DECLARES_METHOD → visual_script_client.arena_blocks.ArenaPeriod.initParams (Runtime class dictionary)
- visual_script_client.arena_blocks.ArenaPeriod — DECLARES_PROPERTY → visual_script_client.arena_blocks.ArenaPeriod._arena (Runtime property descriptor)
- visual_script_client.arena_blocks.ArenaPeriod — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.ArenaPeriod — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — DECLARES_METHOD → visual_script_client.arena_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.arena_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.arena_blocks.ClientArena — DECLARES_METHOD → visual_script_client.arena_blocks.ClientArena._execArena (Runtime class dictionary)
- visual_script_client.arena_blocks.ClientArena — DECLARES_METHOD → visual_script_client.arena_blocks.ClientArena.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.ClientArena — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.ClientArena — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.CollideSegment — DECLARES_METHOD → visual_script_client.arena_blocks.CollideSegment._collide (Runtime class dictionary)
- visual_script_client.arena_blocks.CollideSegment — DECLARES_METHOD → visual_script_client.arena_blocks.CollideSegment.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.CollideSegment — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.CollideSegment — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.CollisionFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.arena_blocks.GetActiveControlPoints — DECLARES_METHOD → visual_script_client.arena_blocks.GetActiveControlPoints._execValue (Runtime class dictionary)
- visual_script_client.arena_blocks.GetActiveControlPoints — DECLARES_METHOD → visual_script_client.arena_blocks.GetActiveControlPoints.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.GetActiveControlPoints — DECLARES_METHOD → visual_script_client.arena_blocks.GetActiveControlPoints.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.GetActiveControlPoints — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.GetActiveControlPoints — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.GetArenaBorders — DECLARES_METHOD → visual_script_client.arena_blocks.GetArenaBorders.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.GetArenaBorders — DECLARES_PROPERTY → visual_script_client.arena_blocks.GetArenaBorders._arena (Runtime property descriptor)
- visual_script_client.arena_blocks.GetArenaBorders — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.GetArenaBorders — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.GetControlPointPosition — DECLARES_METHOD → visual_script_client.arena_blocks.GetControlPointPosition._execValue (Runtime class dictionary)
- visual_script_client.arena_blocks.GetControlPointPosition — DECLARES_METHOD → visual_script_client.arena_blocks.GetControlPointPosition.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.GetControlPointPosition — DECLARES_METHOD → visual_script_client.arena_blocks.GetControlPointPosition.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.GetControlPointPosition — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.GetControlPointPosition — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.GetControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.GetControlPoint._execValue (Runtime class dictionary)
- visual_script_client.arena_blocks.GetControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.GetControlPoint.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.GetControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.GetControlPoint.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.GetControlPoint — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.GetControlPoint — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.GetDataFromStorageBase — DECLARES_METHOD → visual_script_client.arena_blocks.GetDataFromStorageBase._exec (Runtime class dictionary)
- visual_script_client.arena_blocks.GetDataFromStorageBase — DECLARES_METHOD → visual_script_client.arena_blocks.GetDataFromStorageBase.initParams (Runtime class dictionary)
- visual_script_client.arena_blocks.GetDataFromStorageBase — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.GetDataFromStorageBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.GetDataFromStorage — DECLARES_METHOD → visual_script_client.arena_blocks.GetDataFromStorage._exec (Runtime class dictionary)
- visual_script_client.arena_blocks.GetDataFromStorage — DECLARES_METHOD → visual_script_client.arena_blocks.GetDataFromStorage.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.GetDataFromStorage — INHERITS → visual_script.arena_blocks.GetDataFromStorageBase (Runtime class __bases__)
- visual_script_client.arena_blocks.GetUDOByNameBase — DECLARES_METHOD → visual_script_client.arena_blocks.GetUDOByNameBase._allValidUDOs (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByNameBase — DECLARES_METHOD → visual_script_client.arena_blocks.GetUDOByNameBase._getAll (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByNameBase — DECLARES_METHOD → visual_script_client.arena_blocks.GetUDOByNameBase._getFirst (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByNameBase — DECLARES_METHOD → visual_script_client.arena_blocks.GetUDOByNameBase._getUDOsOfType (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByNameBase — DECLARES_METHOD → visual_script_client.arena_blocks.GetUDOByNameBase.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByNameBase — DECLARES_METHOD → visual_script_client.arena_blocks.GetUDOByNameBase.captionText (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByNameBase — DECLARES_METHOD → visual_script_client.arena_blocks.GetUDOByNameBase.initParams (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByNameBase — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.GetUDOByNameBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.GetUDOByName — DECLARES_METHOD → visual_script_client.arena_blocks.GetUDOByName._getUDOsOfType (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByName — DECLARES_METHOD → visual_script_client.arena_blocks.GetUDOByName.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.GetUDOByName — INHERITS → visual_script.arena_blocks.GetUDOByNameBase (Runtime class __bases__)
- visual_script_client.arena_blocks.GetVehicles — DECLARES_METHOD → visual_script_client.arena_blocks.GetVehicles._execute (Runtime class dictionary)
- visual_script_client.arena_blocks.GetVehicles — DECLARES_METHOD → visual_script_client.arena_blocks.GetVehicles.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.GetVehicles — DECLARES_METHOD → visual_script_client.arena_blocks.GetVehicles.validate (Runtime class dictionary)
- visual_script_client.arena_blocks.GetVehicles — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.GetVehicles — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.arena_blocks.List — INHERITS → __builtin__.list (Runtime class __bases__)
- visual_script_client.arena_blocks.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- visual_script_client.arena_blocks.OnBattleRoundFinished — DECLARES_METHOD → visual_script_client.arena_blocks.OnBattleRoundFinished._onRoundFinished (Runtime class dictionary)
- visual_script_client.arena_blocks.OnBattleRoundFinished — DECLARES_METHOD → visual_script_client.arena_blocks.OnBattleRoundFinished.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.OnBattleRoundFinished — DECLARES_METHOD → visual_script_client.arena_blocks.OnBattleRoundFinished.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.OnBattleRoundFinished — DECLARES_METHOD → visual_script_client.arena_blocks.OnBattleRoundFinished.onFinishScript (Runtime class dictionary)
- visual_script_client.arena_blocks.OnBattleRoundFinished — DECLARES_METHOD → visual_script_client.arena_blocks.OnBattleRoundFinished.onStartScript (Runtime class dictionary)
- visual_script_client.arena_blocks.OnBattleRoundFinished — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.OnBattleRoundFinished — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.OnCaptureControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.OnCaptureControlPoint._callCompleted (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.OnCaptureControlPoint._callStarted (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.OnCaptureControlPoint._callStopped (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.OnCaptureControlPoint._callUpdated (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.OnCaptureControlPoint._capturingInfoUpdate (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.OnCaptureControlPoint._getInvadersCount (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.OnCaptureControlPoint._getPoints (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.OnCaptureControlPoint._isCurrControlPoint (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.OnCaptureControlPoint._onCaptured (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.OnCaptureControlPoint.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.OnCaptureControlPoint.blockIcon (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.OnCaptureControlPoint.onFinishScript (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.OnCaptureControlPoint.onStartScript (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint — DECLARES_METHOD → visual_script_client.arena_blocks.OnCaptureControlPoint.validate (Runtime class dictionary)
- visual_script_client.arena_blocks.OnCaptureControlPoint — DECLARES_PROPERTY → visual_script_client.arena_blocks.OnCaptureControlPoint.arena (Runtime property descriptor)
- visual_script_client.arena_blocks.OnCaptureControlPoint — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.OnCaptureControlPoint — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.arena_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.arena_blocks.SetEnvironment — DECLARES_METHOD → visual_script_client.arena_blocks.SetEnvironment._execute (Runtime class dictionary)
- visual_script_client.arena_blocks.SetEnvironment — DECLARES_METHOD → visual_script_client.arena_blocks.SetEnvironment.blockAspects (Runtime class dictionary)
- visual_script_client.arena_blocks.SetEnvironment — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.arena_blocks.SetEnvironment — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.arena_blocks.TunableEventBlock._isReady (Runtime class dictionary)
- visual_script_client.arena_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.arena_blocks.TunableEventBlock._push (Runtime class dictionary)
- visual_script_client.arena_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.arena_blocks.TunableEventBlock.eventProcessor (Runtime class dictionary)
- visual_script_client.arena_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.arena_blocks.TunableEventBlock.validate (Runtime class dictionary)
- visual_script_client.arena_blocks.TunableEventBlock — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.arena_blocks — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- visual_script_client.arena_blocks — IMPORTS → BigWorld (Runtime module namespace reference)
- visual_script_client.arena_blocks — IMPORTS → ClientArena (Runtime module namespace reference)
- visual_script_client.arena_blocks — IMPORTS → Math (Runtime module namespace reference)
- visual_script_client.arena_blocks — IMPORTS → helpers (Runtime module namespace reference)
- visual_script_client.arena_blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)
- visual_script_client.arena_blocks — IMPORTS → skeletons.gui.battle_session (Runtime module namespace reference)
- visual_script_client.arena_blocks — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:07Z | runtime_introspection | Read-only REPL inventory: 128 symbols and 142 relationships.
