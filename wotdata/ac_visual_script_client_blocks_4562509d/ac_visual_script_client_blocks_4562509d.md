# ac_visual_script_client.blocks runtime API

- Module: ac_visual_script_client.blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:01Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### ac_visual_script_client.blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ADIsPreviewVehicleOrStyleSelected", 
    "ADOnPreviewVehicleOrStyleSelected", 
    "ASPECT", 
    "AdventCalendarMeta", 
    "Block", 
    "CurrentVehicle", 
    "IsAdventCalendarAvailable", 
    "Meta", 
    "OnAdventCalendarConfigChanged", 
    "OpenAdventCalendar", 
    "SLOT_TYPE", 
    "absolute_import", 
    "dependency", 
    "dependencyImporter", 
    "event_dispatcher", 
    "game_controller"
  ]
}

### ac_visual_script_client.blocks.ADIsPreviewVehicleOrStyleSelected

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
    "ac_visual_script_client.blocks.AdventCalendarMeta"
  ]
}

### ac_visual_script_client.blocks.ADIsPreviewVehicleOrStyleSelected._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.ADIsPreviewVehicleOrStyleSelected"
}

### ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ADOnPreviewVehicleOrStyleSelected__onPreviewVehicleSelected", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "ac_visual_script_client.blocks.AdventCalendarMeta"
  ]
}

### ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected._ADOnPreviewVehicleOrStyleSelected__onPreviewVehicleSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected"
}

### ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected"
}

### ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected"
}

### ac_visual_script_client.blocks.ASPECT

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

### ac_visual_script_client.blocks.AdventCalendarMeta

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

### ac_visual_script_client.blocks.AdventCalendarMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.AdventCalendarMeta"
}

### ac_visual_script_client.blocks.AdventCalendarMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.AdventCalendarMeta"
}

### ac_visual_script_client.blocks.AdventCalendarMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.AdventCalendarMeta"
}

### ac_visual_script_client.blocks.AdventCalendarMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.AdventCalendarMeta"
}

### ac_visual_script_client.blocks.Block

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

### ac_visual_script_client.blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Block"
}

### ac_visual_script_client.blocks.IsAdventCalendarAvailable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_IsAdventCalendarAvailable__adventController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "ac_visual_script_client.blocks.AdventCalendarMeta"
  ]
}

### ac_visual_script_client.blocks.IsAdventCalendarAvailable._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.IsAdventCalendarAvailable"
}

### ac_visual_script_client.blocks.Meta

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

### ac_visual_script_client.blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

### ac_visual_script_client.blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

### ac_visual_script_client.blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

### ac_visual_script_client.blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

### ac_visual_script_client.blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

### ac_visual_script_client.blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

### ac_visual_script_client.blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

### ac_visual_script_client.blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.Meta"
}

### ac_visual_script_client.blocks.OnAdventCalendarConfigChanged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnAdventCalendarConfigChanged__adventController", 
    "_OnAdventCalendarConfigChanged__onConfigChanged", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "ac_visual_script_client.blocks.AdventCalendarMeta"
  ]
}

### ac_visual_script_client.blocks.OnAdventCalendarConfigChanged._OnAdventCalendarConfigChanged__onConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.OnAdventCalendarConfigChanged"
}

### ac_visual_script_client.blocks.OnAdventCalendarConfigChanged.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.OnAdventCalendarConfigChanged"
}

### ac_visual_script_client.blocks.OnAdventCalendarConfigChanged.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.OnAdventCalendarConfigChanged"
}

### ac_visual_script_client.blocks.OpenAdventCalendar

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
    "ac_visual_script_client.blocks.AdventCalendarMeta"
  ]
}

### ac_visual_script_client.blocks.OpenAdventCalendar._execute

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ac_visual_script_client.blocks.OpenAdventCalendar"
}

### ac_visual_script_client.blocks.SLOT_TYPE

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

### ac_visual_script_client.blocks.dependencyImporter

- Kind: function
- Signature: (*modules)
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

- ac_visual_script_client.blocks.ADIsPreviewVehicleOrStyleSelected — DECLARES_METHOD → ac_visual_script_client.blocks.ADIsPreviewVehicleOrStyleSelected._execute (Runtime class dictionary)
- ac_visual_script_client.blocks.ADIsPreviewVehicleOrStyleSelected — INHERITS → ac_visual_script_client.blocks.AdventCalendarMeta (Runtime class __bases__)
- ac_visual_script_client.blocks.ADIsPreviewVehicleOrStyleSelected — INHERITS → visual_script.block.Block (Runtime class __bases__)
- ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected — DECLARES_METHOD → ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected._ADOnPreviewVehicleOrStyleSelected__onPreviewVehicleSelected (Runtime class dictionary)
- ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected — DECLARES_METHOD → ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected.onFinishScript (Runtime class dictionary)
- ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected — DECLARES_METHOD → ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected.onStartScript (Runtime class dictionary)
- ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected — INHERITS → ac_visual_script_client.blocks.AdventCalendarMeta (Runtime class __bases__)
- ac_visual_script_client.blocks.ADOnPreviewVehicleOrStyleSelected — INHERITS → visual_script.block.Block (Runtime class __bases__)
- ac_visual_script_client.blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- ac_visual_script_client.blocks.AdventCalendarMeta — DECLARES_METHOD → ac_visual_script_client.blocks.AdventCalendarMeta.blockAspects (Runtime class dictionary)
- ac_visual_script_client.blocks.AdventCalendarMeta — DECLARES_METHOD → ac_visual_script_client.blocks.AdventCalendarMeta.blockCategory (Runtime class dictionary)
- ac_visual_script_client.blocks.AdventCalendarMeta — DECLARES_METHOD → ac_visual_script_client.blocks.AdventCalendarMeta.blockColor (Runtime class dictionary)
- ac_visual_script_client.blocks.AdventCalendarMeta — DECLARES_METHOD → ac_visual_script_client.blocks.AdventCalendarMeta.blockIcon (Runtime class dictionary)
- ac_visual_script_client.blocks.AdventCalendarMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block._getInitParams (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block._getSlots (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block._makeDataInputSlot (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block._makeEventInputSlot (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block._writeLog (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block.blockId (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block.captionText (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block.onFinishScript (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block.onStartScript (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block.planName (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block.validate (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — DECLARES_METHOD → ac_visual_script_client.blocks.Block.validateAllRequired (Runtime class dictionary)
- ac_visual_script_client.blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- ac_visual_script_client.blocks.IsAdventCalendarAvailable — DECLARES_METHOD → ac_visual_script_client.blocks.IsAdventCalendarAvailable._execute (Runtime class dictionary)
- ac_visual_script_client.blocks.IsAdventCalendarAvailable — INHERITS → ac_visual_script_client.blocks.AdventCalendarMeta (Runtime class __bases__)
- ac_visual_script_client.blocks.IsAdventCalendarAvailable — INHERITS → visual_script.block.Block (Runtime class __bases__)
- ac_visual_script_client.blocks.Meta — DECLARES_METHOD → ac_visual_script_client.blocks.Meta.blockAspects (Runtime class dictionary)
- ac_visual_script_client.blocks.Meta — DECLARES_METHOD → ac_visual_script_client.blocks.Meta.blockCategory (Runtime class dictionary)
- ac_visual_script_client.blocks.Meta — DECLARES_METHOD → ac_visual_script_client.blocks.Meta.blockColor (Runtime class dictionary)
- ac_visual_script_client.blocks.Meta — DECLARES_METHOD → ac_visual_script_client.blocks.Meta.blockIcon (Runtime class dictionary)
- ac_visual_script_client.blocks.Meta — DECLARES_METHOD → ac_visual_script_client.blocks.Meta.blockModule (Runtime class dictionary)
- ac_visual_script_client.blocks.Meta — DECLARES_METHOD → ac_visual_script_client.blocks.Meta.blockName (Runtime class dictionary)
- ac_visual_script_client.blocks.Meta — DECLARES_METHOD → ac_visual_script_client.blocks.Meta.initParams (Runtime class dictionary)
- ac_visual_script_client.blocks.Meta — DECLARES_METHOD → ac_visual_script_client.blocks.Meta.mode (Runtime class dictionary)
- ac_visual_script_client.blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- ac_visual_script_client.blocks.OnAdventCalendarConfigChanged — DECLARES_METHOD → ac_visual_script_client.blocks.OnAdventCalendarConfigChanged._OnAdventCalendarConfigChanged__onConfigChanged (Runtime class dictionary)
- ac_visual_script_client.blocks.OnAdventCalendarConfigChanged — DECLARES_METHOD → ac_visual_script_client.blocks.OnAdventCalendarConfigChanged.onFinishScript (Runtime class dictionary)
- ac_visual_script_client.blocks.OnAdventCalendarConfigChanged — DECLARES_METHOD → ac_visual_script_client.blocks.OnAdventCalendarConfigChanged.onStartScript (Runtime class dictionary)
- ac_visual_script_client.blocks.OnAdventCalendarConfigChanged — INHERITS → ac_visual_script_client.blocks.AdventCalendarMeta (Runtime class __bases__)
- ac_visual_script_client.blocks.OnAdventCalendarConfigChanged — INHERITS → visual_script.block.Block (Runtime class __bases__)
- ac_visual_script_client.blocks.OpenAdventCalendar — DECLARES_METHOD → ac_visual_script_client.blocks.OpenAdventCalendar._execute (Runtime class dictionary)
- ac_visual_script_client.blocks.OpenAdventCalendar — INHERITS → ac_visual_script_client.blocks.AdventCalendarMeta (Runtime class __bases__)
- ac_visual_script_client.blocks.OpenAdventCalendar — INHERITS → visual_script.block.Block (Runtime class __bases__)
- ac_visual_script_client.blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- ac_visual_script_client.blocks — IMPORTS → CurrentVehicle (Runtime module namespace reference)
- ac_visual_script_client.blocks — IMPORTS → advent_calendar.gui.shared.event_dispatcher (Runtime module namespace reference)
- ac_visual_script_client.blocks — IMPORTS → advent_calendar.skeletons.game_controller (Runtime module namespace reference)
- ac_visual_script_client.blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:01Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 56 relationships.
