# visual_script.debug_manager_blocks runtime API

- Module: visual_script.debug_manager_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:01Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### visual_script.debug_manager_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "DEFAULT_COLOR", 
    "DebugManagerBlock", 
    "DebugManagerClearObject", 
    "DebugManagerIsGroupEnabled", 
    "DebugManagerRegisterObject", 
    "DebugManagerRemoveGroup", 
    "DebugManagerRemoveObject", 
    "DebugManagerShowBox3D", 
    "DebugManagerShowCircle2D", 
    "DebugManagerShowCircle3D", 
    "DebugManagerShowCylinder", 
    "DebugManagerShowLine2D", 
    "DebugManagerShowLine3D", 
    "DebugManagerShowMessage", 
    "DebugManagerShowPoint2D", 
    "DebugManagerShowPoint3D", 
    "DebugManagerShowRectangle2D", 
    "DebugManagerShowSphere", 
    "DebugManagerShowText2D", 
    "DebugManagerShowText3D", 
    "Math", 
    "SLOT_TYPE", 
    "absolute_import", 
    "arrayOf", 
    "isGroupEnabled"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createDataInputSlot", 
    "_eventSlotsEnabled", 
    "_execute", 
    "_groupAutoEnable", 
    "_nameSlotEnabled", 
    "_slotGetValue", 
    "captionText"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.debug_manager_blocks_base.DebugManagerBlockMeta"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerBlock._createDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotName", 
      "slotType", 
      "slotDefaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "String", 
      ""
    ], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerBlock._eventSlotsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerBlock._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerBlock._groupAutoEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerBlock._nameSlotEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerBlock._slotGetValue

- Kind: method
- Signature: (self, slotName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerBlock.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks_base.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerClearObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_groupAutoEnable"
  ], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerClearObject._groupAutoEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerClearObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_eventSlotsEnabled", 
    "_execute", 
    "_groupAutoEnable", 
    "_nameSlotEnabled"
  ], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled._eventSlotsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled._groupAutoEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled._nameSlotEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerRegisterObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_groupAutoEnable"
  ], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerRegisterObject._groupAutoEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerRegisterObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerRemoveGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_groupAutoEnable", 
    "_nameSlotEnabled"
  ], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerRemoveGroup._groupAutoEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerRemoveGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerRemoveGroup._nameSlotEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerRemoveGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerRemoveObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_groupAutoEnable"
  ], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerRemoveObject._groupAutoEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.debug_manager_blocks.DebugManagerRemoveObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/debug_manager_blocks.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.DebugManagerShowBox3D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerShowCircle2D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerShowCircle3D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerShowCylinder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerShowLine2D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerShowLine3D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerShowMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerShowPoint2D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerShowPoint3D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerShowRectangle2D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerShowSphere

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerShowText2D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.DebugManagerShowText3D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "visual_script.debug_manager_blocks_base.DebugManagerBlock"
  ]
}

### visual_script.debug_manager_blocks.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### visual_script.debug_manager_blocks.arrayOf

- Kind: function
- Signature: (slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "slotType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/slot_types.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.debug_manager_blocks.isGroupEnabled

- Kind: function
- Signature: (groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script.debug_manager_blocks.DebugManagerBlock — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerBlock._createDataInputSlot (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerBlock — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerBlock._eventSlotsEnabled (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerBlock — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerBlock._execute (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerBlock — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerBlock._groupAutoEnable (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerBlock — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerBlock._nameSlotEnabled (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerBlock — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerBlock._slotGetValue (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerBlock — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerBlock.captionText (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerBlock — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerBlock — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlockMeta (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerClearObject — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerClearObject._groupAutoEnable (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerClearObject — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled._eventSlotsEnabled (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled._execute (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled._groupAutoEnable (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled._nameSlotEnabled (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerIsGroupEnabled — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerRegisterObject — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerRegisterObject._groupAutoEnable (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerRegisterObject — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerRemoveGroup — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerRemoveGroup._groupAutoEnable (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerRemoveGroup — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerRemoveGroup._nameSlotEnabled (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerRemoveGroup — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerRemoveObject — DECLARES_METHOD → visual_script.debug_manager_blocks.DebugManagerRemoveObject._groupAutoEnable (Runtime class dictionary)
- visual_script.debug_manager_blocks.DebugManagerRemoveObject — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerShowBox3D — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerShowCircle2D — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerShowCircle3D — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerShowCylinder — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerShowLine2D — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerShowLine3D — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerShowMessage — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerShowPoint2D — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerShowPoint3D — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerShowRectangle2D — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerShowSphere — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerShowText2D — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.DebugManagerShowText3D — INHERITS → visual_script.debug_manager_blocks_base.DebugManagerBlock (Runtime class __bases__)
- visual_script.debug_manager_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.debug_manager_blocks — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:01Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 38 relationships.
