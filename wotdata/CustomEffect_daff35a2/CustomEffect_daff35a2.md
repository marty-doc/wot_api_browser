# CustomEffect runtime API

- Module: CustomEffect
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:55Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### CustomEffect

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "CustomEffectsDescriptor", 
    "DiscreteSelectorDesc", 
    "EffectDescriptorBase", 
    "EffectListSelectorDesc", 
    "EffectNode", 
    "EffectSelectorDesc", 
    "EffectSettings", 
    "EffectsList", 
    "ExhaustEffectDescriptor", 
    "ExhaustMainSelector", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "MainCustomSelector", 
    "MainSelectorBase", 
    "MatkindSelectorDesc", 
    "RangeSelectorDesc", 
    "RangeTable", 
    "SelectorDesc", 
    "SelectorDescFactory", 
    "SoftException", 
    "UnionSelectorDesc", 
    "_xml", 
    "absolute_import", 
    "gEffectLists", 
    "gNodes", 
    "getEffectList", 
    "intern", 
    "makeDescVariable", 
    "material_kinds", 
    "setEffectList", 
    "viewitems", 
    "xrange"
  ]
}

### CustomEffect.CustomEffectsDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CustomEffectsDescriptor__effects", 
    "create", 
    "destroy", 
    "effects", 
    "getActiveEffects", 
    "getDescriptor"
  ], 
  "bases": [
    "CustomEffect.EffectDescriptorBase"
  ]
}

### CustomEffect.CustomEffectsDescriptor.create

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.CustomEffectsDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.CustomEffectsDescriptor.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.CustomEffectsDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.CustomEffectsDescriptor.effects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomEffect.CustomEffectsDescriptor"
}

### CustomEffect.CustomEffectsDescriptor.getActiveEffects

- Kind: method
- Signature: (self, effects, args, resetEffectArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.CustomEffectsDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effects", 
      "args", 
      "resetEffectArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.CustomEffectsDescriptor.getDescriptor

- Kind: method
- Signature: (dataSection, customDescriptors, xmlCtx, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.CustomEffectsDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "dataSection", 
      "customDescriptors", 
      "xmlCtx", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.DiscreteSelectorDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_selectors", 
    "fillTemplate", 
    "getActiveEffects", 
    "read", 
    "selectors"
  ], 
  "bases": [
    "CustomEffect.SelectorDesc"
  ]
}

### CustomEffect.DiscreteSelectorDesc.fillTemplate

- Kind: method
- Signature: (self, args, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.DiscreteSelectorDesc", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "args", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.DiscreteSelectorDesc.getActiveEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.DiscreteSelectorDesc", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effects", 
      "args", 
      "resetEffectArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.DiscreteSelectorDesc.read

- Kind: method
- Signature: (self, dataSection, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.DiscreteSelectorDesc", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.DiscreteSelectorDesc.selectors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomEffect.DiscreteSelectorDesc"
}

### CustomEffect.EffectDescriptorBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_selectorDesc", 
    "getActiveEffects"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CustomEffect.EffectDescriptorBase.getActiveEffects

- Kind: method
- Signature: (self, effects, args, resetEffectArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectDescriptorBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effects", 
      "args", 
      "resetEffectArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.EffectListSelectorDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CustomEffect.EffectSelectorDesc"
  ]
}

### CustomEffect.EffectNode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "EFFECT_ID", 
    "EFFECT_LIST", 
    "EFFECT_TTL", 
    "_EffectNode__drawOrder", 
    "_EffectNode__effects", 
    "_EffectNode__node", 
    "_EffectNode__nodeDefaultLocalTranslation", 
    "_EffectNode__nodeName", 
    "_EffectNode__remappedNode", 
    "_EffectNode__waterY", 
    "_PIXIE_ENABLED", 
    "_PIXIE_NAME", 
    "_PIXIE_REF", 
    "_PIXIE_TTL", 
    "correctWater", 
    "deactivate", 
    "destroy", 
    "enable", 
    "node", 
    "nodeName", 
    "remapNode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CustomEffect.EffectNode.correctWater

- Kind: method
- Signature: (self, waterShiftRel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectNode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waterShiftRel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.EffectNode.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectNode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.EffectNode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectNode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.EffectNode.enable

- Kind: method
- Signature: (self, effectID, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectNode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectID", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.EffectNode.node

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomEffect.EffectNode"
}

### CustomEffect.EffectNode.nodeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomEffect.EffectNode"
}

### CustomEffect.EffectNode.remapNode

- Kind: method
- Signature: (self, fromNode, toNode, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectNode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fromNode", 
      "toNode", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.EffectSelectorDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_EffectSelectorDesc__hardPoint", 
    "_EffectSelectorDesc__makeId", 
    "_EffectSelectorDesc__makeIdWithHP", 
    "_EffectSelectorDesc__ttl", 
    "_effectList", 
    "_id", 
    "fillTemplate", 
    "getActiveEffects", 
    "isEffectList", 
    "read"
  ], 
  "bases": [
    "CustomEffect.SelectorDesc"
  ]
}

### CustomEffect.EffectSelectorDesc._EffectSelectorDesc__makeId

- Kind: method
- Signature: (self, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectSelectorDesc", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.EffectSelectorDesc._EffectSelectorDesc__makeIdWithHP

- Kind: method
- Signature: (self, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectSelectorDesc", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.EffectSelectorDesc.fillTemplate

- Kind: method
- Signature: (self, args, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectSelectorDesc", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "args", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.EffectSelectorDesc.getActiveEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectSelectorDesc", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effects", 
      "args", 
      "resetEffectArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.EffectSelectorDesc.isEffectList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomEffect.EffectSelectorDesc"
}

### CustomEffect.EffectSelectorDesc.read

- Kind: method
- Signature: (self, dataSection, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectSelectorDesc", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.EffectSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SETTINGS_NO", 
    "SETTING_DUST", 
    "SETTING_EXHAUST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CustomEffect.ExhaustEffectDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ExhaustEffectDescriptor__descriptors", 
    "create", 
    "descriptors", 
    "getActiveEffects", 
    "nodes"
  ], 
  "bases": [
    "CustomEffect.EffectDescriptorBase"
  ]
}

### CustomEffect.ExhaustEffectDescriptor.create

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.ExhaustEffectDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.ExhaustEffectDescriptor.descriptors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CustomEffect.ExhaustEffectDescriptor"
}

### CustomEffect.ExhaustEffectDescriptor.getActiveEffects

- Kind: method
- Signature: (self, effects, args, resetEffectArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.ExhaustEffectDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effects", 
      "args", 
      "resetEffectArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.ExhaustMainSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ExhaustMainSelector__createEffects", 
    "enable", 
    "settingsFlags"
  ], 
  "bases": [
    "CustomEffect.MainSelectorBase"
  ]
}

### CustomEffect.ExhaustMainSelector._ExhaustMainSelector__createEffects

- Kind: method
- Signature: (self, effects, args, nodes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.ExhaustMainSelector", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effects", 
      "args", 
      "nodes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.ExhaustMainSelector.enable

- Kind: method
- Signature: (self, effectID, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.ExhaustMainSelector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectID", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.ExhaustMainSelector.settingsFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.ExhaustMainSelector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.LOG_ERROR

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

### CustomEffect.MainCustomSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_MainCustomSelector__createEffects", 
    "enable", 
    "settingsFlags"
  ], 
  "bases": [
    "CustomEffect.MainSelectorBase"
  ]
}

### CustomEffect.MainCustomSelector._MainCustomSelector__createEffects

- Kind: method
- Signature: (self, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainCustomSelector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effects", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.MainCustomSelector.enable

- Kind: method
- Signature: (self, effectID, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainCustomSelector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectID", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.MainCustomSelector.settingsFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainCustomSelector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.MainSelectorBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_MainSelectorBase__resetEffects", 
    "destroy", 
    "effectNodes", 
    "enable", 
    "settingsFlags", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CustomEffect.MainSelectorBase._MainSelectorBase__resetEffects

- Kind: method
- Signature: (self, resetEffectArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainSelectorBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resetEffectArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.MainSelectorBase.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainSelectorBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.MainSelectorBase.effectNodes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomEffect.MainSelectorBase"
}

### CustomEffect.MainSelectorBase.enable

- Kind: method
- Signature: (self, effectID, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainSelectorBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectID", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.MainSelectorBase.settingsFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainSelectorBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.MainSelectorBase.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainSelectorBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.MainSelectorBase.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainSelectorBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.MainSelectorBase.update

- Kind: method
- Signature: (self, args, effectsToReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainSelectorBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "args", 
      "effectsToReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.MatkindSelectorDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "read"
  ], 
  "bases": [
    "CustomEffect.DiscreteSelectorDesc"
  ]
}

### CustomEffect.MatkindSelectorDesc.read

- Kind: method
- Signature: (self, dataSection, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MatkindSelectorDesc", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.RangeSelectorDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_RangeSelectorDesc__keys", 
    "_selectors", 
    "fillTemplate", 
    "getActiveEffects", 
    "read"
  ], 
  "bases": [
    "CustomEffect.SelectorDesc"
  ]
}

### CustomEffect.RangeSelectorDesc.fillTemplate

- Kind: method
- Signature: (self, args, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.RangeSelectorDesc", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "args", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.RangeSelectorDesc.getActiveEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.RangeSelectorDesc", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effects", 
      "args", 
      "resetEffectArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.RangeSelectorDesc.read

- Kind: method
- Signature: (self, dataSection, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.RangeSelectorDesc", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.RangeTable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "lookup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CustomEffect.RangeTable.lookup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.RangeTable", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "point", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.SelectorDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_isPC", 
    "_variable", 
    "fillTemplate", 
    "getActiveEffects", 
    "read"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CustomEffect.SelectorDesc.fillTemplate

- Kind: method
- Signature: (self, args, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.SelectorDesc", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "args", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.SelectorDesc.getActiveEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.SelectorDesc", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effects", 
      "args", 
      "resetEffectArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.SelectorDesc.read

- Kind: method
- Signature: (self, dataSection, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.SelectorDesc", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.SelectorDescFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "create", 
    "initFactory", 
    "readEffectLists", 
    "readNodes", 
    "releseFactory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CustomEffect.SelectorDescFactory.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.SelectorDescFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "selectorDesc", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.SelectorDescFactory.initFactory

- Kind: method
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.SelectorDescFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.SelectorDescFactory.readEffectLists

- Kind: method
- Signature: (dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.SelectorDescFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.SelectorDescFactory.readNodes

- Kind: method
- Signature: (dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.SelectorDescFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.SelectorDescFactory.releseFactory

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.SelectorDescFactory", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### CustomEffect.UnionSelectorDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_selectors", 
    "fillTemplate", 
    "getActiveEffects", 
    "read"
  ], 
  "bases": [
    "CustomEffect.SelectorDesc"
  ]
}

### CustomEffect.UnionSelectorDesc.fillTemplate

- Kind: method
- Signature: (self, args, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.UnionSelectorDesc", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "args", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.UnionSelectorDesc.getActiveEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.UnionSelectorDesc", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effects", 
      "args", 
      "resetEffectArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.UnionSelectorDesc.read

- Kind: method
- Signature: (self, dataSection, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.UnionSelectorDesc", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.getEffectList

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "intern(string) -> string\n\n``Intern'' the given string.  This enters the string in the (global)\ntable of interned strings whose purpose is to speed up dictionary lookups.\nReturn the string itself or the previously interned string object with the\nsame value.", 
    "kind": "native_callable"
  }
}

### CustomEffect.makeDescVariable

- Kind: function
- Signature: (templateVar, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "templateVar", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.setEffectList

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffect.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CustomEffect.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### CustomEffect.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- CustomEffect.CustomEffectsDescriptor — DECLARES_METHOD → CustomEffect.CustomEffectsDescriptor.create (Runtime class dictionary)
- CustomEffect.CustomEffectsDescriptor — DECLARES_METHOD → CustomEffect.CustomEffectsDescriptor.destroy (Runtime class dictionary)
- CustomEffect.CustomEffectsDescriptor — DECLARES_METHOD → CustomEffect.CustomEffectsDescriptor.getActiveEffects (Runtime class dictionary)
- CustomEffect.CustomEffectsDescriptor — DECLARES_METHOD → CustomEffect.CustomEffectsDescriptor.getDescriptor (Runtime class dictionary)
- CustomEffect.CustomEffectsDescriptor — DECLARES_PROPERTY → CustomEffect.CustomEffectsDescriptor.effects (Runtime property descriptor)
- CustomEffect.CustomEffectsDescriptor — INHERITS → CustomEffect.EffectDescriptorBase (Runtime class __bases__)
- CustomEffect.DiscreteSelectorDesc — DECLARES_METHOD → CustomEffect.DiscreteSelectorDesc.fillTemplate (Runtime class dictionary)
- CustomEffect.DiscreteSelectorDesc — DECLARES_METHOD → CustomEffect.DiscreteSelectorDesc.getActiveEffects (Runtime class dictionary)
- CustomEffect.DiscreteSelectorDesc — DECLARES_METHOD → CustomEffect.DiscreteSelectorDesc.read (Runtime class dictionary)
- CustomEffect.DiscreteSelectorDesc — DECLARES_PROPERTY → CustomEffect.DiscreteSelectorDesc.selectors (Runtime property descriptor)
- CustomEffect.DiscreteSelectorDesc — INHERITS → CustomEffect.SelectorDesc (Runtime class __bases__)
- CustomEffect.EffectDescriptorBase — DECLARES_METHOD → CustomEffect.EffectDescriptorBase.getActiveEffects (Runtime class dictionary)
- CustomEffect.EffectDescriptorBase — INHERITS → __builtin__.object (Runtime class __bases__)
- CustomEffect.EffectListSelectorDesc — INHERITS → CustomEffect.EffectSelectorDesc (Runtime class __bases__)
- CustomEffect.EffectNode — DECLARES_METHOD → CustomEffect.EffectNode.correctWater (Runtime class dictionary)
- CustomEffect.EffectNode — DECLARES_METHOD → CustomEffect.EffectNode.deactivate (Runtime class dictionary)
- CustomEffect.EffectNode — DECLARES_METHOD → CustomEffect.EffectNode.destroy (Runtime class dictionary)
- CustomEffect.EffectNode — DECLARES_METHOD → CustomEffect.EffectNode.enable (Runtime class dictionary)
- CustomEffect.EffectNode — DECLARES_METHOD → CustomEffect.EffectNode.remapNode (Runtime class dictionary)
- CustomEffect.EffectNode — DECLARES_PROPERTY → CustomEffect.EffectNode.node (Runtime property descriptor)
- CustomEffect.EffectNode — DECLARES_PROPERTY → CustomEffect.EffectNode.nodeName (Runtime property descriptor)
- CustomEffect.EffectNode — INHERITS → __builtin__.object (Runtime class __bases__)
- CustomEffect.EffectSelectorDesc — DECLARES_METHOD → CustomEffect.EffectSelectorDesc._EffectSelectorDesc__makeId (Runtime class dictionary)
- CustomEffect.EffectSelectorDesc — DECLARES_METHOD → CustomEffect.EffectSelectorDesc._EffectSelectorDesc__makeIdWithHP (Runtime class dictionary)
- CustomEffect.EffectSelectorDesc — DECLARES_METHOD → CustomEffect.EffectSelectorDesc.fillTemplate (Runtime class dictionary)
- CustomEffect.EffectSelectorDesc — DECLARES_METHOD → CustomEffect.EffectSelectorDesc.getActiveEffects (Runtime class dictionary)
- CustomEffect.EffectSelectorDesc — DECLARES_METHOD → CustomEffect.EffectSelectorDesc.read (Runtime class dictionary)
- CustomEffect.EffectSelectorDesc — DECLARES_PROPERTY → CustomEffect.EffectSelectorDesc.isEffectList (Runtime property descriptor)
- CustomEffect.EffectSelectorDesc — INHERITS → CustomEffect.SelectorDesc (Runtime class __bases__)
- CustomEffect.EffectSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- CustomEffect.ExhaustEffectDescriptor — DECLARES_METHOD → CustomEffect.ExhaustEffectDescriptor.create (Runtime class dictionary)
- CustomEffect.ExhaustEffectDescriptor — DECLARES_METHOD → CustomEffect.ExhaustEffectDescriptor.getActiveEffects (Runtime class dictionary)
- CustomEffect.ExhaustEffectDescriptor — DECLARES_PROPERTY → CustomEffect.ExhaustEffectDescriptor.descriptors (Runtime property descriptor)
- CustomEffect.ExhaustEffectDescriptor — INHERITS → CustomEffect.EffectDescriptorBase (Runtime class __bases__)
- CustomEffect.ExhaustMainSelector — DECLARES_METHOD → CustomEffect.ExhaustMainSelector._ExhaustMainSelector__createEffects (Runtime class dictionary)
- CustomEffect.ExhaustMainSelector — DECLARES_METHOD → CustomEffect.ExhaustMainSelector.enable (Runtime class dictionary)
- CustomEffect.ExhaustMainSelector — DECLARES_METHOD → CustomEffect.ExhaustMainSelector.settingsFlags (Runtime class dictionary)
- CustomEffect.ExhaustMainSelector — INHERITS → CustomEffect.MainSelectorBase (Runtime class __bases__)
- CustomEffect.MainCustomSelector — DECLARES_METHOD → CustomEffect.MainCustomSelector._MainCustomSelector__createEffects (Runtime class dictionary)
- CustomEffect.MainCustomSelector — DECLARES_METHOD → CustomEffect.MainCustomSelector.enable (Runtime class dictionary)
- CustomEffect.MainCustomSelector — DECLARES_METHOD → CustomEffect.MainCustomSelector.settingsFlags (Runtime class dictionary)
- CustomEffect.MainCustomSelector — INHERITS → CustomEffect.MainSelectorBase (Runtime class __bases__)
- CustomEffect.MainSelectorBase — DECLARES_METHOD → CustomEffect.MainSelectorBase._MainSelectorBase__resetEffects (Runtime class dictionary)
- CustomEffect.MainSelectorBase — DECLARES_METHOD → CustomEffect.MainSelectorBase.destroy (Runtime class dictionary)
- CustomEffect.MainSelectorBase — DECLARES_METHOD → CustomEffect.MainSelectorBase.enable (Runtime class dictionary)
- CustomEffect.MainSelectorBase — DECLARES_METHOD → CustomEffect.MainSelectorBase.settingsFlags (Runtime class dictionary)
- CustomEffect.MainSelectorBase — DECLARES_METHOD → CustomEffect.MainSelectorBase.start (Runtime class dictionary)
- CustomEffect.MainSelectorBase — DECLARES_METHOD → CustomEffect.MainSelectorBase.stop (Runtime class dictionary)
- CustomEffect.MainSelectorBase — DECLARES_METHOD → CustomEffect.MainSelectorBase.update (Runtime class dictionary)
- CustomEffect.MainSelectorBase — DECLARES_PROPERTY → CustomEffect.MainSelectorBase.effectNodes (Runtime property descriptor)
- CustomEffect.MainSelectorBase — INHERITS → __builtin__.object (Runtime class __bases__)
- CustomEffect.MatkindSelectorDesc — DECLARES_METHOD → CustomEffect.MatkindSelectorDesc.read (Runtime class dictionary)
- CustomEffect.MatkindSelectorDesc — INHERITS → CustomEffect.DiscreteSelectorDesc (Runtime class __bases__)
- CustomEffect.RangeSelectorDesc — DECLARES_METHOD → CustomEffect.RangeSelectorDesc.fillTemplate (Runtime class dictionary)
- CustomEffect.RangeSelectorDesc — DECLARES_METHOD → CustomEffect.RangeSelectorDesc.getActiveEffects (Runtime class dictionary)
- CustomEffect.RangeSelectorDesc — DECLARES_METHOD → CustomEffect.RangeSelectorDesc.read (Runtime class dictionary)
- CustomEffect.RangeSelectorDesc — INHERITS → CustomEffect.SelectorDesc (Runtime class __bases__)
- CustomEffect.RangeTable — DECLARES_METHOD → CustomEffect.RangeTable.lookup (Runtime class dictionary)
- CustomEffect.RangeTable — INHERITS → __builtin__.object (Runtime class __bases__)
- CustomEffect.SelectorDescFactory — DECLARES_METHOD → CustomEffect.SelectorDescFactory.create (Runtime class dictionary)
- CustomEffect.SelectorDescFactory — DECLARES_METHOD → CustomEffect.SelectorDescFactory.initFactory (Runtime class dictionary)
- CustomEffect.SelectorDescFactory — DECLARES_METHOD → CustomEffect.SelectorDescFactory.readEffectLists (Runtime class dictionary)
- CustomEffect.SelectorDescFactory — DECLARES_METHOD → CustomEffect.SelectorDescFactory.readNodes (Runtime class dictionary)
- CustomEffect.SelectorDescFactory — DECLARES_METHOD → CustomEffect.SelectorDescFactory.releseFactory (Runtime class dictionary)
- CustomEffect.SelectorDescFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- CustomEffect.SelectorDesc — DECLARES_METHOD → CustomEffect.SelectorDesc.fillTemplate (Runtime class dictionary)
- CustomEffect.SelectorDesc — DECLARES_METHOD → CustomEffect.SelectorDesc.getActiveEffects (Runtime class dictionary)
- CustomEffect.SelectorDesc — DECLARES_METHOD → CustomEffect.SelectorDesc.read (Runtime class dictionary)
- CustomEffect.SelectorDesc — INHERITS → __builtin__.object (Runtime class __bases__)
- CustomEffect.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- CustomEffect.UnionSelectorDesc — DECLARES_METHOD → CustomEffect.UnionSelectorDesc.fillTemplate (Runtime class dictionary)
- CustomEffect.UnionSelectorDesc — DECLARES_METHOD → CustomEffect.UnionSelectorDesc.getActiveEffects (Runtime class dictionary)
- CustomEffect.UnionSelectorDesc — DECLARES_METHOD → CustomEffect.UnionSelectorDesc.read (Runtime class dictionary)
- CustomEffect.UnionSelectorDesc — INHERITS → CustomEffect.SelectorDesc (Runtime class __bases__)
- CustomEffect.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- CustomEffect — IMPORTS → helpers.EffectsList (Runtime module namespace reference)
- CustomEffect — IMPORTS → items._xml (Runtime module namespace reference)
- CustomEffect — IMPORTS → material_kinds (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:55Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 78 relationships.
