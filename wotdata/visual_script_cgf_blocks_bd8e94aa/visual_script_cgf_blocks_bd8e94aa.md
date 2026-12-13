# visual_script.cgf_blocks runtime API

- Module: visual_script.cgf_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:54Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### visual_script.cgf_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "CGFMeta", 
    "GameObjectWrapper", 
    "GetEntityGameObject", 
    "GetPrefabsByVehicleFilter", 
    "Meta", 
    "PrefabsToVehFilter", 
    "SLOT_TYPE", 
    "VScriptStruct", 
    "VScriptStructField", 
    "absolute_import", 
    "arrayOf", 
    "getVehicleFilters", 
    "typing", 
    "weakref"
  ]
}

### visual_script.cgf_blocks.ASPECT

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

### visual_script.cgf_blocks.Block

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

### visual_script.cgf_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.CGFMeta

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

### visual_script.cgf_blocks.CGFMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.CGFMeta"
}

### visual_script.cgf_blocks.CGFMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.CGFMeta"
}

### visual_script.cgf_blocks.CGFMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.CGFMeta"
}

### visual_script.cgf_blocks.CGFMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.CGFMeta"
}

### visual_script.cgf_blocks.GameObjectWrapper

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

### visual_script.cgf_blocks.GetEntityGameObject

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
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

### visual_script.cgf_blocks.GetEntityGameObject._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.GetEntityGameObject"
}

### visual_script.cgf_blocks.GetPrefabsByVehicleFilter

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
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

### visual_script.cgf_blocks.GetPrefabsByVehicleFilter._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.GetPrefabsByVehicleFilter"
}

### visual_script.cgf_blocks.GetPrefabsByVehicleFilter.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.GetPrefabsByVehicleFilter"
}

### visual_script.cgf_blocks.GetPrefabsByVehicleFilter.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.GetPrefabsByVehicleFilter"
}

### visual_script.cgf_blocks.Meta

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

### visual_script.cgf_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

### visual_script.cgf_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

### visual_script.cgf_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

### visual_script.cgf_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

### visual_script.cgf_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

### visual_script.cgf_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

### visual_script.cgf_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

### visual_script.cgf_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

### visual_script.cgf_blocks.PrefabsToVehFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "filter", 
    "prefabs", 
    "vs_aspects", 
    "vs_fields"
  ], 
  "bases": [
    "visual_script.type.VScriptStruct"
  ]
}

### visual_script.cgf_blocks.PrefabsToVehFilter.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.PrefabsToVehFilter"
}

### visual_script.cgf_blocks.SLOT_TYPE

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

### visual_script.cgf_blocks.VScriptStruct

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_fields", 
    "vs_module", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.cgf_blocks.VScriptStruct.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.VScriptStruct"
}

### visual_script.cgf_blocks.VScriptStruct.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.VScriptStruct"
}

### visual_script.cgf_blocks.VScriptStruct.vs_module

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.VScriptStruct"
}

### visual_script.cgf_blocks.VScriptStruct.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.cgf_blocks.VScriptStruct"
}

### visual_script.cgf_blocks.VScriptStructField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.cgf_blocks.arrayOf

- Kind: function
- Signature: (slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.cgf_blocks.getVehicleFilters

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

- visual_script.cgf_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block._getSlots (Runtime class dictionary)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block._writeLog (Runtime class dictionary)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block.blockId (Runtime class dictionary)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block.captionText (Runtime class dictionary)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block.planName (Runtime class dictionary)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block.validate (Runtime class dictionary)
- visual_script.cgf_blocks.Block — DECLARES_METHOD → visual_script.cgf_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script.cgf_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.cgf_blocks.CGFMeta — DECLARES_METHOD → visual_script.cgf_blocks.CGFMeta.blockAspects (Runtime class dictionary)
- visual_script.cgf_blocks.CGFMeta — DECLARES_METHOD → visual_script.cgf_blocks.CGFMeta.blockCategory (Runtime class dictionary)
- visual_script.cgf_blocks.CGFMeta — DECLARES_METHOD → visual_script.cgf_blocks.CGFMeta.blockColor (Runtime class dictionary)
- visual_script.cgf_blocks.CGFMeta — DECLARES_METHOD → visual_script.cgf_blocks.CGFMeta.blockIcon (Runtime class dictionary)
- visual_script.cgf_blocks.CGFMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.cgf_blocks.GameObjectWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.cgf_blocks.GetEntityGameObject — DECLARES_METHOD → visual_script.cgf_blocks.GetEntityGameObject._exec (Runtime class dictionary)
- visual_script.cgf_blocks.GetEntityGameObject — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.cgf_blocks.GetEntityGameObject — INHERITS → visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- visual_script.cgf_blocks.GetPrefabsByVehicleFilter — DECLARES_METHOD → visual_script.cgf_blocks.GetPrefabsByVehicleFilter._execute (Runtime class dictionary)
- visual_script.cgf_blocks.GetPrefabsByVehicleFilter — DECLARES_METHOD → visual_script.cgf_blocks.GetPrefabsByVehicleFilter.blockAspects (Runtime class dictionary)
- visual_script.cgf_blocks.GetPrefabsByVehicleFilter — DECLARES_METHOD → visual_script.cgf_blocks.GetPrefabsByVehicleFilter.validate (Runtime class dictionary)
- visual_script.cgf_blocks.GetPrefabsByVehicleFilter — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.cgf_blocks.GetPrefabsByVehicleFilter — INHERITS → visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- visual_script.cgf_blocks.Meta — DECLARES_METHOD → visual_script.cgf_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script.cgf_blocks.Meta — DECLARES_METHOD → visual_script.cgf_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script.cgf_blocks.Meta — DECLARES_METHOD → visual_script.cgf_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script.cgf_blocks.Meta — DECLARES_METHOD → visual_script.cgf_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script.cgf_blocks.Meta — DECLARES_METHOD → visual_script.cgf_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script.cgf_blocks.Meta — DECLARES_METHOD → visual_script.cgf_blocks.Meta.blockName (Runtime class dictionary)
- visual_script.cgf_blocks.Meta — DECLARES_METHOD → visual_script.cgf_blocks.Meta.initParams (Runtime class dictionary)
- visual_script.cgf_blocks.Meta — DECLARES_METHOD → visual_script.cgf_blocks.Meta.mode (Runtime class dictionary)
- visual_script.cgf_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.cgf_blocks.PrefabsToVehFilter — DECLARES_METHOD → visual_script.cgf_blocks.PrefabsToVehFilter.vs_aspects (Runtime class dictionary)
- visual_script.cgf_blocks.PrefabsToVehFilter — INHERITS → visual_script.type.VScriptStruct (Runtime class __bases__)
- visual_script.cgf_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.cgf_blocks.VScriptStructField — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.cgf_blocks.VScriptStruct — DECLARES_METHOD → visual_script.cgf_blocks.VScriptStruct.slotType (Runtime class dictionary)
- visual_script.cgf_blocks.VScriptStruct — DECLARES_METHOD → visual_script.cgf_blocks.VScriptStruct.vs_aspects (Runtime class dictionary)
- visual_script.cgf_blocks.VScriptStruct — DECLARES_METHOD → visual_script.cgf_blocks.VScriptStruct.vs_module (Runtime class dictionary)
- visual_script.cgf_blocks.VScriptStruct — DECLARES_METHOD → visual_script.cgf_blocks.VScriptStruct.vs_name (Runtime class dictionary)
- visual_script.cgf_blocks.VScriptStruct — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.cgf_blocks — IMPORTS → typing (Runtime module namespace reference)
- visual_script.cgf_blocks — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:54Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 52 relationships.
