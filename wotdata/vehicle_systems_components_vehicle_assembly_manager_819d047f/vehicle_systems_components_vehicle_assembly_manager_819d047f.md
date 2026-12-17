# vehicle_systems.components.vehicle_assembly_manager runtime API

- Module: vehicle_systems.components.vehicle_assembly_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:19Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### vehicle_systems.components.vehicle_assembly_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "Assembler", 
    "CGF", 
    "ClientWorld", 
    "CompositionReadinessNotifier", 
    "Compound", 
    "DecalsAssembler", 
    "GenericComponents", 
    "GpuDecals", 
    "GunInfoAssembler", 
    "HangarVehicleStateSwitcherSystem", 
    "IS_UE_EDITOR", 
    "ModelStates", 
    "MultiGunRecoilAssembler", 
    "RecoilAssembler", 
    "SwingingAnimationManager", 
    "TankNodeNames", 
    "TankPartNames", 
    "TankRenderMode", 
    "TurretGunRotationAssembler", 
    "TurretJointRotationAssembler", 
    "VariableStorageComponent", 
    "VehicleAssemblySystem", 
    "Vehicular", 
    "_AssemblerData", 
    "_isAlive", 
    "_logger", 
    "absolute_import", 
    "getClientWorld", 
    "logging", 
    "namedtuple", 
    "typing", 
    "veh_comp", 
    "vehicle_variable_storage"
  ]
}

### vehicle_systems.components.vehicle_assembly_manager.Assembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AccessReactions", 
    "NodeFollowerAccess", 
    "_replaceWithNodeDriver", 
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicle_assembly_manager.Assembler._replaceWithNodeDriver

- Kind: method
- Signature: (go, appearance, queue, nodeFollowerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.Assembler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "go", 
      "appearance", 
      "queue", 
      "nodeFollowerAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.Assembler.assemble

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.Assembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.Assembler.checkSlotMarker

- Kind: method
- Signature: (self, slotMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.Assembler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.ClientWorld

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AllWorlds", 
    "BATTLE", 
    "EDITOR", 
    "HANGAR", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

### vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier.assemble

- Kind: method
- Signature: (self, gameObject, slotMarker, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "slotMarker", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier.checkSlotMarker

- Kind: method
- Signature: (self, slotMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_SLOTS", 
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

### vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler.assemble

- Kind: method
- Signature: (self, gameObject, slotMarker, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "slotMarker", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler.checkSlotMarker

- Kind: method
- Signature: (self, slotMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AccessReactions", 
    "VariableStorageAccess", 
    "_SLOTS", 
    "_isStorageRequired", 
    "assemble", 
    "checkSlotMarker", 
    "update"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

### vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler._isStorageRequired

- Kind: method
- Signature: (typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler.assemble

- Kind: method
- Signature: (self, gameObject, slotMarker, queue, varStorageAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameObject", 
      "slotMarker", 
      "queue", 
      "varStorageAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler.checkSlotMarker

- Kind: method
- Signature: (self, slotMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler.update

- Kind: method
- Signature: (appearance, varName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "appearance", 
      "varName", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.HangarVehicleStateSwitcherSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Reactions", 
    "SwitcherActivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.vehicle_assembly_manager.HangarVehicleStateSwitcherSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.HangarVehicleStateSwitcherSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.IS_UE_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_systems.components.vehicle_assembly_manager.ModelStates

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

### vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_SLOTS", 
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler"
  ]
}

### vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler.assemble

- Kind: method
- Signature: (self, gameObject, slotMarker, queue, nodeFollowerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameObject", 
      "slotMarker", 
      "queue", 
      "nodeFollowerAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler.checkSlotMarker

- Kind: method
- Signature: (self, slotMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AccessReactions", 
    "_SLOTS", 
    "_createComponent", 
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

### vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler._createComponent

- Kind: method
- Signature: (self, gameObject, appearance, queue, nodeFollowerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameObject", 
      "appearance", 
      "queue", 
      "nodeFollowerAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler.assemble

- Kind: method
- Signature: (self, gameObject, _, queue, nodeFollowerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameObject", 
      "_", 
      "queue", 
      "nodeFollowerAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler.checkSlotMarker

- Kind: method
- Signature: (self, slotMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AccessReactions", 
    "LodCalculatorAccess", 
    "TransformAccess", 
    "_SwingingAnimationManager__assembleSwinging", 
    "_SwingingAnimationManager__createSwingingAnimator", 
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

### vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager._SwingingAnimationManager__assembleSwinging

- Kind: method
- Signature: (self, gameObject, appearance, queue, lodCalculatorAccess, transformAccess, nodeFollowerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "gameObject", 
      "appearance", 
      "queue", 
      "lodCalculatorAccess", 
      "transformAccess", 
      "nodeFollowerAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager._SwingingAnimationManager__createSwingingAnimator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "queue", 
      "gameObject", 
      "transformAccess", 
      "vehicleDesc", 
      "basisMatrix", 
      "appearanceGo", 
      "lodLink"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager.assemble

- Kind: method
- Signature: (self, gameObject, slotMarker, queue, lodCalculatorAccess, transformAccess, nodeFollowerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "gameObject", 
      "slotMarker", 
      "queue", 
      "lodCalculatorAccess", 
      "transformAccess", 
      "nodeFollowerAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager.checkSlotMarker

- Kind: method
- Signature: (self, slotMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.TankNodeNames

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

### vehicle_systems.components.vehicle_assembly_manager.TankPartNames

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

### vehicle_systems.components.vehicle_assembly_manager.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TankPartNames", 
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

### vehicle_systems.components.vehicle_assembly_manager.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TankPartNames", 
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

### vehicle_systems.components.vehicle_assembly_manager.TankRenderMode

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

### vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AccessReactions", 
    "_SLOTS", 
    "_TurretGunRotationAssembler__getMatrixProvider", 
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

### vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler._TurretGunRotationAssembler__getMatrixProvider

- Kind: method
- Signature: (self, slotName, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotName", 
      "appearance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler.assemble

- Kind: method
- Signature: (self, gameObject, slotMarker, queue, nodeFollowerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameObject", 
      "slotMarker", 
      "queue", 
      "nodeFollowerAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler.checkSlotMarker

- Kind: method
- Signature: (self, slotMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AccessReactions", 
    "_SLOTS", 
    "_TurretJointRotationAssembler__getMatrixProvider", 
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

### vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler._TurretJointRotationAssembler__getMatrixProvider

- Kind: method
- Signature: (self, slotName, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotName", 
      "appearance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler.assemble

- Kind: method
- Signature: (self, gameObject, slotMarker, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "slotMarker", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler.checkSlotMarker

- Kind: method
- Signature: (self, slotMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getVarVal", 
    "modify"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent.getVarVal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent.modify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.vehicle_assembly_manager.VehicleAssemblySystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MarkerActivated", 
    "Reactions", 
    "_assemblerReactions", 
    "_assemblers", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.vehicle_assembly_manager.VehicleAssemblySystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.VehicleAssemblySystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager._AssemblerData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_AssemblerData(worldFlags, assembler)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "assembler", 
    "worldFlags"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.components.vehicle_assembly_manager._AssemblerData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager._AssemblerData", 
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

### vehicle_systems.components.vehicle_assembly_manager._AssemblerData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _AssemblerData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager._AssemblerData", 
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

### vehicle_systems.components.vehicle_assembly_manager._AssemblerData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _AssemblerData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager._AssemblerData", 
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

### vehicle_systems.components.vehicle_assembly_manager._AssemblerData.assembler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager._AssemblerData"
}

### vehicle_systems.components.vehicle_assembly_manager._AssemblerData.worldFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager._AssemblerData"
}

### vehicle_systems.components.vehicle_assembly_manager._isAlive

- Kind: function
- Signature: (appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "appearance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_assembly_manager.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager._logger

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

### vehicle_systems.components.vehicle_assembly_manager.getClientWorld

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
    "filename": "scripts/client/cgf_components/client_worlds_helpers.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_assembly_manager.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicle_systems.components.vehicle_assembly_manager.Assembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.Assembler._replaceWithNodeDriver (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.Assembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.Assembler.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.Assembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.Assembler.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.Assembler — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.ClientWorld — INHERITS → enum.IntEnum (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier — INHERITS → vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler — INHERITS → vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler._isStorageRequired (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler — INHERITS → vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.HangarVehicleStateSwitcherSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.HangarVehicleStateSwitcherSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.HangarVehicleStateSwitcherSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.ModelStates — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler — INHERITS → vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler._createComponent (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler — INHERITS → vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager._SwingingAnimationManager__assembleSwinging (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager._SwingingAnimationManager__createSwingingAnimator (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager — INHERITS → vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.TankPartNames — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TankPartNames — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.TankRenderMode — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler._TurretGunRotationAssembler__getMatrixProvider (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler — INHERITS → vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler._TurretJointRotationAssembler__getMatrixProvider (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler — INHERITS → vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent.getVarVal (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent.modify (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.VehicleAssemblySystem — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager.VehicleAssemblySystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.VehicleAssemblySystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager._AssemblerData — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager._AssemblerData._asdict (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager._AssemblerData — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager._AssemblerData._make (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager._AssemblerData — DECLARES_METHOD → vehicle_systems.components.vehicle_assembly_manager._AssemblerData._replace (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager._AssemblerData — DECLARES_PROPERTY → vehicle_systems.components.vehicle_assembly_manager._AssemblerData.assembler (Runtime property descriptor)
- vehicle_systems.components.vehicle_assembly_manager._AssemblerData — DECLARES_PROPERTY → vehicle_systems.components.vehicle_assembly_manager._AssemblerData.worldFlags (Runtime property descriptor)
- vehicle_systems.components.vehicle_assembly_manager._AssemblerData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.components.vehicle_assembly_manager — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager — IMPORTS → Compound (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager — IMPORTS → GenericComponents (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager — IMPORTS → GpuDecals (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager — IMPORTS → Vehicular (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager — IMPORTS → logging (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager — IMPORTS → typing (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager — IMPORTS → vehicle_systems.components.vehicle_variable_storage (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager — IMPORTS → vehicle_systems.vehicle_composition (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:19Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 65 relationships.
