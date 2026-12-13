# visual_script.general runtime API

- Module: visual_script.general
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:57Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### visual_script.general

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "Block", 
    "GenerateUniqueString", 
    "InitParam", 
    "ResourceSelector", 
    "SLOT_TYPE", 
    "absolute_import", 
    "genUUID", 
    "makeResEditorData"
  ]
}

### visual_script.general.Block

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

### visual_script.general.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.Block"
}

### visual_script.general.GenerateUniqueString

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getData", 
    "blockCategory", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

### visual_script.general.GenerateUniqueString._getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.GenerateUniqueString"
}

### visual_script.general.GenerateUniqueString.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.GenerateUniqueString"
}

### visual_script.general.GenerateUniqueString.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.GenerateUniqueString"
}

### visual_script.general.InitParam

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

### visual_script.general.ResourceSelector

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
    "visual_script.block.Block"
  ]
}

### visual_script.general.ResourceSelector._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.ResourceSelector"
}

### visual_script.general.ResourceSelector.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.general.ResourceSelector"
}

### visual_script.general.SLOT_TYPE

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

### visual_script.general.genUUID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.general.makeResEditorData

- Kind: function
- Signature: (path, *extensions)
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

- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block._getInitParams (Runtime class dictionary)
- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block._getSlots (Runtime class dictionary)
- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block._writeLog (Runtime class dictionary)
- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block.blockId (Runtime class dictionary)
- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block.captionText (Runtime class dictionary)
- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block.onFinishScript (Runtime class dictionary)
- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block.onStartScript (Runtime class dictionary)
- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block.planName (Runtime class dictionary)
- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block.validate (Runtime class dictionary)
- visual_script.general.Block — DECLARES_METHOD → visual_script.general.Block.validateAllRequired (Runtime class dictionary)
- visual_script.general.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.general.GenerateUniqueString — DECLARES_METHOD → visual_script.general.GenerateUniqueString._getData (Runtime class dictionary)
- visual_script.general.GenerateUniqueString — DECLARES_METHOD → visual_script.general.GenerateUniqueString.blockCategory (Runtime class dictionary)
- visual_script.general.GenerateUniqueString — DECLARES_METHOD → visual_script.general.GenerateUniqueString.blockIcon (Runtime class dictionary)
- visual_script.general.GenerateUniqueString — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.general.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.general.ResourceSelector — DECLARES_METHOD → visual_script.general.ResourceSelector._exec (Runtime class dictionary)
- visual_script.general.ResourceSelector — DECLARES_METHOD → visual_script.general.ResourceSelector.initParams (Runtime class dictionary)
- visual_script.general.ResourceSelector — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.general.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:57Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 26 relationships.
