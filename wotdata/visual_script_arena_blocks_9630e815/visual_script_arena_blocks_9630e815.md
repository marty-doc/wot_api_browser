# visual_script.arena_blocks runtime API

- Module: visual_script.arena_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:53Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### visual_script.arena_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ASPECT", 
    "ArenaMeta", 
    "Block", 
    "EDITOR_TYPE", 
    "GetDataFromStorageBase", 
    "GetFlyDirection", 
    "GetUDOByNameBase", 
    "InitParam", 
    "Math", 
    "Meta", 
    "SLOT_TYPE", 
    "SoftException", 
    "absolute_import", 
    "arrayOf", 
    "buildStrKeysValue", 
    "errorVScript"
  ]
}

### visual_script.arena_blocks.ASPECT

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

### visual_script.arena_blocks.ArenaMeta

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

### visual_script.arena_blocks.ArenaMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.ArenaMeta"
}

### visual_script.arena_blocks.ArenaMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.ArenaMeta"
}

### visual_script.arena_blocks.ArenaMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.ArenaMeta"
}

### visual_script.arena_blocks.Block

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

### visual_script.arena_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Block"
}

### visual_script.arena_blocks.EDITOR_TYPE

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

### visual_script.arena_blocks.GetDataFromStorageBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_exec", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### visual_script.arena_blocks.GetDataFromStorageBase._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.GetDataFromStorageBase"
}

### visual_script.arena_blocks.GetDataFromStorageBase.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.GetDataFromStorageBase"
}

### visual_script.arena_blocks.GetFlyDirection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_exec", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

### visual_script.arena_blocks.GetFlyDirection._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.GetFlyDirection"
}

### visual_script.arena_blocks.GetFlyDirection.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.GetFlyDirection"
}

### visual_script.arena_blocks.GetUDOByNameBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### visual_script.arena_blocks.GetUDOByNameBase._allValidUDOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.GetUDOByNameBase"
}

### visual_script.arena_blocks.GetUDOByNameBase._getAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.GetUDOByNameBase"
}

### visual_script.arena_blocks.GetUDOByNameBase._getFirst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.GetUDOByNameBase"
}

### visual_script.arena_blocks.GetUDOByNameBase._getUDOsOfType

- Kind: method
- Signature: (self, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.GetUDOByNameBase"
}

### visual_script.arena_blocks.GetUDOByNameBase.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.GetUDOByNameBase"
}

### visual_script.arena_blocks.GetUDOByNameBase.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.GetUDOByNameBase"
}

### visual_script.arena_blocks.GetUDOByNameBase.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.GetUDOByNameBase"
}

### visual_script.arena_blocks.InitParam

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

### visual_script.arena_blocks.Meta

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

### visual_script.arena_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Meta"
}

### visual_script.arena_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Meta"
}

### visual_script.arena_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Meta"
}

### visual_script.arena_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Meta"
}

### visual_script.arena_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Meta"
}

### visual_script.arena_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Meta"
}

### visual_script.arena_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Meta"
}

### visual_script.arena_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.arena_blocks.Meta"
}

### visual_script.arena_blocks.SLOT_TYPE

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

### visual_script.arena_blocks.SoftException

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

### visual_script.arena_blocks.arrayOf

- Kind: function
- Signature: (slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.arena_blocks.buildStrKeysValue

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.arena_blocks.errorVScript

- Kind: function
- Signature: (owner, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script.arena_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.arena_blocks.ArenaMeta — DECLARES_METHOD → visual_script.arena_blocks.ArenaMeta.blockCategory (Runtime class dictionary)
- visual_script.arena_blocks.ArenaMeta — DECLARES_METHOD → visual_script.arena_blocks.ArenaMeta.blockColor (Runtime class dictionary)
- visual_script.arena_blocks.ArenaMeta — DECLARES_METHOD → visual_script.arena_blocks.ArenaMeta.blockIcon (Runtime class dictionary)
- visual_script.arena_blocks.ArenaMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block._getSlots (Runtime class dictionary)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block._writeLog (Runtime class dictionary)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block.blockId (Runtime class dictionary)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block.captionText (Runtime class dictionary)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block.planName (Runtime class dictionary)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block.validate (Runtime class dictionary)
- visual_script.arena_blocks.Block — DECLARES_METHOD → visual_script.arena_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script.arena_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.arena_blocks.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.arena_blocks.GetDataFromStorageBase — DECLARES_METHOD → visual_script.arena_blocks.GetDataFromStorageBase._exec (Runtime class dictionary)
- visual_script.arena_blocks.GetDataFromStorageBase — DECLARES_METHOD → visual_script.arena_blocks.GetDataFromStorageBase.initParams (Runtime class dictionary)
- visual_script.arena_blocks.GetDataFromStorageBase — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script.arena_blocks.GetDataFromStorageBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.arena_blocks.GetFlyDirection — DECLARES_METHOD → visual_script.arena_blocks.GetFlyDirection._exec (Runtime class dictionary)
- visual_script.arena_blocks.GetFlyDirection — DECLARES_METHOD → visual_script.arena_blocks.GetFlyDirection.blockAspects (Runtime class dictionary)
- visual_script.arena_blocks.GetFlyDirection — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script.arena_blocks.GetFlyDirection — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.arena_blocks.GetUDOByNameBase — DECLARES_METHOD → visual_script.arena_blocks.GetUDOByNameBase._allValidUDOs (Runtime class dictionary)
- visual_script.arena_blocks.GetUDOByNameBase — DECLARES_METHOD → visual_script.arena_blocks.GetUDOByNameBase._getAll (Runtime class dictionary)
- visual_script.arena_blocks.GetUDOByNameBase — DECLARES_METHOD → visual_script.arena_blocks.GetUDOByNameBase._getFirst (Runtime class dictionary)
- visual_script.arena_blocks.GetUDOByNameBase — DECLARES_METHOD → visual_script.arena_blocks.GetUDOByNameBase._getUDOsOfType (Runtime class dictionary)
- visual_script.arena_blocks.GetUDOByNameBase — DECLARES_METHOD → visual_script.arena_blocks.GetUDOByNameBase.blockIcon (Runtime class dictionary)
- visual_script.arena_blocks.GetUDOByNameBase — DECLARES_METHOD → visual_script.arena_blocks.GetUDOByNameBase.captionText (Runtime class dictionary)
- visual_script.arena_blocks.GetUDOByNameBase — DECLARES_METHOD → visual_script.arena_blocks.GetUDOByNameBase.initParams (Runtime class dictionary)
- visual_script.arena_blocks.GetUDOByNameBase — INHERITS → visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script.arena_blocks.GetUDOByNameBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.arena_blocks.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.arena_blocks.Meta — DECLARES_METHOD → visual_script.arena_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script.arena_blocks.Meta — DECLARES_METHOD → visual_script.arena_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script.arena_blocks.Meta — DECLARES_METHOD → visual_script.arena_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script.arena_blocks.Meta — DECLARES_METHOD → visual_script.arena_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script.arena_blocks.Meta — DECLARES_METHOD → visual_script.arena_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script.arena_blocks.Meta — DECLARES_METHOD → visual_script.arena_blocks.Meta.blockName (Runtime class dictionary)
- visual_script.arena_blocks.Meta — DECLARES_METHOD → visual_script.arena_blocks.Meta.initParams (Runtime class dictionary)
- visual_script.arena_blocks.Meta — DECLARES_METHOD → visual_script.arena_blocks.Meta.mode (Runtime class dictionary)
- visual_script.arena_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.arena_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.arena_blocks.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- visual_script.arena_blocks — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:53Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 53 relationships.
