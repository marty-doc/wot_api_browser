# vehicle_systems.vehicle_composition runtime API

- Module: vehicle_systems.vehicle_composition
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:25Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### vehicle_systems.vehicle_composition

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ATTACHMENT_TYPE_TO_SLOT", 
    "AttachmentType", 
    "BigWorld", 
    "CGF", 
    "Compound", 
    "DESTROYED_VEHICLE_PART_TO_SLOT", 
    "EntitySync", 
    "ExtraSlotsMapItem", 
    "HANGER_POSTFIX", 
    "IS_UE_EDITOR", 
    "Math", 
    "PrefabsMapItem", 
    "TankCollisionPartNames", 
    "TankNodeNames", 
    "TankPartNames", 
    "VEHICLE_PART_TO_SLOT", 
    "VehicleAppearanceComponent", 
    "VehicleSlots", 
    "_DETACHED_TURRET_SLOTS_MAP", 
    "_VEHICLE_SLOTS_MAP", 
    "_getSlotTransform", 
    "absolute_import", 
    "component_constants", 
    "createDetachedTurretComposition", 
    "createVehicleComposition", 
    "enum", 
    "findParentVehicle", 
    "findParentVehicleAppearance", 
    "getCompositionSlotUuid", 
    "getExtraSlotMap", 
    "getObjectSlots", 
    "isPlayerAccount", 
    "math_utils", 
    "removeComposition", 
    "typing"
  ]
}

### vehicle_systems.vehicle_composition.AttachmentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "GUN", 
    "GUN_LEFT", 
    "GUN_MANTLET", 
    "GUN_RIGHT", 
    "GUN_SLOTS", 
    "GUN_STATIC", 
    "TURRET", 
    "UNIVERSAL", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.vehicle_composition.ExtraSlotsMapItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "parentSlotName", 
    "slotName", 
    "transform"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### vehicle_systems.vehicle_composition.ExtraSlotsMapItem.parentSlotName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.vehicle_composition.ExtraSlotsMapItem"
}

### vehicle_systems.vehicle_composition.ExtraSlotsMapItem.slotName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.vehicle_composition.ExtraSlotsMapItem"
}

### vehicle_systems.vehicle_composition.ExtraSlotsMapItem.transform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.vehicle_composition.ExtraSlotsMapItem"
}

### vehicle_systems.vehicle_composition.HANGER_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### vehicle_systems.vehicle_composition.IS_UE_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_systems.vehicle_composition.PrefabsMapItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "path", 
    "slot"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### vehicle_systems.vehicle_composition.PrefabsMapItem.path

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.vehicle_composition.PrefabsMapItem"
}

### vehicle_systems.vehicle_composition.PrefabsMapItem.slot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.vehicle_composition.PrefabsMapItem"
}

### vehicle_systems.vehicle_composition.TankCollisionPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "WHEEL", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.vehicle_composition.TankCollisionPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.vehicle_composition.TankCollisionPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_composition.TankNodeNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.vehicle_composition.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.vehicle_composition.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.vehicle_composition.TankPartNames", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partName", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_composition.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.vehicle_composition.TankPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_composition.VehicleAppearanceComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "domain", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.vehicle_composition.VehicleSlots

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CHASSIS", 
    "GUN", 
    "GUN_COLLISION", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL", 
    "TURRET", 
    "TURRET_COLLISION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### vehicle_systems.vehicle_composition._getSlotTransform

- Kind: function
- Signature: (scale, rotation, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "scale", 
      "rotation", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_composition.createDetachedTurretComposition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "gameObject", 
      "prefabMap", 
      "extraSlots"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_composition.createVehicleComposition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "gameObject", 
      "vehicleGameObject", 
      "prefabMap", 
      "followNodes", 
      "extraSlots", 
      "dynSlotNodes", 
      "extraSlotComponents", 
      "queue"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:CGF.GameObject>", 
      "", 
      "True", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_composition.findParentVehicle

- Kind: function
- Signature: (gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_composition.findParentVehicleAppearance

- Kind: function
- Signature: (gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_composition.getCompositionSlotUuid

- Kind: function
- Signature: (gameObject, slotName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gameObject", 
      "slotName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_composition.getExtraSlotMap

- Kind: function
- Signature: (vDesc, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vDesc", 
      "appearance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_composition.getObjectSlots

- Kind: function
- Signature: (typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_composition.isPlayerAccount

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_composition.removeComposition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gameObject", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 54, 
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

- vehicle_systems.vehicle_composition.AttachmentType — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.vehicle_composition.ExtraSlotsMapItem — DECLARES_PROPERTY → vehicle_systems.vehicle_composition.ExtraSlotsMapItem.parentSlotName (Runtime property descriptor)
- vehicle_systems.vehicle_composition.ExtraSlotsMapItem — DECLARES_PROPERTY → vehicle_systems.vehicle_composition.ExtraSlotsMapItem.slotName (Runtime property descriptor)
- vehicle_systems.vehicle_composition.ExtraSlotsMapItem — DECLARES_PROPERTY → vehicle_systems.vehicle_composition.ExtraSlotsMapItem.transform (Runtime property descriptor)
- vehicle_systems.vehicle_composition.ExtraSlotsMapItem — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicle_systems.vehicle_composition.PrefabsMapItem — DECLARES_PROPERTY → vehicle_systems.vehicle_composition.PrefabsMapItem.path (Runtime property descriptor)
- vehicle_systems.vehicle_composition.PrefabsMapItem — DECLARES_PROPERTY → vehicle_systems.vehicle_composition.PrefabsMapItem.slot (Runtime property descriptor)
- vehicle_systems.vehicle_composition.PrefabsMapItem — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicle_systems.vehicle_composition.TankCollisionPartNames — DECLARES_METHOD → vehicle_systems.vehicle_composition.TankCollisionPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.vehicle_composition.TankCollisionPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.vehicle_composition.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.vehicle_composition.TankPartNames — DECLARES_METHOD → vehicle_systems.vehicle_composition.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.vehicle_composition.TankPartNames — DECLARES_METHOD → vehicle_systems.vehicle_composition.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.vehicle_composition.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.vehicle_composition.VehicleAppearanceComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.vehicle_composition.VehicleSlots — INHERITS → enum.Enum (Runtime class __bases__)
- vehicle_systems.vehicle_composition — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.vehicle_composition — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.vehicle_composition — IMPORTS → Compound (Runtime module namespace reference)
- vehicle_systems.vehicle_composition — IMPORTS → EntitySync (Runtime module namespace reference)
- vehicle_systems.vehicle_composition — IMPORTS → Math (Runtime module namespace reference)
- vehicle_systems.vehicle_composition — IMPORTS → enum (Runtime module namespace reference)
- vehicle_systems.vehicle_composition — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- vehicle_systems.vehicle_composition — IMPORTS → math_utils (Runtime module namespace reference)
- vehicle_systems.vehicle_composition — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:25Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 25 relationships.
