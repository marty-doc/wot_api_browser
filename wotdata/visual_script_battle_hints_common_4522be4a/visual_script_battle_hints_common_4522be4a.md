# visual_script.battle_hints_common runtime API

- Module: visual_script.battle_hints_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:59Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### visual_script.battle_hints_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ASPECT", 
    "BLOCK_ALL_HINTS_SCOPE_FILTER", 
    "BaseHintAction", 
    "BaseSelectHint", 
    "Block", 
    "EDITOR_TYPE", 
    "HintActionParamsMixin", 
    "HintsMeta", 
    "InitParam", 
    "Meta", 
    "SLOT_TYPE", 
    "_getHintsChoices", 
    "absolute_import", 
    "errorVScript", 
    "typing"
  ]
}

### visual_script.battle_hints_common.ASPECT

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

### visual_script.battle_hints_common.BLOCK_ALL_HINTS_SCOPE_FILTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### visual_script.battle_hints_common.BaseHintAction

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

### visual_script.battle_hints_common.BaseHintAction._doAction

- Kind: method
- Signature: (self, controller, hintId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.BaseHintAction", 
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

### visual_script.battle_hints_common.BaseHintAction._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.BaseHintAction", 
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

### visual_script.battle_hints_common.BaseHintAction._getReceivers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.BaseHintAction", 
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

### visual_script.battle_hints_common.BaseSelectHint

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

### visual_script.battle_hints_common.BaseSelectHint._getModelsManager

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.BaseSelectHint", 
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

### visual_script.battle_hints_common.BaseSelectHint.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.BaseSelectHint", 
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

### visual_script.battle_hints_common.BaseSelectHint.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.BaseSelectHint", 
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

### visual_script.battle_hints_common.BaseSelectHint.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.BaseSelectHint", 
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

### visual_script.battle_hints_common.BaseSelectHint.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.BaseSelectHint", 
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

### visual_script.battle_hints_common.Block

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

### visual_script.battle_hints_common.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Block", 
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

### visual_script.battle_hints_common.EDITOR_TYPE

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

### visual_script.battle_hints_common.HintActionParamsMixin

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

### visual_script.battle_hints_common.HintActionParamsMixin._getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.HintActionParamsMixin", 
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

### visual_script.battle_hints_common.HintActionParamsMixin._prepareParams

- Kind: method
- Signature: (self, paramsString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.HintActionParamsMixin", 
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

### visual_script.battle_hints_common.HintActionParamsMixin.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.HintActionParamsMixin", 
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

### visual_script.battle_hints_common.HintsMeta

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

### visual_script.battle_hints_common.HintsMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.HintsMeta", 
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

### visual_script.battle_hints_common.HintsMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.HintsMeta", 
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

### visual_script.battle_hints_common.HintsMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.HintsMeta", 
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

### visual_script.battle_hints_common.InitParam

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

### visual_script.battle_hints_common.Meta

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

### visual_script.battle_hints_common.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Meta", 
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

### visual_script.battle_hints_common.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Meta", 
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

### visual_script.battle_hints_common.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Meta", 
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

### visual_script.battle_hints_common.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Meta", 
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

### visual_script.battle_hints_common.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Meta", 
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

### visual_script.battle_hints_common.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Meta", 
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

### visual_script.battle_hints_common.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Meta", 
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

### visual_script.battle_hints_common.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.battle_hints_common.Meta", 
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

### visual_script.battle_hints_common.SLOT_TYPE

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

### visual_script.battle_hints_common._getHintsChoices

- Kind: function
- Signature: (modelsMgr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "modelsMgr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/battle_hints_common.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.battle_hints_common.errorVScript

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

- visual_script.battle_hints_common.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.battle_hints_common.BaseHintAction — DECLARES_METHOD → visual_script.battle_hints_common.BaseHintAction._doAction (Runtime class dictionary)
- visual_script.battle_hints_common.BaseHintAction — DECLARES_METHOD → visual_script.battle_hints_common.BaseHintAction._execute (Runtime class dictionary)
- visual_script.battle_hints_common.BaseHintAction — DECLARES_METHOD → visual_script.battle_hints_common.BaseHintAction._getReceivers (Runtime class dictionary)
- visual_script.battle_hints_common.BaseHintAction — INHERITS → visual_script.battle_hints_common.HintsMeta (Runtime class __bases__)
- visual_script.battle_hints_common.BaseHintAction — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.battle_hints_common.BaseSelectHint — DECLARES_METHOD → visual_script.battle_hints_common.BaseSelectHint._getModelsManager (Runtime class dictionary)
- visual_script.battle_hints_common.BaseSelectHint — DECLARES_METHOD → visual_script.battle_hints_common.BaseSelectHint.blockAspects (Runtime class dictionary)
- visual_script.battle_hints_common.BaseSelectHint — DECLARES_METHOD → visual_script.battle_hints_common.BaseSelectHint.captionText (Runtime class dictionary)
- visual_script.battle_hints_common.BaseSelectHint — DECLARES_METHOD → visual_script.battle_hints_common.BaseSelectHint.initParams (Runtime class dictionary)
- visual_script.battle_hints_common.BaseSelectHint — DECLARES_METHOD → visual_script.battle_hints_common.BaseSelectHint.validate (Runtime class dictionary)
- visual_script.battle_hints_common.BaseSelectHint — INHERITS → visual_script.battle_hints_common.HintsMeta (Runtime class __bases__)
- visual_script.battle_hints_common.BaseSelectHint — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block._getInitParams (Runtime class dictionary)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block._getSlots (Runtime class dictionary)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block._writeLog (Runtime class dictionary)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block.blockId (Runtime class dictionary)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block.captionText (Runtime class dictionary)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block.onFinishScript (Runtime class dictionary)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block.onStartScript (Runtime class dictionary)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block.planName (Runtime class dictionary)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block.validate (Runtime class dictionary)
- visual_script.battle_hints_common.Block — DECLARES_METHOD → visual_script.battle_hints_common.Block.validateAllRequired (Runtime class dictionary)
- visual_script.battle_hints_common.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.battle_hints_common.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.battle_hints_common.HintActionParamsMixin — DECLARES_METHOD → visual_script.battle_hints_common.HintActionParamsMixin._getParams (Runtime class dictionary)
- visual_script.battle_hints_common.HintActionParamsMixin — DECLARES_METHOD → visual_script.battle_hints_common.HintActionParamsMixin._prepareParams (Runtime class dictionary)
- visual_script.battle_hints_common.HintActionParamsMixin — DECLARES_METHOD → visual_script.battle_hints_common.HintActionParamsMixin.initParams (Runtime class dictionary)
- visual_script.battle_hints_common.HintActionParamsMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.battle_hints_common.HintsMeta — DECLARES_METHOD → visual_script.battle_hints_common.HintsMeta.blockCategory (Runtime class dictionary)
- visual_script.battle_hints_common.HintsMeta — DECLARES_METHOD → visual_script.battle_hints_common.HintsMeta.blockColor (Runtime class dictionary)
- visual_script.battle_hints_common.HintsMeta — DECLARES_METHOD → visual_script.battle_hints_common.HintsMeta.blockIcon (Runtime class dictionary)
- visual_script.battle_hints_common.HintsMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.battle_hints_common.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.battle_hints_common.Meta — DECLARES_METHOD → visual_script.battle_hints_common.Meta.blockAspects (Runtime class dictionary)
- visual_script.battle_hints_common.Meta — DECLARES_METHOD → visual_script.battle_hints_common.Meta.blockCategory (Runtime class dictionary)
- visual_script.battle_hints_common.Meta — DECLARES_METHOD → visual_script.battle_hints_common.Meta.blockColor (Runtime class dictionary)
- visual_script.battle_hints_common.Meta — DECLARES_METHOD → visual_script.battle_hints_common.Meta.blockIcon (Runtime class dictionary)
- visual_script.battle_hints_common.Meta — DECLARES_METHOD → visual_script.battle_hints_common.Meta.blockModule (Runtime class dictionary)
- visual_script.battle_hints_common.Meta — DECLARES_METHOD → visual_script.battle_hints_common.Meta.blockName (Runtime class dictionary)
- visual_script.battle_hints_common.Meta — DECLARES_METHOD → visual_script.battle_hints_common.Meta.initParams (Runtime class dictionary)
- visual_script.battle_hints_common.Meta — DECLARES_METHOD → visual_script.battle_hints_common.Meta.mode (Runtime class dictionary)
- visual_script.battle_hints_common.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.battle_hints_common.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.battle_hints_common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:59Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 51 relationships.
