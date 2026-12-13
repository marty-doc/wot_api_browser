# visual_script.entity_blocks runtime API

- Module: visual_script.entity_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:56Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### visual_script.entity_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "Block", 
    "BoardEntity", 
    "CreateApplicationPoint", 
    "CreateEntity", 
    "DestroyEntity", 
    "EDITOR_TYPE", 
    "EntityMeta", 
    "GetEntityId", 
    "GetEntityTransform", 
    "IS_CLIENT", 
    "InitParam", 
    "IsEntityDestroyed", 
    "IsEntityOfType", 
    "Math", 
    "Meta", 
    "SLOT_TYPE", 
    "Teleport", 
    "absolute_import", 
    "buildStrKeysValue", 
    "errorVScript", 
    "items", 
    "weakref"
  ]
}

### visual_script.entity_blocks.ASPECT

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

### visual_script.entity_blocks.Block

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

### visual_script.entity_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Block"
}

### visual_script.entity_blocks.BoardEntity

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
    "visual_script.entity_blocks.EntityMeta"
  ]
}

### visual_script.entity_blocks.BoardEntity._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.BoardEntity"
}

### visual_script.entity_blocks.BoardEntity.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.BoardEntity"
}

### visual_script.entity_blocks.CreateApplicationPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_execute", 
    "blockAspects", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.entity_blocks.EntityMeta"
  ]
}

### visual_script.entity_blocks.CreateApplicationPoint._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.CreateApplicationPoint"
}

### visual_script.entity_blocks.CreateApplicationPoint.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.CreateApplicationPoint"
}

### visual_script.entity_blocks.CreateApplicationPoint.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.CreateApplicationPoint"
}

### visual_script.entity_blocks.CreateEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_execute", 
    "blockAspects", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.entity_blocks.EntityMeta"
  ]
}

### visual_script.entity_blocks.CreateEntity._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.CreateEntity"
}

### visual_script.entity_blocks.CreateEntity.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.CreateEntity"
}

### visual_script.entity_blocks.CreateEntity.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.CreateEntity"
}

### visual_script.entity_blocks.DestroyEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.entity_blocks.EntityMeta"
  ]
}

### visual_script.entity_blocks.DestroyEntity._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.DestroyEntity"
}

### visual_script.entity_blocks.DestroyEntity.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.DestroyEntity"
}

### visual_script.entity_blocks.EDITOR_TYPE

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

### visual_script.entity_blocks.EntityMeta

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

### visual_script.entity_blocks.EntityMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.EntityMeta"
}

### visual_script.entity_blocks.EntityMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.EntityMeta"
}

### visual_script.entity_blocks.EntityMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.EntityMeta"
}

### visual_script.entity_blocks.GetEntityId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_exec"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.entity_blocks.EntityMeta"
  ]
}

### visual_script.entity_blocks.GetEntityId._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.GetEntityId"
}

### visual_script.entity_blocks.GetEntityTransform

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_exec"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.entity_blocks.EntityMeta"
  ]
}

### visual_script.entity_blocks.GetEntityTransform._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.GetEntityTransform"
}

### visual_script.entity_blocks.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script.entity_blocks.InitParam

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

### visual_script.entity_blocks.IsEntityDestroyed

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
    "visual_script.entity_blocks.EntityMeta"
  ]
}

### visual_script.entity_blocks.IsEntityDestroyed._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.IsEntityDestroyed"
}

### visual_script.entity_blocks.IsEntityDestroyed.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.IsEntityDestroyed"
}

### visual_script.entity_blocks.IsEntityOfType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_execute", 
    "_types", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.entity_blocks.EntityMeta"
  ]
}

### visual_script.entity_blocks.IsEntityOfType._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.IsEntityOfType"
}

### visual_script.entity_blocks.IsEntityOfType.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.IsEntityOfType"
}

### visual_script.entity_blocks.IsEntityOfType.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.IsEntityOfType"
}

### visual_script.entity_blocks.Meta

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

### visual_script.entity_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Meta"
}

### visual_script.entity_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Meta"
}

### visual_script.entity_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Meta"
}

### visual_script.entity_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Meta"
}

### visual_script.entity_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Meta"
}

### visual_script.entity_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Meta"
}

### visual_script.entity_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Meta"
}

### visual_script.entity_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Meta"
}

### visual_script.entity_blocks.SLOT_TYPE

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

### visual_script.entity_blocks.Teleport

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_exec", 
    "blockAspects", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.entity_blocks.EntityMeta"
  ]
}

### visual_script.entity_blocks.Teleport._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Teleport"
}

### visual_script.entity_blocks.Teleport.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Teleport"
}

### visual_script.entity_blocks.Teleport.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.entity_blocks.Teleport"
}

### visual_script.entity_blocks.buildStrKeysValue

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.entity_blocks.errorVScript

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

- visual_script.entity_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block._getSlots (Runtime class dictionary)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block._writeLog (Runtime class dictionary)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block.blockId (Runtime class dictionary)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block.captionText (Runtime class dictionary)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block.planName (Runtime class dictionary)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block.validate (Runtime class dictionary)
- visual_script.entity_blocks.Block — DECLARES_METHOD → visual_script.entity_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script.entity_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.entity_blocks.BoardEntity — DECLARES_METHOD → visual_script.entity_blocks.BoardEntity._exec (Runtime class dictionary)
- visual_script.entity_blocks.BoardEntity — DECLARES_METHOD → visual_script.entity_blocks.BoardEntity.blockAspects (Runtime class dictionary)
- visual_script.entity_blocks.BoardEntity — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.entity_blocks.BoardEntity — INHERITS → visual_script.entity_blocks.EntityMeta (Runtime class __bases__)
- visual_script.entity_blocks.CreateApplicationPoint — DECLARES_METHOD → visual_script.entity_blocks.CreateApplicationPoint._execute (Runtime class dictionary)
- visual_script.entity_blocks.CreateApplicationPoint — DECLARES_METHOD → visual_script.entity_blocks.CreateApplicationPoint.blockAspects (Runtime class dictionary)
- visual_script.entity_blocks.CreateApplicationPoint — DECLARES_METHOD → visual_script.entity_blocks.CreateApplicationPoint.validate (Runtime class dictionary)
- visual_script.entity_blocks.CreateApplicationPoint — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.entity_blocks.CreateApplicationPoint — INHERITS → visual_script.entity_blocks.EntityMeta (Runtime class __bases__)
- visual_script.entity_blocks.CreateEntity — DECLARES_METHOD → visual_script.entity_blocks.CreateEntity._execute (Runtime class dictionary)
- visual_script.entity_blocks.CreateEntity — DECLARES_METHOD → visual_script.entity_blocks.CreateEntity.blockAspects (Runtime class dictionary)
- visual_script.entity_blocks.CreateEntity — DECLARES_METHOD → visual_script.entity_blocks.CreateEntity.validate (Runtime class dictionary)
- visual_script.entity_blocks.CreateEntity — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.entity_blocks.CreateEntity — INHERITS → visual_script.entity_blocks.EntityMeta (Runtime class __bases__)
- visual_script.entity_blocks.DestroyEntity — DECLARES_METHOD → visual_script.entity_blocks.DestroyEntity._execute (Runtime class dictionary)
- visual_script.entity_blocks.DestroyEntity — DECLARES_METHOD → visual_script.entity_blocks.DestroyEntity.blockAspects (Runtime class dictionary)
- visual_script.entity_blocks.DestroyEntity — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.entity_blocks.DestroyEntity — INHERITS → visual_script.entity_blocks.EntityMeta (Runtime class __bases__)
- visual_script.entity_blocks.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.entity_blocks.EntityMeta — DECLARES_METHOD → visual_script.entity_blocks.EntityMeta.blockCategory (Runtime class dictionary)
- visual_script.entity_blocks.EntityMeta — DECLARES_METHOD → visual_script.entity_blocks.EntityMeta.blockColor (Runtime class dictionary)
- visual_script.entity_blocks.EntityMeta — DECLARES_METHOD → visual_script.entity_blocks.EntityMeta.blockIcon (Runtime class dictionary)
- visual_script.entity_blocks.EntityMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.entity_blocks.GetEntityId — DECLARES_METHOD → visual_script.entity_blocks.GetEntityId._exec (Runtime class dictionary)
- visual_script.entity_blocks.GetEntityId — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.entity_blocks.GetEntityId — INHERITS → visual_script.entity_blocks.EntityMeta (Runtime class __bases__)
- visual_script.entity_blocks.GetEntityTransform — DECLARES_METHOD → visual_script.entity_blocks.GetEntityTransform._exec (Runtime class dictionary)
- visual_script.entity_blocks.GetEntityTransform — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.entity_blocks.GetEntityTransform — INHERITS → visual_script.entity_blocks.EntityMeta (Runtime class __bases__)
- visual_script.entity_blocks.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.entity_blocks.IsEntityDestroyed — DECLARES_METHOD → visual_script.entity_blocks.IsEntityDestroyed._exec (Runtime class dictionary)
- visual_script.entity_blocks.IsEntityDestroyed — DECLARES_METHOD → visual_script.entity_blocks.IsEntityDestroyed.blockAspects (Runtime class dictionary)
- visual_script.entity_blocks.IsEntityDestroyed — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.entity_blocks.IsEntityDestroyed — INHERITS → visual_script.entity_blocks.EntityMeta (Runtime class __bases__)
- visual_script.entity_blocks.IsEntityOfType — DECLARES_METHOD → visual_script.entity_blocks.IsEntityOfType._execute (Runtime class dictionary)
- visual_script.entity_blocks.IsEntityOfType — DECLARES_METHOD → visual_script.entity_blocks.IsEntityOfType.captionText (Runtime class dictionary)
- visual_script.entity_blocks.IsEntityOfType — DECLARES_METHOD → visual_script.entity_blocks.IsEntityOfType.initParams (Runtime class dictionary)
- visual_script.entity_blocks.IsEntityOfType — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.entity_blocks.IsEntityOfType — INHERITS → visual_script.entity_blocks.EntityMeta (Runtime class __bases__)
- visual_script.entity_blocks.Meta — DECLARES_METHOD → visual_script.entity_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script.entity_blocks.Meta — DECLARES_METHOD → visual_script.entity_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script.entity_blocks.Meta — DECLARES_METHOD → visual_script.entity_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script.entity_blocks.Meta — DECLARES_METHOD → visual_script.entity_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script.entity_blocks.Meta — DECLARES_METHOD → visual_script.entity_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script.entity_blocks.Meta — DECLARES_METHOD → visual_script.entity_blocks.Meta.blockName (Runtime class dictionary)
- visual_script.entity_blocks.Meta — DECLARES_METHOD → visual_script.entity_blocks.Meta.initParams (Runtime class dictionary)
- visual_script.entity_blocks.Meta — DECLARES_METHOD → visual_script.entity_blocks.Meta.mode (Runtime class dictionary)
- visual_script.entity_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.entity_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.entity_blocks.Teleport — DECLARES_METHOD → visual_script.entity_blocks.Teleport._exec (Runtime class dictionary)
- visual_script.entity_blocks.Teleport — DECLARES_METHOD → visual_script.entity_blocks.Teleport.blockAspects (Runtime class dictionary)
- visual_script.entity_blocks.Teleport — DECLARES_METHOD → visual_script.entity_blocks.Teleport.validate (Runtime class dictionary)
- visual_script.entity_blocks.Teleport — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.entity_blocks.Teleport — INHERITS → visual_script.entity_blocks.EntityMeta (Runtime class __bases__)
- visual_script.entity_blocks — IMPORTS → BigWorld (Runtime module namespace reference)
- visual_script.entity_blocks — IMPORTS → Math (Runtime module namespace reference)
- visual_script.entity_blocks — IMPORTS → items (Runtime module namespace reference)
- visual_script.entity_blocks — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:56Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 76 relationships.
