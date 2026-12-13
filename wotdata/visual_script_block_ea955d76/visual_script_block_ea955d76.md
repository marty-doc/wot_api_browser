# visual_script.block runtime API

- Module: visual_script.block
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:54Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### visual_script.block

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ASPECT", 
    "Any", 
    "BLOCK_MODE", 
    "Block", 
    "DataInputSlot", 
    "DataOutputSlot", 
    "EventInputSlot", 
    "EventOutputSlot", 
    "InitParam", 
    "List", 
    "Meta", 
    "Sequence", 
    "absolute_import", 
    "buildStrKeysValue", 
    "makeResEditorData", 
    "map"
  ]
}

### visual_script.block.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### visual_script.block.BLOCK_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CAN_BE_CONST_EXPR", 
    "DEPRECATED", 
    "DEV", 
    "HIDE_FROM_LIB", 
    "NONE", 
    "UNIQUE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.block.Block

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### visual_script.block.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Block"
}

### visual_script.block.DataInputSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getValue", 
    "hasValue", 
    "isConstValue", 
    "setDefaultValue", 
    "setEditorData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.block.DataInputSlot.getValue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.DataInputSlot"
}

### visual_script.block.DataInputSlot.hasValue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.DataInputSlot"
}

### visual_script.block.DataInputSlot.isConstValue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.DataInputSlot"
}

### visual_script.block.DataInputSlot.setDefaultValue

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.DataInputSlot"
}

### visual_script.block.DataInputSlot.setEditorData

- Kind: method
- Signature: (editorData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.DataInputSlot"
}

### visual_script.block.DataOutputSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "setValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.block.DataOutputSlot.setValue

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.DataOutputSlot"
}

### visual_script.block.EventInputSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.block.EventOutputSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "call", 
    "setEditorData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.block.EventOutputSlot.call

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.EventOutputSlot"
}

### visual_script.block.EventOutputSlot.setEditorData

- Kind: method
- Signature: (self, editorData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.EventOutputSlot"
}

### visual_script.block.InitParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.block.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### visual_script.block.Meta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### visual_script.block.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Meta"
}

### visual_script.block.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Meta"
}

### visual_script.block.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Meta"
}

### visual_script.block.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Meta"
}

### visual_script.block.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Meta"
}

### visual_script.block.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Meta"
}

### visual_script.block.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Meta"
}

### visual_script.block.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.block.Meta"
}

### visual_script.block.Sequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Sequence", 
    "_abcoll.Sized", 
    "typing.Iterable", 
    "typing.Container"
  ]
}

### visual_script.block.buildStrKeysValue

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.block.makeResEditorData

- Kind: function
- Signature: (path, *extensions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.block.map

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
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

- visual_script.block.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.block.BLOCK_MODE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block._getInitParams (Runtime class dictionary)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block._getSlots (Runtime class dictionary)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block._writeLog (Runtime class dictionary)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block.blockId (Runtime class dictionary)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block.captionText (Runtime class dictionary)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block.onFinishScript (Runtime class dictionary)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block.onStartScript (Runtime class dictionary)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block.planName (Runtime class dictionary)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block.validate (Runtime class dictionary)
- visual_script.block.Block — DECLARES_METHOD → visual_script.block.Block.validateAllRequired (Runtime class dictionary)
- visual_script.block.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.block.DataInputSlot — DECLARES_METHOD → visual_script.block.DataInputSlot.getValue (Runtime class dictionary)
- visual_script.block.DataInputSlot — DECLARES_METHOD → visual_script.block.DataInputSlot.hasValue (Runtime class dictionary)
- visual_script.block.DataInputSlot — DECLARES_METHOD → visual_script.block.DataInputSlot.isConstValue (Runtime class dictionary)
- visual_script.block.DataInputSlot — DECLARES_METHOD → visual_script.block.DataInputSlot.setDefaultValue (Runtime class dictionary)
- visual_script.block.DataInputSlot — DECLARES_METHOD → visual_script.block.DataInputSlot.setEditorData (Runtime class dictionary)
- visual_script.block.DataInputSlot — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.block.DataOutputSlot — DECLARES_METHOD → visual_script.block.DataOutputSlot.setValue (Runtime class dictionary)
- visual_script.block.DataOutputSlot — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.block.EventInputSlot — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.block.EventOutputSlot — DECLARES_METHOD → visual_script.block.EventOutputSlot.call (Runtime class dictionary)
- visual_script.block.EventOutputSlot — DECLARES_METHOD → visual_script.block.EventOutputSlot.setEditorData (Runtime class dictionary)
- visual_script.block.EventOutputSlot — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.block.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.block.List — INHERITS → __builtin__.list (Runtime class __bases__)
- visual_script.block.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- visual_script.block.Meta — DECLARES_METHOD → visual_script.block.Meta.blockAspects (Runtime class dictionary)
- visual_script.block.Meta — DECLARES_METHOD → visual_script.block.Meta.blockCategory (Runtime class dictionary)
- visual_script.block.Meta — DECLARES_METHOD → visual_script.block.Meta.blockColor (Runtime class dictionary)
- visual_script.block.Meta — DECLARES_METHOD → visual_script.block.Meta.blockIcon (Runtime class dictionary)
- visual_script.block.Meta — DECLARES_METHOD → visual_script.block.Meta.blockModule (Runtime class dictionary)
- visual_script.block.Meta — DECLARES_METHOD → visual_script.block.Meta.blockName (Runtime class dictionary)
- visual_script.block.Meta — DECLARES_METHOD → visual_script.block.Meta.initParams (Runtime class dictionary)
- visual_script.block.Meta — DECLARES_METHOD → visual_script.block.Meta.mode (Runtime class dictionary)
- visual_script.block.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.block.Sequence — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- visual_script.block.Sequence — INHERITS → _abcoll.Sized (Runtime class __bases__)
- visual_script.block.Sequence — INHERITS → typing.Container (Runtime class __bases__)
- visual_script.block.Sequence — INHERITS → typing.Iterable (Runtime class __bases__)
- visual_script.block.map — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:54Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 48 relationships.
