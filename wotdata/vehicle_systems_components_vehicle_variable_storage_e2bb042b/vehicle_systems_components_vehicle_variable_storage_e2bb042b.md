# vehicle_systems.components.vehicle_variable_storage runtime API

- Module: vehicle_systems.components.vehicle_variable_storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:21Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### vehicle_systems.components.vehicle_variable_storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CGF", 
    "Math", 
    "TankPartIndexes", 
    "VEHICLE_CLASSES", 
    "VEHICLE_CLASS_INDICES", 
    "VariableStorageComponent", 
    "VehicleGunVars", 
    "VehicleRootVars", 
    "_logger", 
    "absolute_import", 
    "createForRoot", 
    "enum", 
    "getVariableValuesForGun", 
    "logging", 
    "typing", 
    "update"
  ]
}

### vehicle_systems.components.vehicle_variable_storage.TankPartIndexes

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

### vehicle_systems.components.vehicle_variable_storage.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_variable_storage.TankPartIndexes", 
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

### vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent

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

### vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent.getVarVal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent.modify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.vehicle_variable_storage.VehicleGunVars

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GUN_CALIBER", 
    "GUN_LENGTH", 
    "MUZZLE_BRAKE", 
    "TIME_BETWEEN_SHOTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### vehicle_systems.components.vehicle_variable_storage.VehicleRootVars

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "MAX_HEALTH", 
    "TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### vehicle_systems.components.vehicle_variable_storage._logger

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

### vehicle_systems.components.vehicle_variable_storage.createForRoot

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_variable_storage.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_variable_storage.getVariableValuesForGun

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
    "filename": "scripts/client/vehicle_systems/components/vehicle_variable_storage.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_variable_storage.update

- Kind: function
- Signature: (go, varName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "go", 
      "varName", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_variable_storage.py", 
    "first_line": 78, 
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

- vehicle_systems.components.vehicle_variable_storage.TankPartIndexes — DECLARES_METHOD → vehicle_systems.components.vehicle_variable_storage.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_systems.components.vehicle_variable_storage.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent — DECLARES_METHOD → vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent.getVarVal (Runtime class dictionary)
- vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent — DECLARES_METHOD → vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent.modify (Runtime class dictionary)
- vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- vehicle_systems.components.vehicle_variable_storage.VehicleGunVars — INHERITS → enum.Enum (Runtime class __bases__)
- vehicle_systems.components.vehicle_variable_storage.VehicleRootVars — INHERITS → enum.Enum (Runtime class __bases__)
- vehicle_systems.components.vehicle_variable_storage — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.components.vehicle_variable_storage — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.components.vehicle_variable_storage — IMPORTS → Math (Runtime module namespace reference)
- vehicle_systems.components.vehicle_variable_storage — IMPORTS → enum (Runtime module namespace reference)
- vehicle_systems.components.vehicle_variable_storage — IMPORTS → logging (Runtime module namespace reference)
- vehicle_systems.components.vehicle_variable_storage — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:21Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 13 relationships.
