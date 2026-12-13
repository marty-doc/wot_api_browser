# CustomEffect runtime API

- Module: CustomEffect
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:08Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### CustomEffect

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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
  "attribute_count": 10, 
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
  "owner_class": "CustomEffect.CustomEffectsDescriptor"
}

### CustomEffect.CustomEffectsDescriptor.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.CustomEffectsDescriptor"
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
  "owner_class": "CustomEffect.CustomEffectsDescriptor"
}

### CustomEffect.CustomEffectsDescriptor.getDescriptor

- Kind: method
- Signature: (dataSection, customDescriptors, xmlCtx, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.CustomEffectsDescriptor"
}

### CustomEffect.DiscreteSelectorDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "CustomEffect.DiscreteSelectorDesc"
}

### CustomEffect.DiscreteSelectorDesc.getActiveEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.DiscreteSelectorDesc"
}

### CustomEffect.DiscreteSelectorDesc.read

- Kind: method
- Signature: (self, dataSection, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.DiscreteSelectorDesc"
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
  "attribute_count": 6, 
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
  "owner_class": "CustomEffect.EffectDescriptorBase"
}

### CustomEffect.EffectListSelectorDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 25, 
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
  "owner_class": "CustomEffect.EffectNode"
}

### CustomEffect.EffectNode.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectNode"
}

### CustomEffect.EffectNode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectNode"
}

### CustomEffect.EffectNode.enable

- Kind: method
- Signature: (self, effectID, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectNode"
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
  "owner_class": "CustomEffect.EffectNode"
}

### CustomEffect.EffectSelectorDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "owner_class": "CustomEffect.EffectSelectorDesc"
}

### CustomEffect.EffectSelectorDesc._EffectSelectorDesc__makeIdWithHP

- Kind: method
- Signature: (self, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectSelectorDesc"
}

### CustomEffect.EffectSelectorDesc.fillTemplate

- Kind: method
- Signature: (self, args, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectSelectorDesc"
}

### CustomEffect.EffectSelectorDesc.getActiveEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.EffectSelectorDesc"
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
  "owner_class": "CustomEffect.EffectSelectorDesc"
}

### CustomEffect.EffectSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "attribute_count": 9, 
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
  "owner_class": "CustomEffect.ExhaustEffectDescriptor"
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
  "owner_class": "CustomEffect.ExhaustEffectDescriptor"
}

### CustomEffect.ExhaustMainSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "CustomEffect.ExhaustMainSelector"
}

### CustomEffect.ExhaustMainSelector.enable

- Kind: method
- Signature: (self, effectID, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.ExhaustMainSelector"
}

### CustomEffect.ExhaustMainSelector.settingsFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.ExhaustMainSelector"
}

### CustomEffect.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CustomEffect.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CustomEffect.MainCustomSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "CustomEffect.MainCustomSelector"
}

### CustomEffect.MainCustomSelector.enable

- Kind: method
- Signature: (self, effectID, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainCustomSelector"
}

### CustomEffect.MainCustomSelector.settingsFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainCustomSelector"
}

### CustomEffect.MainSelectorBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "owner_class": "CustomEffect.MainSelectorBase"
}

### CustomEffect.MainSelectorBase.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainSelectorBase"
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
  "owner_class": "CustomEffect.MainSelectorBase"
}

### CustomEffect.MainSelectorBase.settingsFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainSelectorBase"
}

### CustomEffect.MainSelectorBase.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainSelectorBase"
}

### CustomEffect.MainSelectorBase.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainSelectorBase"
}

### CustomEffect.MainSelectorBase.update

- Kind: method
- Signature: (self, args, effectsToReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.MainSelectorBase"
}

### CustomEffect.MatkindSelectorDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "CustomEffect.MatkindSelectorDesc"
}

### CustomEffect.RangeSelectorDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "CustomEffect.RangeSelectorDesc"
}

### CustomEffect.RangeSelectorDesc.getActiveEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.RangeSelectorDesc"
}

### CustomEffect.RangeSelectorDesc.read

- Kind: method
- Signature: (self, dataSection, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.RangeSelectorDesc"
}

### CustomEffect.RangeTable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "CustomEffect.RangeTable"
}

### CustomEffect.SelectorDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "CustomEffect.SelectorDesc"
}

### CustomEffect.SelectorDesc.getActiveEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.SelectorDesc"
}

### CustomEffect.SelectorDesc.read

- Kind: method
- Signature: (self, dataSection, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.SelectorDesc"
}

### CustomEffect.SelectorDescFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "CustomEffect.SelectorDescFactory"
}

### CustomEffect.SelectorDescFactory.initFactory

- Kind: method
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.SelectorDescFactory"
}

### CustomEffect.SelectorDescFactory.readEffectLists

- Kind: method
- Signature: (dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.SelectorDescFactory"
}

### CustomEffect.SelectorDescFactory.readNodes

- Kind: method
- Signature: (dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.SelectorDescFactory"
}

### CustomEffect.SelectorDescFactory.releseFactory

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.SelectorDescFactory"
}

### CustomEffect.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "attribute_count": 8, 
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
  "owner_class": "CustomEffect.UnionSelectorDesc"
}

### CustomEffect.UnionSelectorDesc.getActiveEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.UnionSelectorDesc"
}

### CustomEffect.UnionSelectorDesc.read

- Kind: method
- Signature: (self, dataSection, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffect.UnionSelectorDesc"
}

### CustomEffect.getEffectList

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
}

### CustomEffect.makeDescVariable

- Kind: function
- Signature: (templateVar, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CustomEffect.setEffectList

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CustomEffect.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "attribute_count": 9, 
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

- 2026-12-12T22:40:08Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 78 relationships.
