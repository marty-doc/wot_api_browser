# visual_script.balance runtime API

- Module: visual_script.balance
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:53Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### visual_script.balance

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "Block", 
    "ConfigParamStruct", 
    "EDITOR_TYPE", 
    "EquipmentMeta", 
    "EquipmentParams", 
    "InitParam", 
    "IntCompDescrDecoder", 
    "Meta", 
    "ReloadClientPlan", 
    "ResMgr", 
    "ResMgrSpy", 
    "SLOT_TYPE", 
    "VScriptStruct", 
    "VScriptStructField", 
    "VsePaths", 
    "_dataSection", 
    "_gList", 
    "absolute_import", 
    "arrayOf", 
    "buildStrKeysValue", 
    "cache", 
    "constants", 
    "eqDataSection", 
    "errorVScript", 
    "getArtefact", 
    "getVehicleList", 
    "iv", 
    "nations", 
    "os"
  ]
}

### visual_script.balance.ASPECT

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

### visual_script.balance.Block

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

### visual_script.balance.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.ConfigParamStruct

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "name", 
    "value", 
    "vs_fields"
  ], 
  "bases": [
    "visual_script.type.VScriptStruct"
  ]
}

### visual_script.balance.EDITOR_TYPE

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

### visual_script.balance.EquipmentMeta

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

### visual_script.balance.EquipmentMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.EquipmentMeta"
}

### visual_script.balance.EquipmentMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.EquipmentMeta"
}

### visual_script.balance.EquipmentMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.EquipmentMeta"
}

### visual_script.balance.EquipmentMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.EquipmentMeta"
}

### visual_script.balance.EquipmentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_execute", 
    "_processParams", 
    "captionText", 
    "initParams", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.balance.EquipmentMeta"
  ]
}

### visual_script.balance.EquipmentParams._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.EquipmentParams"
}

### visual_script.balance.EquipmentParams._processParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.EquipmentParams"
}

### visual_script.balance.EquipmentParams.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.EquipmentParams"
}

### visual_script.balance.EquipmentParams.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.EquipmentParams"
}

### visual_script.balance.EquipmentParams.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.EquipmentParams"
}

### visual_script.balance.InitParam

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

### visual_script.balance.IntCompDescrDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_IntCompDescrDecoder__parseCDs", 
    "_execute", 
    "captionText", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.balance.EquipmentMeta"
  ]
}

### visual_script.balance.IntCompDescrDecoder._IntCompDescrDecoder__parseCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.IntCompDescrDecoder"
}

### visual_script.balance.IntCompDescrDecoder._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.IntCompDescrDecoder"
}

### visual_script.balance.IntCompDescrDecoder.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.IntCompDescrDecoder"
}

### visual_script.balance.IntCompDescrDecoder.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.IntCompDescrDecoder"
}

### visual_script.balance.Meta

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

### visual_script.balance.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Meta"
}

### visual_script.balance.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Meta"
}

### visual_script.balance.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Meta"
}

### visual_script.balance.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Meta"
}

### visual_script.balance.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Meta"
}

### visual_script.balance.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Meta"
}

### visual_script.balance.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Meta"
}

### visual_script.balance.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.Meta"
}

### visual_script.balance.ReloadClientPlan

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.balance.EquipmentMeta"
  ]
}

### visual_script.balance.ReloadClientPlan._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.ReloadClientPlan"
}

### visual_script.balance.ResMgrSpy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ResMgrSpy__path", 
    "_ResMgrSpy__traceCalls", 
    "stop", 
    "traceCalls"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.balance.ResMgrSpy._ResMgrSpy__path

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.ResMgrSpy"
}

### visual_script.balance.ResMgrSpy._ResMgrSpy__traceCalls

- Kind: method
- Signature: (self, frame, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.ResMgrSpy"
}

### visual_script.balance.ResMgrSpy.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.ResMgrSpy"
}

### visual_script.balance.ResMgrSpy.traceCalls

- Kind: method
- Signature: (self, frame, event, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.ResMgrSpy"
}

### visual_script.balance.SLOT_TYPE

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

### visual_script.balance.VScriptStruct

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

### visual_script.balance.VScriptStruct.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.VScriptStruct"
}

### visual_script.balance.VScriptStruct.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.VScriptStruct"
}

### visual_script.balance.VScriptStruct.vs_module

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.VScriptStruct"
}

### visual_script.balance.VScriptStruct.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.balance.VScriptStruct"
}

### visual_script.balance.VScriptStructField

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

### visual_script.balance.VsePaths

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.balance._dataSection

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### visual_script.balance._gList

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### visual_script.balance.arrayOf

- Kind: function
- Signature: (slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.balance.buildStrKeysValue

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.balance.cache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.balance.eqDataSection

- Kind: function
- Signature: (eqName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.balance.errorVScript

- Kind: function
- Signature: (owner, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.balance.getArtefact

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.balance.getVehicleList

- Kind: function
- Signature: (naton)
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

- visual_script.balance.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block._getInitParams (Runtime class dictionary)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block._getSlots (Runtime class dictionary)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block._writeLog (Runtime class dictionary)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block.blockId (Runtime class dictionary)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block.captionText (Runtime class dictionary)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block.onFinishScript (Runtime class dictionary)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block.onStartScript (Runtime class dictionary)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block.planName (Runtime class dictionary)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block.validate (Runtime class dictionary)
- visual_script.balance.Block — DECLARES_METHOD → visual_script.balance.Block.validateAllRequired (Runtime class dictionary)
- visual_script.balance.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.balance.ConfigParamStruct — INHERITS → visual_script.type.VScriptStruct (Runtime class __bases__)
- visual_script.balance.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.balance.EquipmentMeta — DECLARES_METHOD → visual_script.balance.EquipmentMeta.blockAspects (Runtime class dictionary)
- visual_script.balance.EquipmentMeta — DECLARES_METHOD → visual_script.balance.EquipmentMeta.blockCategory (Runtime class dictionary)
- visual_script.balance.EquipmentMeta — DECLARES_METHOD → visual_script.balance.EquipmentMeta.blockColor (Runtime class dictionary)
- visual_script.balance.EquipmentMeta — DECLARES_METHOD → visual_script.balance.EquipmentMeta.blockIcon (Runtime class dictionary)
- visual_script.balance.EquipmentMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.balance.EquipmentParams — DECLARES_METHOD → visual_script.balance.EquipmentParams._execute (Runtime class dictionary)
- visual_script.balance.EquipmentParams — DECLARES_METHOD → visual_script.balance.EquipmentParams._processParams (Runtime class dictionary)
- visual_script.balance.EquipmentParams — DECLARES_METHOD → visual_script.balance.EquipmentParams.captionText (Runtime class dictionary)
- visual_script.balance.EquipmentParams — DECLARES_METHOD → visual_script.balance.EquipmentParams.initParams (Runtime class dictionary)
- visual_script.balance.EquipmentParams — DECLARES_METHOD → visual_script.balance.EquipmentParams.validate (Runtime class dictionary)
- visual_script.balance.EquipmentParams — INHERITS → visual_script.balance.EquipmentMeta (Runtime class __bases__)
- visual_script.balance.EquipmentParams — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.balance.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.balance.IntCompDescrDecoder — DECLARES_METHOD → visual_script.balance.IntCompDescrDecoder._IntCompDescrDecoder__parseCDs (Runtime class dictionary)
- visual_script.balance.IntCompDescrDecoder — DECLARES_METHOD → visual_script.balance.IntCompDescrDecoder._execute (Runtime class dictionary)
- visual_script.balance.IntCompDescrDecoder — DECLARES_METHOD → visual_script.balance.IntCompDescrDecoder.captionText (Runtime class dictionary)
- visual_script.balance.IntCompDescrDecoder — DECLARES_METHOD → visual_script.balance.IntCompDescrDecoder.validate (Runtime class dictionary)
- visual_script.balance.IntCompDescrDecoder — INHERITS → visual_script.balance.EquipmentMeta (Runtime class __bases__)
- visual_script.balance.IntCompDescrDecoder — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.balance.Meta — DECLARES_METHOD → visual_script.balance.Meta.blockAspects (Runtime class dictionary)
- visual_script.balance.Meta — DECLARES_METHOD → visual_script.balance.Meta.blockCategory (Runtime class dictionary)
- visual_script.balance.Meta — DECLARES_METHOD → visual_script.balance.Meta.blockColor (Runtime class dictionary)
- visual_script.balance.Meta — DECLARES_METHOD → visual_script.balance.Meta.blockIcon (Runtime class dictionary)
- visual_script.balance.Meta — DECLARES_METHOD → visual_script.balance.Meta.blockModule (Runtime class dictionary)
- visual_script.balance.Meta — DECLARES_METHOD → visual_script.balance.Meta.blockName (Runtime class dictionary)
- visual_script.balance.Meta — DECLARES_METHOD → visual_script.balance.Meta.initParams (Runtime class dictionary)
- visual_script.balance.Meta — DECLARES_METHOD → visual_script.balance.Meta.mode (Runtime class dictionary)
- visual_script.balance.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.balance.ReloadClientPlan — DECLARES_METHOD → visual_script.balance.ReloadClientPlan._execute (Runtime class dictionary)
- visual_script.balance.ReloadClientPlan — INHERITS → visual_script.balance.EquipmentMeta (Runtime class __bases__)
- visual_script.balance.ReloadClientPlan — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.balance.ResMgrSpy — DECLARES_METHOD → visual_script.balance.ResMgrSpy._ResMgrSpy__path (Runtime class dictionary)
- visual_script.balance.ResMgrSpy — DECLARES_METHOD → visual_script.balance.ResMgrSpy._ResMgrSpy__traceCalls (Runtime class dictionary)
- visual_script.balance.ResMgrSpy — DECLARES_METHOD → visual_script.balance.ResMgrSpy.stop (Runtime class dictionary)
- visual_script.balance.ResMgrSpy — DECLARES_METHOD → visual_script.balance.ResMgrSpy.traceCalls (Runtime class dictionary)
- visual_script.balance.ResMgrSpy — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.balance.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.balance.VScriptStructField — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.balance.VScriptStruct — DECLARES_METHOD → visual_script.balance.VScriptStruct.slotType (Runtime class dictionary)
- visual_script.balance.VScriptStruct — DECLARES_METHOD → visual_script.balance.VScriptStruct.vs_aspects (Runtime class dictionary)
- visual_script.balance.VScriptStruct — DECLARES_METHOD → visual_script.balance.VScriptStruct.vs_module (Runtime class dictionary)
- visual_script.balance.VScriptStruct — DECLARES_METHOD → visual_script.balance.VScriptStruct.vs_name (Runtime class dictionary)
- visual_script.balance.VScriptStruct — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.balance.VsePaths — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.balance — IMPORTS → BigWorld (Runtime module namespace reference)
- visual_script.balance — IMPORTS → ResMgr (Runtime module namespace reference)
- visual_script.balance — IMPORTS → constants (Runtime module namespace reference)
- visual_script.balance — IMPORTS → items.vehicles (Runtime module namespace reference)
- visual_script.balance — IMPORTS → nations (Runtime module namespace reference)
- visual_script.balance — IMPORTS → os (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:53Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 70 relationships.
