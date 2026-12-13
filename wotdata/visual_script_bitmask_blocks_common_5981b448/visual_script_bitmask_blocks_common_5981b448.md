# visual_script.bitmask_blocks_common runtime API

- Module: visual_script.bitmask_blocks_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:54Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### visual_script.bitmask_blocks_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BLOCK_MODE", 
    "BitMaskBase", 
    "BitMaskMeta", 
    "BitwiseOperationBase", 
    "Block", 
    "EDITOR_TYPE", 
    "InitParam", 
    "Meta", 
    "SLOT_TYPE", 
    "absolute_import", 
    "buildStrKeysValue", 
    "errorVScript", 
    "long", 
    "viewitems", 
    "xrange"
  ]
}

### visual_script.bitmask_blocks_common.BLOCK_MODE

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

### visual_script.bitmask_blocks_common.BitMaskBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_MASK_TYPES", 
    "_addInputNode", 
    "_getValue", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.bitmask_blocks_common.BitMaskMeta"
  ]
}

### visual_script.bitmask_blocks_common.BitMaskBase._addInputNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.BitMaskBase"
}

### visual_script.bitmask_blocks_common.BitMaskBase._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.BitMaskBase"
}

### visual_script.bitmask_blocks_common.BitMaskBase.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.BitMaskBase"
}

### visual_script.bitmask_blocks_common.BitMaskMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script.bitmask_blocks_common.BitMaskMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.BitMaskMeta"
}

### visual_script.bitmask_blocks_common.BitMaskMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.BitMaskMeta"
}

### visual_script.bitmask_blocks_common.BitMaskMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.BitMaskMeta"
}

### visual_script.bitmask_blocks_common.BitwiseOperationBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_addInputNode", 
    "_addOutputNode", 
    "_getValue", 
    "_maskValues", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.bitmask_blocks_common.BitMaskMeta"
  ]
}

### visual_script.bitmask_blocks_common.BitwiseOperationBase._addInputNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.BitwiseOperationBase"
}

### visual_script.bitmask_blocks_common.BitwiseOperationBase._addOutputNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.BitwiseOperationBase"
}

### visual_script.bitmask_blocks_common.BitwiseOperationBase._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.BitwiseOperationBase"
}

### visual_script.bitmask_blocks_common.BitwiseOperationBase._maskValues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.bitmask_blocks_common.BitwiseOperationBase"
}

### visual_script.bitmask_blocks_common.BitwiseOperationBase.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.BitwiseOperationBase"
}

### visual_script.bitmask_blocks_common.BitwiseOperationBase.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.BitwiseOperationBase"
}

### visual_script.bitmask_blocks_common.Block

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

### visual_script.bitmask_blocks_common.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.EDITOR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### visual_script.bitmask_blocks_common.InitParam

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

### visual_script.bitmask_blocks_common.Meta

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

### visual_script.bitmask_blocks_common.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

### visual_script.bitmask_blocks_common.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

### visual_script.bitmask_blocks_common.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

### visual_script.bitmask_blocks_common.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

### visual_script.bitmask_blocks_common.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

### visual_script.bitmask_blocks_common.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

### visual_script.bitmask_blocks_common.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

### visual_script.bitmask_blocks_common.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

### visual_script.bitmask_blocks_common.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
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

### visual_script.bitmask_blocks_common.buildStrKeysValue

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.bitmask_blocks_common.errorVScript

- Kind: function
- Signature: (owner, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.bitmask_blocks_common.long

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
  "attribute_count": 57, 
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

### visual_script.bitmask_blocks_common.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.bitmask_blocks_common.xrange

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

- visual_script.bitmask_blocks_common.BLOCK_MODE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.bitmask_blocks_common.BitMaskBase — DECLARES_METHOD → visual_script.bitmask_blocks_common.BitMaskBase._addInputNode (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitMaskBase — DECLARES_METHOD → visual_script.bitmask_blocks_common.BitMaskBase._getValue (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitMaskBase — DECLARES_METHOD → visual_script.bitmask_blocks_common.BitMaskBase.initParams (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitMaskBase — INHERITS → visual_script.bitmask_blocks_common.BitMaskMeta (Runtime class __bases__)
- visual_script.bitmask_blocks_common.BitMaskBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.bitmask_blocks_common.BitMaskMeta — DECLARES_METHOD → visual_script.bitmask_blocks_common.BitMaskMeta.blockCategory (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitMaskMeta — DECLARES_METHOD → visual_script.bitmask_blocks_common.BitMaskMeta.blockColor (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitMaskMeta — DECLARES_METHOD → visual_script.bitmask_blocks_common.BitMaskMeta.blockIcon (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitMaskMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.bitmask_blocks_common.BitwiseOperationBase — DECLARES_METHOD → visual_script.bitmask_blocks_common.BitwiseOperationBase._addInputNode (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitwiseOperationBase — DECLARES_METHOD → visual_script.bitmask_blocks_common.BitwiseOperationBase._addOutputNode (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitwiseOperationBase — DECLARES_METHOD → visual_script.bitmask_blocks_common.BitwiseOperationBase._getValue (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitwiseOperationBase — DECLARES_METHOD → visual_script.bitmask_blocks_common.BitwiseOperationBase.initParams (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitwiseOperationBase — DECLARES_METHOD → visual_script.bitmask_blocks_common.BitwiseOperationBase.mode (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitwiseOperationBase — DECLARES_PROPERTY → visual_script.bitmask_blocks_common.BitwiseOperationBase._maskValues (Runtime property descriptor)
- visual_script.bitmask_blocks_common.BitwiseOperationBase — INHERITS → visual_script.bitmask_blocks_common.BitMaskMeta (Runtime class __bases__)
- visual_script.bitmask_blocks_common.BitwiseOperationBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block._getInitParams (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block._getSlots (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block._writeLog (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block.blockId (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block.captionText (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block.onFinishScript (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block.onStartScript (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block.planName (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block.validate (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — DECLARES_METHOD → visual_script.bitmask_blocks_common.Block.validateAllRequired (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.bitmask_blocks_common.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.bitmask_blocks_common.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.bitmask_blocks_common.Meta — DECLARES_METHOD → visual_script.bitmask_blocks_common.Meta.blockAspects (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Meta — DECLARES_METHOD → visual_script.bitmask_blocks_common.Meta.blockCategory (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Meta — DECLARES_METHOD → visual_script.bitmask_blocks_common.Meta.blockColor (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Meta — DECLARES_METHOD → visual_script.bitmask_blocks_common.Meta.blockIcon (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Meta — DECLARES_METHOD → visual_script.bitmask_blocks_common.Meta.blockModule (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Meta — DECLARES_METHOD → visual_script.bitmask_blocks_common.Meta.blockName (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Meta — DECLARES_METHOD → visual_script.bitmask_blocks_common.Meta.initParams (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Meta — DECLARES_METHOD → visual_script.bitmask_blocks_common.Meta.mode (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.bitmask_blocks_common.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.bitmask_blocks_common.long — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.bitmask_blocks_common.xrange — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:54Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 49 relationships.
