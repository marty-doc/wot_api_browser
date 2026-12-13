# visual_script.example runtime API

- Module: visual_script.example
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:56Z
- Symbols: 130
- Resources: 0

## Runtime symbols

### visual_script.example

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "ASPECT", 
    "AnimalComplexKeySelect", 
    "BLOCK_MODE", 
    "BigWorld", 
    "Block", 
    "BreakTestType", 
    "ClampedBlock", 
    "ClampedBlockEx", 
    "EDITOR_CUSTOM_ICON", 
    "EDITOR_TYPE", 
    "Example", 
    "GetProjectName", 
    "HelloFromPython", 
    "HelloFromPythonOverride", 
    "InitParam", 
    "MakeTestType", 
    "MakeTestTypeArray", 
    "Meta", 
    "ModeBlock", 
    "MulArray", 
    "PrintTestStruct", 
    "PrintToTerminal", 
    "SLOT_TYPE", 
    "SelectProjectID", 
    "SelectTest", 
    "StringSelectorExample", 
    "SumArray", 
    "TestEnum", 
    "TestOnResult", 
    "TestStruct", 
    "TestTunableEvent", 
    "TestType", 
    "TunableEventBlock", 
    "VScriptEnum", 
    "VScriptStruct", 
    "VScriptStructField", 
    "VScriptType", 
    "WeightSequence", 
    "absolute_import", 
    "arrayOf", 
    "buildStrKeysValue", 
    "lmap", 
    "range"
  ]
}

### visual_script.example.ASPECT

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

### visual_script.example.AnimalComplexKeySelect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "animals", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.AnimalComplexKeySelect.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.AnimalComplexKeySelect"
}

### visual_script.example.BLOCK_MODE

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

### visual_script.example.Block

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

### visual_script.example.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.BreakTestType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_execAge", 
    "_execName", 
    "mode"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.BreakTestType._execAge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.BreakTestType"
}

### visual_script.example.BreakTestType._execName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.BreakTestType"
}

### visual_script.example.BreakTestType.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.BreakTestType"
}

### visual_script.example.ClampedBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.ClampedBlock.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.ClampedBlock"
}

### visual_script.example.ClampedBlockEx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_clampAngle", 
    "_clampFloat", 
    "_clampInt"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.ClampedBlockEx._clampAngle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.ClampedBlockEx"
}

### visual_script.example.ClampedBlockEx._clampFloat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.ClampedBlockEx"
}

### visual_script.example.ClampedBlockEx._clampInt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.ClampedBlockEx"
}

### visual_script.example.EDITOR_CUSTOM_ICON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "EVENT_DELAYED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.example.EDITOR_TYPE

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

### visual_script.example.Example

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "blockCategory", 
    "mode"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script.example.Example.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Example"
}

### visual_script.example.Example.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Example"
}

### visual_script.example.GetProjectName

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
    "visual_script.example.Example"
  ]
}

### visual_script.example.GetProjectName._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.GetProjectName"
}

### visual_script.example.HelloFromPython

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
    "visual_script.example.Example"
  ]
}

### visual_script.example.HelloFromPython._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.HelloFromPython"
}

### visual_script.example.HelloFromPythonOverride

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.example.HelloFromPython"
  ]
}

### visual_script.example.HelloFromPythonOverride._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.HelloFromPythonOverride"
}

### visual_script.example.InitParam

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

### visual_script.example.MakeTestType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_exec", 
    "mode"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.MakeTestType._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.MakeTestType"
}

### visual_script.example.MakeTestType.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.MakeTestType"
}

### visual_script.example.MakeTestTypeArray

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.Meta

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

### visual_script.example.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Meta"
}

### visual_script.example.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Meta"
}

### visual_script.example.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Meta"
}

### visual_script.example.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Meta"
}

### visual_script.example.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Meta"
}

### visual_script.example.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Meta"
}

### visual_script.example.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Meta"
}

### visual_script.example.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.Meta"
}

### visual_script.example.ModeBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "mode"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.ModeBlock.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.ModeBlock"
}

### visual_script.example.MulArray

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "mode"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.MulArray._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.MulArray"
}

### visual_script.example.MulArray.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.MulArray"
}

### visual_script.example.PrintTestStruct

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
    "visual_script.example.Example"
  ]
}

### visual_script.example.PrintTestStruct._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.PrintTestStruct"
}

### visual_script.example.PrintToTerminal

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
    "visual_script.example.Example"
  ]
}

### visual_script.example.PrintToTerminal._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.PrintToTerminal"
}

### visual_script.example.SLOT_TYPE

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

### visual_script.example.SelectProjectID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "captionText", 
    "convert", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.SelectProjectID.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.SelectProjectID"
}

### visual_script.example.SelectProjectID.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.SelectProjectID"
}

### visual_script.example.SelectTest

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
    "visual_script.example.Example"
  ]
}

### visual_script.example.SelectTest._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.SelectTest"
}

### visual_script.example.StringSelectorExample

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
    "visual_script.example.Example"
  ]
}

### visual_script.example.StringSelectorExample._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.StringSelectorExample"
}

### visual_script.example.SumArray

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "mode"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.SumArray._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.SumArray"
}

### visual_script.example.SumArray.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.SumArray"
}

### visual_script.example.TestEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "A", 
    "B", 
    "C"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script.example.TestOnResult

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
    "visual_script.example.Example"
  ]
}

### visual_script.example.TestOnResult._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.TestOnResult"
}

### visual_script.example.TestStruct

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

### visual_script.example.TestTunableEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_exec", 
    "blockAspects", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.TestTunableEvent._exec

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.TestTunableEvent"
}

### visual_script.example.TestTunableEvent.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.TestTunableEvent"
}

### visual_script.example.TestTunableEvent.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.TestTunableEvent"
}

### visual_script.example.TestTunableEvent.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.TestTunableEvent"
}

### visual_script.example.TestType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "vs_connectionColor"
  ], 
  "bases": [
    "visual_script.type.VScriptType"
  ]
}

### visual_script.example.TestType.vs_connectionColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.TestType"
}

### visual_script.example.TunableEventBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_isReady", 
    "_push", 
    "eventProcessor", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

### visual_script.example.TunableEventBlock._isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.TunableEventBlock"
}

### visual_script.example.TunableEventBlock._push

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.TunableEventBlock"
}

### visual_script.example.TunableEventBlock.eventProcessor

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.TunableEventBlock"
}

### visual_script.example.TunableEventBlock.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.TunableEventBlock"
}

### visual_script.example.VScriptEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.example.VScriptEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptEnum"
}

### visual_script.example.VScriptEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptEnum"
}

### visual_script.example.VScriptEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptEnum"
}

### visual_script.example.VScriptEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptEnum"
}

### visual_script.example.VScriptEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptEnum"
}

### visual_script.example.VScriptStruct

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

### visual_script.example.VScriptStruct.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptStruct"
}

### visual_script.example.VScriptStruct.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptStruct"
}

### visual_script.example.VScriptStruct.vs_module

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptStruct"
}

### visual_script.example.VScriptStruct.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptStruct"
}

### visual_script.example.VScriptStructField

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

### visual_script.example.VScriptType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_connectionColor", 
    "vs_editor", 
    "vs_equals", 
    "vs_fromString", 
    "vs_iconConnected", 
    "vs_iconDisconnected", 
    "vs_name", 
    "vs_pyType", 
    "vs_toString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.example.VScriptType.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_connectionColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_editor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_equals

- Kind: method
- Signature: (cls, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_fromString

- Kind: method
- Signature: (cls, str_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_iconConnected

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_iconDisconnected

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_pyType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.WeightSequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.WeightSequence._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.WeightSequence"
}

### visual_script.example.WeightSequence.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.WeightSequence"
}

### visual_script.example.arrayOf

- Kind: function
- Signature: (slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.example.buildStrKeysValue

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.example.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true
}

### visual_script.example.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### visual_script.example.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.range"
}

### visual_script.example.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.range"
}

### visual_script.example.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.example.range"
}

### visual_script.example.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.example.range"
}

### visual_script.example.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.example.range"
}

### visual_script.example.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.example.range"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script.example.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.example.AnimalComplexKeySelect — DECLARES_METHOD → visual_script.example.AnimalComplexKeySelect.initParams (Runtime class dictionary)
- visual_script.example.AnimalComplexKeySelect — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.AnimalComplexKeySelect — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.BLOCK_MODE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block._getInitParams (Runtime class dictionary)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block._getSlots (Runtime class dictionary)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block._writeLog (Runtime class dictionary)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block.blockId (Runtime class dictionary)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block.captionText (Runtime class dictionary)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block.onFinishScript (Runtime class dictionary)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block.onStartScript (Runtime class dictionary)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block.planName (Runtime class dictionary)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block.validate (Runtime class dictionary)
- visual_script.example.Block — DECLARES_METHOD → visual_script.example.Block.validateAllRequired (Runtime class dictionary)
- visual_script.example.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.example.BreakTestType — DECLARES_METHOD → visual_script.example.BreakTestType._execAge (Runtime class dictionary)
- visual_script.example.BreakTestType — DECLARES_METHOD → visual_script.example.BreakTestType._execName (Runtime class dictionary)
- visual_script.example.BreakTestType — DECLARES_METHOD → visual_script.example.BreakTestType.mode (Runtime class dictionary)
- visual_script.example.BreakTestType — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.BreakTestType — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.ClampedBlockEx — DECLARES_METHOD → visual_script.example.ClampedBlockEx._clampAngle (Runtime class dictionary)
- visual_script.example.ClampedBlockEx — DECLARES_METHOD → visual_script.example.ClampedBlockEx._clampFloat (Runtime class dictionary)
- visual_script.example.ClampedBlockEx — DECLARES_METHOD → visual_script.example.ClampedBlockEx._clampInt (Runtime class dictionary)
- visual_script.example.ClampedBlockEx — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.ClampedBlockEx — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.ClampedBlock — DECLARES_METHOD → visual_script.example.ClampedBlock.initParams (Runtime class dictionary)
- visual_script.example.ClampedBlock — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.ClampedBlock — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.EDITOR_CUSTOM_ICON — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.example.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.example.Example — DECLARES_METHOD → visual_script.example.Example.blockCategory (Runtime class dictionary)
- visual_script.example.Example — DECLARES_METHOD → visual_script.example.Example.mode (Runtime class dictionary)
- visual_script.example.Example — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script.example.GetProjectName — DECLARES_METHOD → visual_script.example.GetProjectName._execute (Runtime class dictionary)
- visual_script.example.GetProjectName — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.GetProjectName — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.HelloFromPythonOverride — DECLARES_METHOD → visual_script.example.HelloFromPythonOverride._execute (Runtime class dictionary)
- visual_script.example.HelloFromPythonOverride — INHERITS → visual_script.example.HelloFromPython (Runtime class __bases__)
- visual_script.example.HelloFromPython — DECLARES_METHOD → visual_script.example.HelloFromPython._execute (Runtime class dictionary)
- visual_script.example.HelloFromPython — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.HelloFromPython — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.example.MakeTestTypeArray — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.MakeTestTypeArray — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.MakeTestType — DECLARES_METHOD → visual_script.example.MakeTestType._exec (Runtime class dictionary)
- visual_script.example.MakeTestType — DECLARES_METHOD → visual_script.example.MakeTestType.mode (Runtime class dictionary)
- visual_script.example.MakeTestType — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.MakeTestType — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.Meta — DECLARES_METHOD → visual_script.example.Meta.blockAspects (Runtime class dictionary)
- visual_script.example.Meta — DECLARES_METHOD → visual_script.example.Meta.blockCategory (Runtime class dictionary)
- visual_script.example.Meta — DECLARES_METHOD → visual_script.example.Meta.blockColor (Runtime class dictionary)
- visual_script.example.Meta — DECLARES_METHOD → visual_script.example.Meta.blockIcon (Runtime class dictionary)
- visual_script.example.Meta — DECLARES_METHOD → visual_script.example.Meta.blockModule (Runtime class dictionary)
- visual_script.example.Meta — DECLARES_METHOD → visual_script.example.Meta.blockName (Runtime class dictionary)
- visual_script.example.Meta — DECLARES_METHOD → visual_script.example.Meta.initParams (Runtime class dictionary)
- visual_script.example.Meta — DECLARES_METHOD → visual_script.example.Meta.mode (Runtime class dictionary)
- visual_script.example.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.example.ModeBlock — DECLARES_METHOD → visual_script.example.ModeBlock.mode (Runtime class dictionary)
- visual_script.example.ModeBlock — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.ModeBlock — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.MulArray — DECLARES_METHOD → visual_script.example.MulArray._execute (Runtime class dictionary)
- visual_script.example.MulArray — DECLARES_METHOD → visual_script.example.MulArray.mode (Runtime class dictionary)
- visual_script.example.MulArray — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.MulArray — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.PrintTestStruct — DECLARES_METHOD → visual_script.example.PrintTestStruct._exec (Runtime class dictionary)
- visual_script.example.PrintTestStruct — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.PrintTestStruct — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.PrintToTerminal — DECLARES_METHOD → visual_script.example.PrintToTerminal._execute (Runtime class dictionary)
- visual_script.example.PrintToTerminal — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.PrintToTerminal — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.example.SelectProjectID — DECLARES_METHOD → visual_script.example.SelectProjectID.captionText (Runtime class dictionary)
- visual_script.example.SelectProjectID — DECLARES_METHOD → visual_script.example.SelectProjectID.initParams (Runtime class dictionary)
- visual_script.example.SelectProjectID — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.SelectProjectID — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.SelectTest — DECLARES_METHOD → visual_script.example.SelectTest._exec (Runtime class dictionary)
- visual_script.example.SelectTest — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.SelectTest — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.StringSelectorExample — DECLARES_METHOD → visual_script.example.StringSelectorExample._execute (Runtime class dictionary)
- visual_script.example.StringSelectorExample — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.StringSelectorExample — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.SumArray — DECLARES_METHOD → visual_script.example.SumArray._execute (Runtime class dictionary)
- visual_script.example.SumArray — DECLARES_METHOD → visual_script.example.SumArray.mode (Runtime class dictionary)
- visual_script.example.SumArray — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.SumArray — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.TestEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.example.TestOnResult — DECLARES_METHOD → visual_script.example.TestOnResult._exec (Runtime class dictionary)
- visual_script.example.TestOnResult — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.TestOnResult — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.TestStruct — INHERITS → visual_script.type.VScriptStruct (Runtime class __bases__)
- visual_script.example.TestTunableEvent — DECLARES_METHOD → visual_script.example.TestTunableEvent._exec (Runtime class dictionary)
- visual_script.example.TestTunableEvent — DECLARES_METHOD → visual_script.example.TestTunableEvent.blockAspects (Runtime class dictionary)
- visual_script.example.TestTunableEvent — DECLARES_METHOD → visual_script.example.TestTunableEvent.onFinishScript (Runtime class dictionary)
- visual_script.example.TestTunableEvent — DECLARES_METHOD → visual_script.example.TestTunableEvent.onStartScript (Runtime class dictionary)
- visual_script.example.TestTunableEvent — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.TestTunableEvent — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script.example.TestType — DECLARES_METHOD → visual_script.example.TestType.vs_connectionColor (Runtime class dictionary)
- visual_script.example.TestType — INHERITS → visual_script.type.VScriptType (Runtime class __bases__)
- visual_script.example.TunableEventBlock — DECLARES_METHOD → visual_script.example.TunableEventBlock._isReady (Runtime class dictionary)
- visual_script.example.TunableEventBlock — DECLARES_METHOD → visual_script.example.TunableEventBlock._push (Runtime class dictionary)
- visual_script.example.TunableEventBlock — DECLARES_METHOD → visual_script.example.TunableEventBlock.eventProcessor (Runtime class dictionary)
- visual_script.example.TunableEventBlock — DECLARES_METHOD → visual_script.example.TunableEventBlock.validate (Runtime class dictionary)
- visual_script.example.TunableEventBlock — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.VScriptEnum — DECLARES_METHOD → visual_script.example.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script.example.VScriptEnum — DECLARES_METHOD → visual_script.example.VScriptEnum.slotType (Runtime class dictionary)
- visual_script.example.VScriptEnum — DECLARES_METHOD → visual_script.example.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script.example.VScriptEnum — DECLARES_METHOD → visual_script.example.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script.example.VScriptEnum — DECLARES_METHOD → visual_script.example.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script.example.VScriptEnum — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.example.VScriptStructField — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.example.VScriptStruct — DECLARES_METHOD → visual_script.example.VScriptStruct.slotType (Runtime class dictionary)
- visual_script.example.VScriptStruct — DECLARES_METHOD → visual_script.example.VScriptStruct.vs_aspects (Runtime class dictionary)
- visual_script.example.VScriptStruct — DECLARES_METHOD → visual_script.example.VScriptStruct.vs_module (Runtime class dictionary)
- visual_script.example.VScriptStruct — DECLARES_METHOD → visual_script.example.VScriptStruct.vs_name (Runtime class dictionary)
- visual_script.example.VScriptStruct — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.example.VScriptType — DECLARES_METHOD → visual_script.example.VScriptType.slotType (Runtime class dictionary)
- visual_script.example.VScriptType — DECLARES_METHOD → visual_script.example.VScriptType.vs_aspects (Runtime class dictionary)
- visual_script.example.VScriptType — DECLARES_METHOD → visual_script.example.VScriptType.vs_connectionColor (Runtime class dictionary)
- visual_script.example.VScriptType — DECLARES_METHOD → visual_script.example.VScriptType.vs_editor (Runtime class dictionary)
- visual_script.example.VScriptType — DECLARES_METHOD → visual_script.example.VScriptType.vs_equals (Runtime class dictionary)
- visual_script.example.VScriptType — DECLARES_METHOD → visual_script.example.VScriptType.vs_fromString (Runtime class dictionary)
- visual_script.example.VScriptType — DECLARES_METHOD → visual_script.example.VScriptType.vs_iconConnected (Runtime class dictionary)
- visual_script.example.VScriptType — DECLARES_METHOD → visual_script.example.VScriptType.vs_iconDisconnected (Runtime class dictionary)
- visual_script.example.VScriptType — DECLARES_METHOD → visual_script.example.VScriptType.vs_name (Runtime class dictionary)
- visual_script.example.VScriptType — DECLARES_METHOD → visual_script.example.VScriptType.vs_pyType (Runtime class dictionary)
- visual_script.example.VScriptType — DECLARES_METHOD → visual_script.example.VScriptType.vs_toString (Runtime class dictionary)
- visual_script.example.VScriptType — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.example.WeightSequence — DECLARES_METHOD → visual_script.example.WeightSequence._execute (Runtime class dictionary)
- visual_script.example.WeightSequence — DECLARES_METHOD → visual_script.example.WeightSequence.initParams (Runtime class dictionary)
- visual_script.example.WeightSequence — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.example.WeightSequence — INHERITS → visual_script.example.Example (Runtime class __bases__)
- visual_script.example.range — DECLARES_METHOD → visual_script.example.range._newrange__getitem_slice (Runtime class dictionary)
- visual_script.example.range — DECLARES_METHOD → visual_script.example.range.count (Runtime class dictionary)
- visual_script.example.range — DECLARES_METHOD → visual_script.example.range.index (Runtime class dictionary)
- visual_script.example.range — DECLARES_PROPERTY → visual_script.example.range.start (Runtime property descriptor)
- visual_script.example.range — DECLARES_PROPERTY → visual_script.example.range.step (Runtime property descriptor)
- visual_script.example.range — DECLARES_PROPERTY → visual_script.example.range.stop (Runtime property descriptor)
- visual_script.example.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- visual_script.example — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:56Z | runtime_introspection | Read-only REPL inventory: 130 symbols and 146 relationships.
