# visual_script.vehicle_blocks runtime API

- Module: visual_script.vehicle_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:58Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### visual_script.vehicle_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "EDITOR_TYPE", 
    "GetVehicleFilterName", 
    "GetVehicleId", 
    "GetVehicleOutfitId", 
    "GetVehicleOutfitLevel", 
    "InitParam", 
    "Meta", 
    "NULL_ENTITY_ID", 
    "SLOT_TYPE", 
    "VehicleEventsMeta", 
    "VehicleMeta", 
    "absolute_import", 
    "errorVScript", 
    "getVehicleFilters", 
    "typing"
  ]
}

### visual_script.vehicle_blocks.ASPECT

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

### visual_script.vehicle_blocks.Block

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

### visual_script.vehicle_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

### visual_script.vehicle_blocks.EDITOR_TYPE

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

### visual_script.vehicle_blocks.GetVehicleFilterName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "blockAspects", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script.vehicle_blocks.GetVehicleFilterName.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.GetVehicleFilterName"
}

### visual_script.vehicle_blocks.GetVehicleFilterName.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.GetVehicleFilterName"
}

### visual_script.vehicle_blocks.GetVehicleFilterName.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.GetVehicleFilterName"
}

### visual_script.vehicle_blocks.GetVehicleId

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
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script.vehicle_blocks.GetVehicleId._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.GetVehicleId"
}

### visual_script.vehicle_blocks.GetVehicleOutfitId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getData"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script.vehicle_blocks.GetVehicleOutfitId._getData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.GetVehicleOutfitId"
}

### visual_script.vehicle_blocks.GetVehicleOutfitLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getLevel"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script.vehicle_blocks.GetVehicleOutfitLevel._getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.GetVehicleOutfitLevel"
}

### visual_script.vehicle_blocks.InitParam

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

### visual_script.vehicle_blocks.Meta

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

### visual_script.vehicle_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

### visual_script.vehicle_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

### visual_script.vehicle_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

### visual_script.vehicle_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

### visual_script.vehicle_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

### visual_script.vehicle_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

### visual_script.vehicle_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

### visual_script.vehicle_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

### visual_script.vehicle_blocks.NULL_ENTITY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### visual_script.vehicle_blocks.SLOT_TYPE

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

### visual_script.vehicle_blocks.VehicleEventsMeta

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

### visual_script.vehicle_blocks.VehicleEventsMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.VehicleEventsMeta"
}

### visual_script.vehicle_blocks.VehicleEventsMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.VehicleEventsMeta"
}

### visual_script.vehicle_blocks.VehicleEventsMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.VehicleEventsMeta"
}

### visual_script.vehicle_blocks.VehicleMeta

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

### visual_script.vehicle_blocks.VehicleMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.VehicleMeta"
}

### visual_script.vehicle_blocks.VehicleMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.VehicleMeta"
}

### visual_script.vehicle_blocks.VehicleMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.vehicle_blocks.VehicleMeta"
}

### visual_script.vehicle_blocks.errorVScript

- Kind: function
- Signature: (owner, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.vehicle_blocks.getVehicleFilters

- Kind: function
- Signature: ()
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

- visual_script.vehicle_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block._getSlots (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block._writeLog (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block.blockId (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block.captionText (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block.planName (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block.validate (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — DECLARES_METHOD → visual_script.vehicle_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script.vehicle_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.vehicle_blocks.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleFilterName — DECLARES_METHOD → visual_script.vehicle_blocks.GetVehicleFilterName.blockAspects (Runtime class dictionary)
- visual_script.vehicle_blocks.GetVehicleFilterName — DECLARES_METHOD → visual_script.vehicle_blocks.GetVehicleFilterName.captionText (Runtime class dictionary)
- visual_script.vehicle_blocks.GetVehicleFilterName — DECLARES_METHOD → visual_script.vehicle_blocks.GetVehicleFilterName.initParams (Runtime class dictionary)
- visual_script.vehicle_blocks.GetVehicleFilterName — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleFilterName — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleId — DECLARES_METHOD → visual_script.vehicle_blocks.GetVehicleId._exec (Runtime class dictionary)
- visual_script.vehicle_blocks.GetVehicleId — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleId — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleOutfitId — DECLARES_METHOD → visual_script.vehicle_blocks.GetVehicleOutfitId._getData (Runtime class dictionary)
- visual_script.vehicle_blocks.GetVehicleOutfitId — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleOutfitId — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleOutfitLevel — DECLARES_METHOD → visual_script.vehicle_blocks.GetVehicleOutfitLevel._getLevel (Runtime class dictionary)
- visual_script.vehicle_blocks.GetVehicleOutfitLevel — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleOutfitLevel — INHERITS → visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_blocks.Meta — DECLARES_METHOD → visual_script.vehicle_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script.vehicle_blocks.Meta — DECLARES_METHOD → visual_script.vehicle_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script.vehicle_blocks.Meta — DECLARES_METHOD → visual_script.vehicle_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script.vehicle_blocks.Meta — DECLARES_METHOD → visual_script.vehicle_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script.vehicle_blocks.Meta — DECLARES_METHOD → visual_script.vehicle_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script.vehicle_blocks.Meta — DECLARES_METHOD → visual_script.vehicle_blocks.Meta.blockName (Runtime class dictionary)
- visual_script.vehicle_blocks.Meta — DECLARES_METHOD → visual_script.vehicle_blocks.Meta.initParams (Runtime class dictionary)
- visual_script.vehicle_blocks.Meta — DECLARES_METHOD → visual_script.vehicle_blocks.Meta.mode (Runtime class dictionary)
- visual_script.vehicle_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_blocks.VehicleEventsMeta — DECLARES_METHOD → visual_script.vehicle_blocks.VehicleEventsMeta.blockCategory (Runtime class dictionary)
- visual_script.vehicle_blocks.VehicleEventsMeta — DECLARES_METHOD → visual_script.vehicle_blocks.VehicleEventsMeta.blockColor (Runtime class dictionary)
- visual_script.vehicle_blocks.VehicleEventsMeta — DECLARES_METHOD → visual_script.vehicle_blocks.VehicleEventsMeta.blockIcon (Runtime class dictionary)
- visual_script.vehicle_blocks.VehicleEventsMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.vehicle_blocks.VehicleMeta — DECLARES_METHOD → visual_script.vehicle_blocks.VehicleMeta.blockCategory (Runtime class dictionary)
- visual_script.vehicle_blocks.VehicleMeta — DECLARES_METHOD → visual_script.vehicle_blocks.VehicleMeta.blockColor (Runtime class dictionary)
- visual_script.vehicle_blocks.VehicleMeta — DECLARES_METHOD → visual_script.vehicle_blocks.VehicleMeta.blockIcon (Runtime class dictionary)
- visual_script.vehicle_blocks.VehicleMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.vehicle_blocks — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:58Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 53 relationships.
