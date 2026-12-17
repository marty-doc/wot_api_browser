# visual_script.dictionary_blocks runtime API

- Module: visual_script.dictionary_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:02Z
- Symbols: 191
- Resources: 0

## Runtime symbols

### visual_script.dictionary_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ALLOWED_DATA_TYPES", 
    "ASPECT", 
    "AddToDictionary", 
    "Block", 
    "Dictionary", 
    "DictionaryMeta", 
    "EDITOR_TYPE", 
    "EmptyDictionary", 
    "GetFromDictionary", 
    "GetKeysFromDictionary", 
    "InitParam", 
    "IsInDictionary", 
    "LOG_ERROR", 
    "Matrix", 
    "Meta", 
    "RemoveFromDictionary", 
    "SLOT_TYPE", 
    "VScriptType", 
    "Vector2", 
    "Vector3", 
    "Vector4", 
    "absolute_import", 
    "arrayOf", 
    "base64compat", 
    "buildStrKeysValue", 
    "errorVScript", 
    "long", 
    "pickle", 
    "typing", 
    "weakref"
  ]
}

### visual_script.dictionary_blocks.ASPECT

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

### visual_script.dictionary_blocks.AddToDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_exec", 
    "blockAspects", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.dictionary_blocks.DictionaryMeta"
  ]
}

### visual_script.dictionary_blocks.AddToDictionary._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.AddToDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.AddToDictionary.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.AddToDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.AddToDictionary.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.AddToDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.AddToDictionary.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.AddToDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.Block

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

### visual_script.dictionary_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Block", 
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

### visual_script.dictionary_blocks.Dictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "vs_aspects", 
    "vs_connectionColor", 
    "vs_fromString", 
    "vs_toString"
  ], 
  "bases": [
    "visual_script.type.VScriptType", 
    "__builtin__.dict"
  ]
}

### visual_script.dictionary_blocks.Dictionary.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Dictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.Dictionary.vs_connectionColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Dictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.Dictionary.vs_fromString

- Kind: method
- Signature: (cls, str_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Dictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "str_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.Dictionary.vs_toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Dictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.DictionaryMeta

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

### visual_script.dictionary_blocks.DictionaryMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.DictionaryMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.DictionaryMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.DictionaryMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.DictionaryMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.DictionaryMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.EDITOR_TYPE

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

### visual_script.dictionary_blocks.EmptyDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_get", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.dictionary_blocks.DictionaryMeta"
  ]
}

### visual_script.dictionary_blocks.EmptyDictionary._get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.EmptyDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.EmptyDictionary.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.EmptyDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.GetFromDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getArrayValue", 
    "_getValue", 
    "blockAspects", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.dictionary_blocks.DictionaryMeta"
  ]
}

### visual_script.dictionary_blocks.GetFromDictionary._getArrayValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.GetFromDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.GetFromDictionary._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.GetFromDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.GetFromDictionary.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.GetFromDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.GetFromDictionary.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.GetFromDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.GetFromDictionary.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.GetFromDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.GetKeysFromDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getKeys", 
    "blockAspects", 
    "captionText"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.dictionary_blocks.DictionaryMeta"
  ]
}

### visual_script.dictionary_blocks.GetKeysFromDictionary._getKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.GetKeysFromDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.GetKeysFromDictionary.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.GetKeysFromDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.GetKeysFromDictionary.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.GetKeysFromDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.InitParam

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

### visual_script.dictionary_blocks.IsInDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_checkKey", 
    "blockAspects", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.dictionary_blocks.DictionaryMeta"
  ]
}

### visual_script.dictionary_blocks.IsInDictionary._checkKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.IsInDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.IsInDictionary.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.IsInDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.IsInDictionary.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.IsInDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.IsInDictionary.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.IsInDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.LOG_ERROR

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
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.dictionary_blocks.Matrix

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### visual_script.dictionary_blocks.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToAxis(self: Math.Matrix, arg0: int) -> Vector3\n\nThis method returns the axis represented by column n in the matrix.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToOrigin(self: Math.Matrix) -> Vector3\n\nThis method returns the translation of the matrix.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4\n\nThis method transforms the passed in Vector4 by the matrix.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: Math.Matrix, arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getElement(self: Math.Matrix, arg0: int, arg1: int) -> float\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invert(self: Math.Matrix) -> bool\n\nThis method sets the matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invertOrthonormal(self: Math.Matrix) -> None\n\nThis method sets the orthonormal matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method sets the matrix to a look-at matrix, useful as a view matrix.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to an orthogonal projection matrix.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to a perspective projection matrix.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the passed in matrix by the existing one.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the existing matrix by the passed in one.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method sets the matrix from a MatrixProvider.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIdentity(self: Math.Matrix) -> None\n\nThis method sets the matrix to the identity matrix.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateX(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the X axis.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateY(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Y axis.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a rotation matrix given yaw, pitch and roll.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateZ(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Z axis.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScale(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a scaling matrix.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTranslate(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a translation matrix.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZero(self: Math.Matrix) -> None\n\nThis method sets the matrix to all zeroes.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Meta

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

### visual_script.dictionary_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Meta", 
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

### visual_script.dictionary_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Meta", 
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

### visual_script.dictionary_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Meta", 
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

### visual_script.dictionary_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Meta", 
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

### visual_script.dictionary_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Meta", 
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

### visual_script.dictionary_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Meta", 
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

### visual_script.dictionary_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Meta", 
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

### visual_script.dictionary_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Meta", 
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

### visual_script.dictionary_blocks.RemoveFromDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_executeArray", 
    "_executeValue", 
    "blockAspects", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.dictionary_blocks.DictionaryMeta"
  ]
}

### visual_script.dictionary_blocks.RemoveFromDictionary._executeArray

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.RemoveFromDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.RemoveFromDictionary._executeValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.RemoveFromDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.RemoveFromDictionary.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.RemoveFromDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.RemoveFromDictionary.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.RemoveFromDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.RemoveFromDictionary.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.RemoveFromDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dictionary_blocks.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.SLOT_TYPE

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

### visual_script.dictionary_blocks.VScriptType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_connectionColor", 
    "vs_editor", 
    "vs_equals", 
    "vs_fromString", 
    "vs_iconConnected", 
    "vs_iconDisconnected", 
    "vs_name", 
    "vs_pyType", 
    "vs_toString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.dictionary_blocks.VScriptType.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.VScriptType.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.VScriptType.vs_connectionColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.VScriptType.vs_editor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.VScriptType.vs_equals

- Kind: method
- Signature: (cls, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.VScriptType", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "a", 
      "b"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.VScriptType.vs_fromString

- Kind: method
- Signature: (cls, str_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.VScriptType", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "str_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.VScriptType.vs_iconConnected

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.VScriptType.vs_iconDisconnected

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.VScriptType.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.VScriptType.vs_pyType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.VScriptType.vs_toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.VScriptType", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### visual_script.dictionary_blocks.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector2) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector2) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector2) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector2, arg0: float) -> Vector2\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector2, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector2, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector2) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### visual_script.dictionary_blocks.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector4

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "tuple", 
    "w", 
    "x", 
    "y", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### visual_script.dictionary_blocks.Vector4.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector4.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector4.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector4.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector4.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector4.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector4.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector4) -> Vector4


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector4) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector4.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector4) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector4) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector4.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector4) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector4.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector4) -> None


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector4) -> None\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector4.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector4, arg0: float) -> Vector4\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector4.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector4, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector4.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector4.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector4, arg0: Vector4) -> bool


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector4, arg0: Vector4) -> bool\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector4.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "visual_script.dictionary_blocks.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector4) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### visual_script.dictionary_blocks.Vector4.w

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.arrayOf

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

### visual_script.dictionary_blocks.buildStrKeysValue

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.dictionary_blocks.errorVScript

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

### visual_script.dictionary_blocks.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script.dictionary_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.dictionary_blocks.AddToDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.AddToDictionary._exec (Runtime class dictionary)
- visual_script.dictionary_blocks.AddToDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.AddToDictionary.blockAspects (Runtime class dictionary)
- visual_script.dictionary_blocks.AddToDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.AddToDictionary.captionText (Runtime class dictionary)
- visual_script.dictionary_blocks.AddToDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.AddToDictionary.initParams (Runtime class dictionary)
- visual_script.dictionary_blocks.AddToDictionary — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.dictionary_blocks.AddToDictionary — INHERITS → visual_script.dictionary_blocks.DictionaryMeta (Runtime class __bases__)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block._getSlots (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block._writeLog (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block.blockId (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block.captionText (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block.planName (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block.validate (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — DECLARES_METHOD → visual_script.dictionary_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script.dictionary_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.dictionary_blocks.DictionaryMeta — DECLARES_METHOD → visual_script.dictionary_blocks.DictionaryMeta.blockCategory (Runtime class dictionary)
- visual_script.dictionary_blocks.DictionaryMeta — DECLARES_METHOD → visual_script.dictionary_blocks.DictionaryMeta.blockColor (Runtime class dictionary)
- visual_script.dictionary_blocks.DictionaryMeta — DECLARES_METHOD → visual_script.dictionary_blocks.DictionaryMeta.blockIcon (Runtime class dictionary)
- visual_script.dictionary_blocks.DictionaryMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.dictionary_blocks.Dictionary — DECLARES_METHOD → visual_script.dictionary_blocks.Dictionary.vs_aspects (Runtime class dictionary)
- visual_script.dictionary_blocks.Dictionary — DECLARES_METHOD → visual_script.dictionary_blocks.Dictionary.vs_connectionColor (Runtime class dictionary)
- visual_script.dictionary_blocks.Dictionary — DECLARES_METHOD → visual_script.dictionary_blocks.Dictionary.vs_fromString (Runtime class dictionary)
- visual_script.dictionary_blocks.Dictionary — DECLARES_METHOD → visual_script.dictionary_blocks.Dictionary.vs_toString (Runtime class dictionary)
- visual_script.dictionary_blocks.Dictionary — INHERITS → __builtin__.dict (Runtime class __bases__)
- visual_script.dictionary_blocks.Dictionary — INHERITS → visual_script.type.VScriptType (Runtime class __bases__)
- visual_script.dictionary_blocks.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.dictionary_blocks.EmptyDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.EmptyDictionary._get (Runtime class dictionary)
- visual_script.dictionary_blocks.EmptyDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.EmptyDictionary.blockAspects (Runtime class dictionary)
- visual_script.dictionary_blocks.EmptyDictionary — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.dictionary_blocks.EmptyDictionary — INHERITS → visual_script.dictionary_blocks.DictionaryMeta (Runtime class __bases__)
- visual_script.dictionary_blocks.GetFromDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.GetFromDictionary._getArrayValue (Runtime class dictionary)
- visual_script.dictionary_blocks.GetFromDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.GetFromDictionary._getValue (Runtime class dictionary)
- visual_script.dictionary_blocks.GetFromDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.GetFromDictionary.blockAspects (Runtime class dictionary)
- visual_script.dictionary_blocks.GetFromDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.GetFromDictionary.captionText (Runtime class dictionary)
- visual_script.dictionary_blocks.GetFromDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.GetFromDictionary.initParams (Runtime class dictionary)
- visual_script.dictionary_blocks.GetFromDictionary — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.dictionary_blocks.GetFromDictionary — INHERITS → visual_script.dictionary_blocks.DictionaryMeta (Runtime class __bases__)
- visual_script.dictionary_blocks.GetKeysFromDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.GetKeysFromDictionary._getKeys (Runtime class dictionary)
- visual_script.dictionary_blocks.GetKeysFromDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.GetKeysFromDictionary.blockAspects (Runtime class dictionary)
- visual_script.dictionary_blocks.GetKeysFromDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.GetKeysFromDictionary.captionText (Runtime class dictionary)
- visual_script.dictionary_blocks.GetKeysFromDictionary — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.dictionary_blocks.GetKeysFromDictionary — INHERITS → visual_script.dictionary_blocks.DictionaryMeta (Runtime class __bases__)
- visual_script.dictionary_blocks.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.dictionary_blocks.IsInDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.IsInDictionary._checkKey (Runtime class dictionary)
- visual_script.dictionary_blocks.IsInDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.IsInDictionary.blockAspects (Runtime class dictionary)
- visual_script.dictionary_blocks.IsInDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.IsInDictionary.captionText (Runtime class dictionary)
- visual_script.dictionary_blocks.IsInDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.IsInDictionary.initParams (Runtime class dictionary)
- visual_script.dictionary_blocks.IsInDictionary — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.dictionary_blocks.IsInDictionary — INHERITS → visual_script.dictionary_blocks.DictionaryMeta (Runtime class __bases__)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.applyPoint (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.applyToAxis (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.applyToOrigin (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.applyV4Point (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.applyVector (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.get (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.getElement (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.invert (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.invertOrthonormal (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.lookAt (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.orthogonalProjection (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.perspectiveProjection (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.postMultiply (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.preMultiply (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.set (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.setElement (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.setIdentity (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.setRotateX (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.setRotateY (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.setRotateYPR (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.setRotateZ (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.setScale (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.setTranslate (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_METHOD → visual_script.dictionary_blocks.Matrix.setZero (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix — DECLARES_PROPERTY → visual_script.dictionary_blocks.Matrix.determinant (Runtime property descriptor)
- visual_script.dictionary_blocks.Matrix — DECLARES_PROPERTY → visual_script.dictionary_blocks.Matrix.isMirrored (Runtime property descriptor)
- visual_script.dictionary_blocks.Matrix — DECLARES_PROPERTY → visual_script.dictionary_blocks.Matrix.pitch (Runtime property descriptor)
- visual_script.dictionary_blocks.Matrix — DECLARES_PROPERTY → visual_script.dictionary_blocks.Matrix.roll (Runtime property descriptor)
- visual_script.dictionary_blocks.Matrix — DECLARES_PROPERTY → visual_script.dictionary_blocks.Matrix.scale (Runtime property descriptor)
- visual_script.dictionary_blocks.Matrix — DECLARES_PROPERTY → visual_script.dictionary_blocks.Matrix.translation (Runtime property descriptor)
- visual_script.dictionary_blocks.Matrix — DECLARES_PROPERTY → visual_script.dictionary_blocks.Matrix.yaw (Runtime property descriptor)
- visual_script.dictionary_blocks.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- visual_script.dictionary_blocks.Meta — DECLARES_METHOD → visual_script.dictionary_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script.dictionary_blocks.Meta — DECLARES_METHOD → visual_script.dictionary_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script.dictionary_blocks.Meta — DECLARES_METHOD → visual_script.dictionary_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script.dictionary_blocks.Meta — DECLARES_METHOD → visual_script.dictionary_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script.dictionary_blocks.Meta — DECLARES_METHOD → visual_script.dictionary_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script.dictionary_blocks.Meta — DECLARES_METHOD → visual_script.dictionary_blocks.Meta.blockName (Runtime class dictionary)
- visual_script.dictionary_blocks.Meta — DECLARES_METHOD → visual_script.dictionary_blocks.Meta.initParams (Runtime class dictionary)
- visual_script.dictionary_blocks.Meta — DECLARES_METHOD → visual_script.dictionary_blocks.Meta.mode (Runtime class dictionary)
- visual_script.dictionary_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.dictionary_blocks.RemoveFromDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.RemoveFromDictionary._executeArray (Runtime class dictionary)
- visual_script.dictionary_blocks.RemoveFromDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.RemoveFromDictionary._executeValue (Runtime class dictionary)
- visual_script.dictionary_blocks.RemoveFromDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.RemoveFromDictionary.blockAspects (Runtime class dictionary)
- visual_script.dictionary_blocks.RemoveFromDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.RemoveFromDictionary.captionText (Runtime class dictionary)
- visual_script.dictionary_blocks.RemoveFromDictionary — DECLARES_METHOD → visual_script.dictionary_blocks.RemoveFromDictionary.initParams (Runtime class dictionary)
- visual_script.dictionary_blocks.RemoveFromDictionary — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.dictionary_blocks.RemoveFromDictionary — INHERITS → visual_script.dictionary_blocks.DictionaryMeta (Runtime class __bases__)
- visual_script.dictionary_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.dictionary_blocks.VScriptType — DECLARES_METHOD → visual_script.dictionary_blocks.VScriptType.slotType (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType — DECLARES_METHOD → visual_script.dictionary_blocks.VScriptType.vs_aspects (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType — DECLARES_METHOD → visual_script.dictionary_blocks.VScriptType.vs_connectionColor (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType — DECLARES_METHOD → visual_script.dictionary_blocks.VScriptType.vs_editor (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType — DECLARES_METHOD → visual_script.dictionary_blocks.VScriptType.vs_equals (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType — DECLARES_METHOD → visual_script.dictionary_blocks.VScriptType.vs_fromString (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType — DECLARES_METHOD → visual_script.dictionary_blocks.VScriptType.vs_iconConnected (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType — DECLARES_METHOD → visual_script.dictionary_blocks.VScriptType.vs_iconDisconnected (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType — DECLARES_METHOD → visual_script.dictionary_blocks.VScriptType.vs_name (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType — DECLARES_METHOD → visual_script.dictionary_blocks.VScriptType.vs_pyType (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType — DECLARES_METHOD → visual_script.dictionary_blocks.VScriptType.vs_toString (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.angle (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.cross2D (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.distSqrTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.distTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.dot (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.flatDistSqrTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.flatDistTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.getVector (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.isFinite (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.list (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.normalise (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.scale (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.set (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.setPitchYaw (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.setVector (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.signedAngle (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector2.tuple (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector2.isReference (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector2 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector2.length (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector2 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector2.lengthSquared (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector2 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector2.x (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector2 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector2.y (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.angle (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.cross2D (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.distSqrTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.distTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.dot (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.flatDistSqrTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.flatDistTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.getVector (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.isFinite (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.isZero (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.list (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.normalise (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.scale (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.set (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.setPitchYaw (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.setVector (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.signedAngle (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector3.tuple (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector3.isReference (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector3.length (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector3.lengthSquared (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector3.pitch (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector3.x (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector3.y (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector3.yaw (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector3.z (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- visual_script.dictionary_blocks.Vector4 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector4.cross2D (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector4.distSqrTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector4.distTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector4.dot (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector4.flatDistSqrTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector4.flatDistTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector4.getVector (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector4.isFinite (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector4.list (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector4.normalise (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector4.scale (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector4.set (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector4.setPitchYaw (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector4.setVector (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 — DECLARES_METHOD → visual_script.dictionary_blocks.Vector4.tuple (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector4.isReference (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector4 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector4.length (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector4 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector4.lengthSquared (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector4 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector4.w (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector4 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector4.x (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector4 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector4.y (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector4 — DECLARES_PROPERTY → visual_script.dictionary_blocks.Vector4.z (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector4 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- visual_script.dictionary_blocks.long — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.dictionary_blocks — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- visual_script.dictionary_blocks — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)
- visual_script.dictionary_blocks — IMPORTS → typing (Runtime module namespace reference)
- visual_script.dictionary_blocks — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:02Z | runtime_introspection | Read-only REPL inventory: 191 symbols and 197 relationships.
