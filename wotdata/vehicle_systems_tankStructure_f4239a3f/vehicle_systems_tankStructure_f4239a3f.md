# vehicle_systems.tankStructure runtime API

- Module: vehicle_systems.tankStructure
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:25Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### vehicle_systems.tankStructure

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "CRASHED_SKELETON", 
    "CgfTankNodes", 
    "ColliderTypes", 
    "DetachedTurretPartIndexes", 
    "DetachedTurretPartNames", 
    "Math", 
    "ModelStates", 
    "ModelsSetParams", 
    "TankCollisionPartNames", 
    "TankNodeNames", 
    "TankPartIndexes", 
    "TankPartNames", 
    "TankRenderMode", 
    "TankSoundObjectsIndexes", 
    "UNDAMAGED_SKELETON", 
    "VehiclePartName", 
    "VehiclePartsTuple", 
    "_logger", 
    "absolute_import", 
    "getCollisionModelsFromDesc", 
    "getCrashedSkeleton", 
    "getPartModelsFromDesc", 
    "getVehicleAABB", 
    "logging", 
    "namedtuple", 
    "selectItemByTankSize", 
    "typing"
  ]
}

### vehicle_systems.tankStructure.CRASHED_SKELETON

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "chassis", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "hull", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "turret", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "gun", 
      "type": "__builtin__.list"
    }
  ], 
  "class": "vehicle_systems.tankStructure.VehiclePartsTuple"
}

### vehicle_systems.tankStructure.CgfTankNodes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "TANK_ROOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.tankStructure.ColliderTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DYNAMIC_COLLIDER", 
    "DYNAMIC_FLAG", 
    "HANGAR_FLAG", 
    "HANGAR_PLAYER_VEHICLE_COLLIDER", 
    "HANGAR_VEHICLE_COLLIDER", 
    "PLATOON_VEHICLE_COLLIDER", 
    "PLAYER_FLAG", 
    "PLAYER_VEHICLE_COLLIDER", 
    "TANK_FLAG", 
    "VEHICLE_COLLIDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.tankStructure.DetachedTurretPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "GUN", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.tankStructure.DetachedTurretPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.tankStructure.DetachedTurretPartIndexes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.tankStructure.DetachedTurretPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALL", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.tankStructure.DetachedTurretPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.tankStructure.DetachedTurretPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.tankStructure.ModelStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DESTROYED", 
    "EXPLODED", 
    "UNDAMAGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.tankStructure.ModelsSetParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ModelsSetParams(skin, state, attachments)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachments", 
    "skin", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.tankStructure.ModelsSetParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.tankStructure.ModelsSetParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.tankStructure.ModelsSetParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ModelsSetParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.tankStructure.ModelsSetParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.tankStructure.ModelsSetParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ModelsSetParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.tankStructure.ModelsSetParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### vehicle_systems.tankStructure.ModelsSetParams.attachments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.tankStructure.ModelsSetParams"
}

### vehicle_systems.tankStructure.ModelsSetParams.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.tankStructure.ModelsSetParams"
}

### vehicle_systems.tankStructure.ModelsSetParams.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.tankStructure.ModelsSetParams"
}

### vehicle_systems.tankStructure.TankCollisionPartNames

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

### vehicle_systems.tankStructure.TankCollisionPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.tankStructure.TankCollisionPartNames", 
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

### vehicle_systems.tankStructure.TankNodeNames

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

### vehicle_systems.tankStructure.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.tankStructure.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.tankStructure.TankPartIndexes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.tankStructure.TankPartNames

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

### vehicle_systems.tankStructure.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.tankStructure.TankPartNames", 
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

### vehicle_systems.tankStructure.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.tankStructure.TankPartNames", 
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

### vehicle_systems.tankStructure.TankRenderMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ARMOR_WIDTH_COLLISION", 
    "CLIENT_COLLISION", 
    "CRASH", 
    "CRASH_COLLISION", 
    "DISABLE", 
    "NORMAL", 
    "OVERLAY_COLLISION", 
    "SERVER_COLLISION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.tankStructure.TankSoundObjectsIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.tankStructure.UNDAMAGED_SKELETON

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "chassis", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "hull", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "turret", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "gun", 
      "type": "__builtin__.list"
    }
  ], 
  "class": "vehicle_systems.tankStructure.VehiclePartsTuple"
}

### vehicle_systems.tankStructure.VehiclePartName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "_IDX_TO_NAME", 
    "_NAME_TO_IDX", 
    "getIdx", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.tankStructure.VehiclePartName.getIdx

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.tankStructure.VehiclePartName", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.tankStructure.VehiclePartName.getName

- Kind: method
- Signature: (cls, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.tankStructure.VehiclePartName", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.tankStructure.VehiclePartsTuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehiclePartsTuple(chassis, hull, turret, gun)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chassis", 
    "gun", 
    "hull", 
    "turret"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.tankStructure.VehiclePartsTuple._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.tankStructure.VehiclePartsTuple", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.tankStructure.VehiclePartsTuple._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehiclePartsTuple object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.tankStructure.VehiclePartsTuple", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.tankStructure.VehiclePartsTuple._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehiclePartsTuple object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.tankStructure.VehiclePartsTuple", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### vehicle_systems.tankStructure.VehiclePartsTuple.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.tankStructure.VehiclePartsTuple"
}

### vehicle_systems.tankStructure.VehiclePartsTuple.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.tankStructure.VehiclePartsTuple"
}

### vehicle_systems.tankStructure.VehiclePartsTuple.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.tankStructure.VehiclePartsTuple"
}

### vehicle_systems.tankStructure.VehiclePartsTuple.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.tankStructure.VehiclePartsTuple"
}

### vehicle_systems.tankStructure._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### vehicle_systems.tankStructure.getCollisionModelsFromDesc

- Kind: function
- Signature: (vehicleDesc, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDesc", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.tankStructure.getCrashedSkeleton

- Kind: function
- Signature: (vehicleDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.tankStructure.getPartModelsFromDesc

- Kind: function
- Signature: (vehicleDesc, modelsSetParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDesc", 
      "modelsSetParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.tankStructure.getVehicleAABB

- Kind: function
- Signature: (collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "collisions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.tankStructure.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### vehicle_systems.tankStructure.selectItemByTankSize

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "tankSizeLowerBounds", 
      "items", 
      "default", 
      "aabb"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 325, 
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

- vehicle_systems.tankStructure.CgfTankNodes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.ColliderTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.DetachedTurretPartIndexes — DECLARES_METHOD → vehicle_systems.tankStructure.DetachedTurretPartIndexes.getName (Runtime class dictionary)
- vehicle_systems.tankStructure.DetachedTurretPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.DetachedTurretPartNames — DECLARES_METHOD → vehicle_systems.tankStructure.DetachedTurretPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.tankStructure.DetachedTurretPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.ModelStates — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.ModelsSetParams — DECLARES_METHOD → vehicle_systems.tankStructure.ModelsSetParams._asdict (Runtime class dictionary)
- vehicle_systems.tankStructure.ModelsSetParams — DECLARES_METHOD → vehicle_systems.tankStructure.ModelsSetParams._make (Runtime class dictionary)
- vehicle_systems.tankStructure.ModelsSetParams — DECLARES_METHOD → vehicle_systems.tankStructure.ModelsSetParams._replace (Runtime class dictionary)
- vehicle_systems.tankStructure.ModelsSetParams — DECLARES_PROPERTY → vehicle_systems.tankStructure.ModelsSetParams.attachments (Runtime property descriptor)
- vehicle_systems.tankStructure.ModelsSetParams — DECLARES_PROPERTY → vehicle_systems.tankStructure.ModelsSetParams.skin (Runtime property descriptor)
- vehicle_systems.tankStructure.ModelsSetParams — DECLARES_PROPERTY → vehicle_systems.tankStructure.ModelsSetParams.state (Runtime property descriptor)
- vehicle_systems.tankStructure.ModelsSetParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.tankStructure.TankCollisionPartNames — DECLARES_METHOD → vehicle_systems.tankStructure.TankCollisionPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.tankStructure.TankCollisionPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.TankPartIndexes — DECLARES_METHOD → vehicle_systems.tankStructure.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_systems.tankStructure.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.TankPartNames — DECLARES_METHOD → vehicle_systems.tankStructure.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.tankStructure.TankPartNames — DECLARES_METHOD → vehicle_systems.tankStructure.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.tankStructure.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.TankRenderMode — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.TankSoundObjectsIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.VehiclePartName — DECLARES_METHOD → vehicle_systems.tankStructure.VehiclePartName.getIdx (Runtime class dictionary)
- vehicle_systems.tankStructure.VehiclePartName — DECLARES_METHOD → vehicle_systems.tankStructure.VehiclePartName.getName (Runtime class dictionary)
- vehicle_systems.tankStructure.VehiclePartName — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.VehiclePartsTuple — DECLARES_METHOD → vehicle_systems.tankStructure.VehiclePartsTuple._asdict (Runtime class dictionary)
- vehicle_systems.tankStructure.VehiclePartsTuple — DECLARES_METHOD → vehicle_systems.tankStructure.VehiclePartsTuple._make (Runtime class dictionary)
- vehicle_systems.tankStructure.VehiclePartsTuple — DECLARES_METHOD → vehicle_systems.tankStructure.VehiclePartsTuple._replace (Runtime class dictionary)
- vehicle_systems.tankStructure.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_systems.tankStructure.VehiclePartsTuple.chassis (Runtime property descriptor)
- vehicle_systems.tankStructure.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_systems.tankStructure.VehiclePartsTuple.gun (Runtime property descriptor)
- vehicle_systems.tankStructure.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_systems.tankStructure.VehiclePartsTuple.hull (Runtime property descriptor)
- vehicle_systems.tankStructure.VehiclePartsTuple — DECLARES_PROPERTY → vehicle_systems.tankStructure.VehiclePartsTuple.turret (Runtime property descriptor)
- vehicle_systems.tankStructure.VehiclePartsTuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.tankStructure — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.tankStructure — EXPOSES_RUNTIME_INSTANCE → vehicle_systems.tankStructure.VehiclePartsTuple (Instance found in module global namespace)
- vehicle_systems.tankStructure — IMPORTS → Math (Runtime module namespace reference)
- vehicle_systems.tankStructure — IMPORTS → logging (Runtime module namespace reference)
- vehicle_systems.tankStructure — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:25Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 41 relationships.
