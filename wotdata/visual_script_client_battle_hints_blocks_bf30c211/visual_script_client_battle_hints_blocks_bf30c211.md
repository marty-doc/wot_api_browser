# visual_script_client.battle_hints_blocks runtime API

- Module: visual_script_client.battle_hints_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:07Z
- Symbols: 91
- Resources: 0

## Runtime symbols

### visual_script_client.battle_hints_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ASPECT", 
    "BaseHintAction", 
    "BaseSelectHint", 
    "Block", 
    "CanShowHint", 
    "HideHint", 
    "HintActionParamsMixin", 
    "HintsMeta", 
    "IBattleSessionProvider", 
    "ReceiverMixin", 
    "RemoveHint", 
    "SLOT_TYPE", 
    "SelectHint", 
    "ShowHint", 
    "absolute_import", 
    "battleHintsModelsMgr", 
    "dependency", 
    "dependencyImporter", 
    "errorVScript", 
    "typing"
  ]
}

### visual_script_client.battle_hints_blocks.ASPECT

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

### visual_script_client.battle_hints_blocks.BaseHintAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_doAction", 
    "_execute", 
    "_getReceivers"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.battle_hints_common.HintsMeta"
  ]
}

### visual_script_client.battle_hints_blocks.BaseHintAction._doAction

- Kind: method
- Signature: (self, controller, hintId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseHintAction", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "controller", 
      "hintId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/battle_hints_common.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.BaseHintAction._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseHintAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/battle_hints_common.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.BaseHintAction._getReceivers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseHintAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/battle_hints_common.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.BaseSelectHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getModelsManager", 
    "blockAspects", 
    "captionText", 
    "initParams", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.battle_hints_common.HintsMeta"
  ]
}

### visual_script_client.battle_hints_blocks.BaseSelectHint._getModelsManager

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseSelectHint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initialize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/visual_script/battle_hints_common.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.BaseSelectHint.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseSelectHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/battle_hints_common.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.BaseSelectHint.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseSelectHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/battle_hints_common.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.BaseSelectHint.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseSelectHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/battle_hints_common.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.BaseSelectHint.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseSelectHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/battle_hints_common.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.Block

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

### visual_script_client.battle_hints_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.Block", 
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

### visual_script_client.battle_hints_blocks.CanShowHint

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
    "visual_script.battle_hints_common.HintsMeta"
  ]
}

### visual_script_client.battle_hints_blocks.CanShowHint._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.CanShowHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hints_blocks.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.CanShowHint.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.CanShowHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hints_blocks.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.HideHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_doAction"
  ], 
  "bases": [
    "visual_script_client.battle_hints_blocks.ReceiverMixin", 
    "visual_script.battle_hints_common.BaseHintAction"
  ]
}

### visual_script_client.battle_hints_blocks.HideHint._doAction

- Kind: method
- Signature: (self, controller, hintId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.HideHint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "controller", 
      "hintId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hints_blocks.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.HintActionParamsMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "RESERVED", 
    "_getParams", 
    "_prepareParams", 
    "initParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.battle_hints_blocks.HintActionParamsMixin._getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.HintActionParamsMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/battle_hints_common.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.HintActionParamsMixin._prepareParams

- Kind: method
- Signature: (self, paramsString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.HintActionParamsMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramsString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/battle_hints_common.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.HintActionParamsMixin.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.HintActionParamsMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/battle_hints_common.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.HintsMeta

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

### visual_script_client.battle_hints_blocks.HintsMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.HintsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/battle_hints_common.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.HintsMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.HintsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/battle_hints_common.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.HintsMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.HintsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/battle_hints_common.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.ReceiverMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getReceivers", 
    "blockAspects"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.battle_hints_blocks.ReceiverMixin._getReceivers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.ReceiverMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hints_blocks.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.ReceiverMixin.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.ReceiverMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hints_blocks.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.RemoveHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_doAction"
  ], 
  "bases": [
    "visual_script_client.battle_hints_blocks.ReceiverMixin", 
    "visual_script.battle_hints_common.BaseHintAction"
  ]
}

### visual_script_client.battle_hints_blocks.RemoveHint._doAction

- Kind: method
- Signature: (self, controller, hintId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.RemoveHint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "controller", 
      "hintId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hints_blocks.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.SLOT_TYPE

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

### visual_script_client.battle_hints_blocks.SelectHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getModelsManager", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.battle_hints_common.BaseSelectHint"
  ]
}

### visual_script_client.battle_hints_blocks.SelectHint._getModelsManager

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.SelectHint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "initialize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/visual_script_client/battle_hints_blocks.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.SelectHint.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.SelectHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hints_blocks.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.ShowHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "RESERVED", 
    "_doAction"
  ], 
  "bases": [
    "visual_script_client.battle_hints_blocks.ReceiverMixin", 
    "visual_script.battle_hints_common.HintActionParamsMixin", 
    "visual_script.battle_hints_common.BaseHintAction"
  ]
}

### visual_script_client.battle_hints_blocks.ShowHint._doAction

- Kind: method
- Signature: (self, controller, hintId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hints_blocks.ShowHint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "controller", 
      "hintId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hints_blocks.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hints_blocks.dependencyImporter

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

### visual_script_client.battle_hints_blocks.errorVScript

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

- visual_script_client.battle_hints_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.BaseHintAction — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseHintAction._doAction (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseHintAction — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseHintAction._execute (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseHintAction — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseHintAction._getReceivers (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseHintAction — INHERITS → visual_script.battle_hints_common.HintsMeta (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.BaseHintAction — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.BaseSelectHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseSelectHint._getModelsManager (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseSelectHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseSelectHint.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseSelectHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseSelectHint.captionText (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseSelectHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseSelectHint.initParams (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseSelectHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.BaseSelectHint.validate (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseSelectHint — INHERITS → visual_script.battle_hints_common.HintsMeta (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.BaseSelectHint — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — DECLARES_METHOD → visual_script_client.battle_hints_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.CanShowHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.CanShowHint._execute (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.CanShowHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.CanShowHint.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.CanShowHint — INHERITS → visual_script.battle_hints_common.HintsMeta (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.CanShowHint — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.HideHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.HideHint._doAction (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HideHint — INHERITS → visual_script.battle_hints_common.BaseHintAction (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.HideHint — INHERITS → visual_script_client.battle_hints_blocks.ReceiverMixin (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.HintActionParamsMixin — DECLARES_METHOD → visual_script_client.battle_hints_blocks.HintActionParamsMixin._getParams (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintActionParamsMixin — DECLARES_METHOD → visual_script_client.battle_hints_blocks.HintActionParamsMixin._prepareParams (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintActionParamsMixin — DECLARES_METHOD → visual_script_client.battle_hints_blocks.HintActionParamsMixin.initParams (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintActionParamsMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.HintsMeta — DECLARES_METHOD → visual_script_client.battle_hints_blocks.HintsMeta.blockCategory (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintsMeta — DECLARES_METHOD → visual_script_client.battle_hints_blocks.HintsMeta.blockColor (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintsMeta — DECLARES_METHOD → visual_script_client.battle_hints_blocks.HintsMeta.blockIcon (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintsMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.exit (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.getCtx (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.start (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.stop (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hints_blocks.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hints_blocks.IBattleSessionProvider.battleCache (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hints_blocks.IBattleSessionProvider.dynamic (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hints_blocks.IBattleSessionProvider.invitations (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hints_blocks.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hints_blocks.IBattleSessionProvider.shared (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.ReceiverMixin — DECLARES_METHOD → visual_script_client.battle_hints_blocks.ReceiverMixin._getReceivers (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.ReceiverMixin — DECLARES_METHOD → visual_script_client.battle_hints_blocks.ReceiverMixin.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.ReceiverMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.RemoveHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.RemoveHint._doAction (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.RemoveHint — INHERITS → visual_script.battle_hints_common.BaseHintAction (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.RemoveHint — INHERITS → visual_script_client.battle_hints_blocks.ReceiverMixin (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.SelectHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.SelectHint._getModelsManager (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.SelectHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.SelectHint.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.SelectHint — INHERITS → visual_script.battle_hints_common.BaseSelectHint (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.ShowHint — DECLARES_METHOD → visual_script_client.battle_hints_blocks.ShowHint._doAction (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.ShowHint — INHERITS → visual_script.battle_hints_common.BaseHintAction (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.ShowHint — INHERITS → visual_script.battle_hints_common.HintActionParamsMixin (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.ShowHint — INHERITS → visual_script_client.battle_hints_blocks.ReceiverMixin (Runtime class __bases__)
- visual_script_client.battle_hints_blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)
- visual_script_client.battle_hints_blocks — IMPORTS → hints.battle.manager (Runtime module namespace reference)
- visual_script_client.battle_hints_blocks — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:07Z | runtime_introspection | Read-only REPL inventory: 91 symbols and 98 relationships.
