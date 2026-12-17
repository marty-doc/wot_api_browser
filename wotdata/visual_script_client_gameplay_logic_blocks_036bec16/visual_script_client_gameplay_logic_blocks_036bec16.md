# visual_script_client.gameplay_logic_blocks runtime API

- Module: visual_script_client.gameplay_logic_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:11Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### visual_script_client.gameplay_logic_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "GSMState", 
    "GameplayLogicMeta", 
    "GameplayStateID", 
    "GameplayStateIDEnum", 
    "IGameplayLogic", 
    "InitParam", 
    "Meta", 
    "OnPrebattleHighlights", 
    "SLOT_TYPE", 
    "VScriptEnum", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "dependencyImporter", 
    "events", 
    "getmembers", 
    "logging", 
    "shared", 
    "state_machine", 
    "typing"
  ]
}

### visual_script_client.gameplay_logic_blocks.ASPECT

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

### visual_script_client.gameplay_logic_blocks.Block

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

### visual_script_client.gameplay_logic_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block", 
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

### visual_script_client.gameplay_logic_blocks.GSMState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_GSMState__gameplayLogic", 
    "captionText", 
    "initParams", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.gameplay_logic_blocks.GameplayLogicMeta", 
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### visual_script_client.gameplay_logic_blocks.GSMState.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GSMState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GSMState.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GSMState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GSMState.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GSMState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GSMState.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GSMState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GSMState.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GSMState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GSMState.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GSMState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GSMState.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GSMState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GameplayLogicMeta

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

### visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayLogicMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayLogicMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayLogicMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayLogicMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GameplayStateID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ACCOUNT", 
    "ACCOUNT_ENTERING", 
    "ACCOUNT_EXITING", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ENTERING", 
    "AVATAR_EXITING", 
    "AVATAR_SHOW_GUI", 
    "BATTLE", 
    "BATTLE_REPLAY", 
    "BATTLE_REPLAY_FINISHED", 
    "BATTLE_REPLAY_LOADING", 
    "BATTLE_REPLAY_NEXT", 
    "BATTLE_REPLAY_PLAYING", 
    "BATTLE_REPLAY_REWIND", 
    "BATTLE_REPLAY_STARTING", 
    "BATTLE_REPLAY_VERSION_DIFFERS", 
    "LOGIN", 
    "OFFLINE", 
    "ONLINE", 
    "PREBATTLE", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_LOADING", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING", 
    "SYNCHRONIZATION", 
    "WAITING_MAIN_LOOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "indexToName", 
    "nameToIndex", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.indexToName

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.nameToIndex

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameplayStateIDs", 
      "observerLifetimeObj", 
      "enterFn", 
      "exitFn"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.InitParam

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

### visual_script_client.gameplay_logic_blocks.Meta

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

### visual_script_client.gameplay_logic_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta", 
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

### visual_script_client.gameplay_logic_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta", 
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

### visual_script_client.gameplay_logic_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta", 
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

### visual_script_client.gameplay_logic_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta", 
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

### visual_script_client.gameplay_logic_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta", 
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

### visual_script_client.gameplay_logic_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta", 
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

### visual_script_client.gameplay_logic_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta", 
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

### visual_script_client.gameplay_logic_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta", 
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

### visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnPrebattleHighlights__onAnimationEnded", 
    "_OnPrebattleHighlights__onAnimationStarted", 
    "_OnPrebattleHighlights__subscribe", 
    "_OnPrebattleHighlights__unsubscribe", 
    "onFinishScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.gameplay_logic_blocks.GameplayLogicMeta"
  ]
}

### visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__onAnimationEnded

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__onAnimationStarted

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/gameplay_logic_blocks.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.gameplay_logic_blocks.SLOT_TYPE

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

### visual_script_client.gameplay_logic_blocks.VScriptEnum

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

### visual_script_client.gameplay_logic_blocks.VScriptEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.VScriptEnum", 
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

### visual_script_client.gameplay_logic_blocks.VScriptEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.VScriptEnum", 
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

### visual_script_client.gameplay_logic_blocks.VScriptEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.VScriptEnum", 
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

### visual_script_client.gameplay_logic_blocks.VScriptEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.VScriptEnum", 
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

### visual_script_client.gameplay_logic_blocks.VScriptEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.gameplay_logic_blocks.VScriptEnum", 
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

### visual_script_client.gameplay_logic_blocks._logger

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

### visual_script_client.gameplay_logic_blocks.dependencyImporter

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

### visual_script_client.gameplay_logic_blocks.getmembers

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "object", 
      "predicate"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 246, 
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

- visual_script_client.gameplay_logic_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.GSMState — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GSMState.captionText (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GSMState — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GSMState.initParams (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GSMState — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GSMState.isObservingState (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GSMState — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GSMState.onEnterState (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GSMState — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GSMState.onExitState (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GSMState — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GSMState.onFinishScript (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GSMState — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GSMState.onStartScript (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GSMState — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.GSMState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.GSMState — INHERITS → visual_script_client.gameplay_logic_blocks.GameplayLogicMeta (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.GameplayLogicMeta — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockAspects (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayLogicMeta — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockCategory (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayLogicMeta — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockColor (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayLogicMeta — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockIcon (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayLogicMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.indexToName (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.nameToIndex (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.vs_enum (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.vs_name (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.GameplayStateID — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.IGameplayLogic.addStateObserver (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.IGameplayLogic.postStateEvent (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.IGameplayLogic.quitFromGame (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.IGameplayLogic.start (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.IGameplayLogic.stop (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.IGameplayLogic.tick (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.Meta — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Meta — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Meta — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Meta — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Meta — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Meta — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Meta — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Meta — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__onAnimationEnded (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__onAnimationStarted (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__subscribe (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__unsubscribe (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights.onFinishScript (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights — INHERITS → visual_script_client.gameplay_logic_blocks.GameplayLogicMeta (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.VScriptEnum.slotType (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.gameplay_logic_blocks.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.VScriptEnum — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- visual_script_client.gameplay_logic_blocks — IMPORTS → frameworks_common.state_machine (Runtime module namespace reference)
- visual_script_client.gameplay_logic_blocks — IMPORTS → gui.shared (Runtime module namespace reference)
- visual_script_client.gameplay_logic_blocks — IMPORTS → gui.shared.events (Runtime module namespace reference)
- visual_script_client.gameplay_logic_blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)
- visual_script_client.gameplay_logic_blocks — IMPORTS → logging (Runtime module namespace reference)
- visual_script_client.gameplay_logic_blocks — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:11Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 88 relationships.
