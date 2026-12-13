# visual_script_client.triggers_blocks runtime API

- Module: visual_script_client.triggers_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:03Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### visual_script_client.triggers_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "Block", 
    "IS_VS_EDITOR", 
    "Meta", 
    "SLOT_TYPE", 
    "TriggerExternal", 
    "TriggerMeta", 
    "absolute_import"
  ]
}

### visual_script_client.triggers_blocks.ASPECT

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

### visual_script_client.triggers_blocks.Block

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

### visual_script_client.triggers_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Block"
}

### visual_script_client.triggers_blocks.IS_VS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script_client.triggers_blocks.Meta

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

### visual_script_client.triggers_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Meta"
}

### visual_script_client.triggers_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Meta"
}

### visual_script_client.triggers_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Meta"
}

### visual_script_client.triggers_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Meta"
}

### visual_script_client.triggers_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Meta"
}

### visual_script_client.triggers_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Meta"
}

### visual_script_client.triggers_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Meta"
}

### visual_script_client.triggers_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.Meta"
}

### visual_script_client.triggers_blocks.SLOT_TYPE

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

### visual_script_client.triggers_blocks.TriggerExternal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_onSubscribe", 
    "_onTrigger", 
    "_onUnsubscribe", 
    "isActive", 
    "onFinishScript", 
    "onStartScript", 
    "setActive", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.triggers_blocks.TriggerMeta"
  ]
}

### visual_script_client.triggers_blocks.TriggerExternal._onSubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.TriggerExternal"
}

### visual_script_client.triggers_blocks.TriggerExternal._onTrigger

- Kind: method
- Signature: (self, eventId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.TriggerExternal"
}

### visual_script_client.triggers_blocks.TriggerExternal._onUnsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.TriggerExternal"
}

### visual_script_client.triggers_blocks.TriggerExternal.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.TriggerExternal"
}

### visual_script_client.triggers_blocks.TriggerExternal.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.TriggerExternal"
}

### visual_script_client.triggers_blocks.TriggerExternal.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.TriggerExternal"
}

### visual_script_client.triggers_blocks.TriggerExternal.setActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.TriggerExternal"
}

### visual_script_client.triggers_blocks.TriggerExternal.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.TriggerExternal"
}

### visual_script_client.triggers_blocks.TriggerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### visual_script_client.triggers_blocks.TriggerMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.TriggerMeta"
}

### visual_script_client.triggers_blocks.TriggerMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.TriggerMeta"
}

### visual_script_client.triggers_blocks.TriggerMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.TriggerMeta"
}

### visual_script_client.triggers_blocks.TriggerMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.triggers_blocks.TriggerMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script_client.triggers_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — DECLARES_METHOD → visual_script_client.triggers_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.triggers_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.triggers_blocks.Meta — DECLARES_METHOD → visual_script_client.triggers_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.triggers_blocks.Meta — DECLARES_METHOD → visual_script_client.triggers_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.triggers_blocks.Meta — DECLARES_METHOD → visual_script_client.triggers_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.triggers_blocks.Meta — DECLARES_METHOD → visual_script_client.triggers_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.triggers_blocks.Meta — DECLARES_METHOD → visual_script_client.triggers_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.triggers_blocks.Meta — DECLARES_METHOD → visual_script_client.triggers_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.triggers_blocks.Meta — DECLARES_METHOD → visual_script_client.triggers_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.triggers_blocks.Meta — DECLARES_METHOD → visual_script_client.triggers_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.triggers_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.triggers_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.triggers_blocks.TriggerExternal — DECLARES_METHOD → visual_script_client.triggers_blocks.TriggerExternal._onSubscribe (Runtime class dictionary)
- visual_script_client.triggers_blocks.TriggerExternal — DECLARES_METHOD → visual_script_client.triggers_blocks.TriggerExternal._onTrigger (Runtime class dictionary)
- visual_script_client.triggers_blocks.TriggerExternal — DECLARES_METHOD → visual_script_client.triggers_blocks.TriggerExternal._onUnsubscribe (Runtime class dictionary)
- visual_script_client.triggers_blocks.TriggerExternal — DECLARES_METHOD → visual_script_client.triggers_blocks.TriggerExternal.isActive (Runtime class dictionary)
- visual_script_client.triggers_blocks.TriggerExternal — DECLARES_METHOD → visual_script_client.triggers_blocks.TriggerExternal.onFinishScript (Runtime class dictionary)
- visual_script_client.triggers_blocks.TriggerExternal — DECLARES_METHOD → visual_script_client.triggers_blocks.TriggerExternal.onStartScript (Runtime class dictionary)
- visual_script_client.triggers_blocks.TriggerExternal — DECLARES_METHOD → visual_script_client.triggers_blocks.TriggerExternal.setActive (Runtime class dictionary)
- visual_script_client.triggers_blocks.TriggerExternal — DECLARES_METHOD → visual_script_client.triggers_blocks.TriggerExternal.validate (Runtime class dictionary)
- visual_script_client.triggers_blocks.TriggerExternal — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.triggers_blocks.TriggerExternal — INHERITS → visual_script_client.triggers_blocks.TriggerMeta (Runtime class __bases__)
- visual_script_client.triggers_blocks.TriggerMeta — DECLARES_METHOD → visual_script_client.triggers_blocks.TriggerMeta.blockAspects (Runtime class dictionary)
- visual_script_client.triggers_blocks.TriggerMeta — DECLARES_METHOD → visual_script_client.triggers_blocks.TriggerMeta.blockCategory (Runtime class dictionary)
- visual_script_client.triggers_blocks.TriggerMeta — DECLARES_METHOD → visual_script_client.triggers_blocks.TriggerMeta.blockColor (Runtime class dictionary)
- visual_script_client.triggers_blocks.TriggerMeta — DECLARES_METHOD → visual_script_client.triggers_blocks.TriggerMeta.blockIcon (Runtime class dictionary)
- visual_script_client.triggers_blocks.TriggerMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.triggers_blocks — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:03Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 44 relationships.
