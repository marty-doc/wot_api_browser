# VehiclesSpawnListStorageCommon runtime API

- Module: VehiclesSpawnListStorageCommon
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:56Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### VehiclesSpawnListStorageCommon

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "VehicleSpawnData", 
    "absolute_import", 
    "convertTuplesToVehicleSpawnData", 
    "convertVehicleSpawnDataToTuples", 
    "namedtuple"
  ]
}

### VehiclesSpawnListStorageCommon.VehicleSpawnData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleSpawnData(vehicleCD, outfitCD)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "outfitCD", 
    "vehicleCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VehiclesSpawnListStorageCommon.VehicleSpawnData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehiclesSpawnListStorageCommon.VehicleSpawnData", 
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

### VehiclesSpawnListStorageCommon.VehicleSpawnData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleSpawnData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VehiclesSpawnListStorageCommon.VehicleSpawnData", 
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

### VehiclesSpawnListStorageCommon.VehicleSpawnData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleSpawnData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VehiclesSpawnListStorageCommon.VehicleSpawnData", 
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

### VehiclesSpawnListStorageCommon.VehicleSpawnData.outfitCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehiclesSpawnListStorageCommon.VehicleSpawnData"
}

### VehiclesSpawnListStorageCommon.VehicleSpawnData.vehicleCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehiclesSpawnListStorageCommon.VehicleSpawnData"
}

### VehiclesSpawnListStorageCommon.convertTuplesToVehicleSpawnData

- Kind: function
- Signature: (tuples)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tuples"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/VehiclesSpawnListStorageCommon.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehiclesSpawnListStorageCommon.convertVehicleSpawnDataToTuples

- Kind: function
- Signature: (spawnData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "spawnData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/VehiclesSpawnListStorageCommon.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehiclesSpawnListStorageCommon.namedtuple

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

- VehiclesSpawnListStorageCommon.VehicleSpawnData — DECLARES_METHOD → VehiclesSpawnListStorageCommon.VehicleSpawnData._asdict (Runtime class dictionary)
- VehiclesSpawnListStorageCommon.VehicleSpawnData — DECLARES_METHOD → VehiclesSpawnListStorageCommon.VehicleSpawnData._make (Runtime class dictionary)
- VehiclesSpawnListStorageCommon.VehicleSpawnData — DECLARES_METHOD → VehiclesSpawnListStorageCommon.VehicleSpawnData._replace (Runtime class dictionary)
- VehiclesSpawnListStorageCommon.VehicleSpawnData — DECLARES_PROPERTY → VehiclesSpawnListStorageCommon.VehicleSpawnData.outfitCD (Runtime property descriptor)
- VehiclesSpawnListStorageCommon.VehicleSpawnData — DECLARES_PROPERTY → VehiclesSpawnListStorageCommon.VehicleSpawnData.vehicleCD (Runtime property descriptor)
- VehiclesSpawnListStorageCommon.VehicleSpawnData — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:56Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 6 relationships.
