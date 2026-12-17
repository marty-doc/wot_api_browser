# common_tank_structure runtime API

- Module: common_tank_structure
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:53:09Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### common_tank_structure

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CGF", 
    "UNKNOWN_RESPAWN_ID", 
    "VehicleAppearanceCacheInfo", 
    "absolute_import", 
    "namedtuple"
  ]
}

### common_tank_structure.UNKNOWN_RESPAWN_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### common_tank_structure.VehicleAppearanceCacheInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleAppearanceCacheInfo(typeDescr, health, isCrewActive, isTurretDetached, outfitCD, forceDynAttachmentLoading, entityGameObject, respawnID)

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entityGameObject", 
    "forceDynAttachmentLoading", 
    "health", 
    "isCrewActive", 
    "isTurretDetached", 
    "outfitCD", 
    "respawnID", 
    "typeDescr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### common_tank_structure.VehicleAppearanceCacheInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo", 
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

### common_tank_structure.VehicleAppearanceCacheInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleAppearanceCacheInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo", 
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

### common_tank_structure.VehicleAppearanceCacheInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleAppearanceCacheInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo", 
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

### common_tank_structure.VehicleAppearanceCacheInfo.entityGameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo.forceDynAttachmentLoading

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo.isCrewActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo.outfitCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo.respawnID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.namedtuple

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

- common_tank_structure.VehicleAppearanceCacheInfo — DECLARES_METHOD → common_tank_structure.VehicleAppearanceCacheInfo._asdict (Runtime class dictionary)
- common_tank_structure.VehicleAppearanceCacheInfo — DECLARES_METHOD → common_tank_structure.VehicleAppearanceCacheInfo._make (Runtime class dictionary)
- common_tank_structure.VehicleAppearanceCacheInfo — DECLARES_METHOD → common_tank_structure.VehicleAppearanceCacheInfo._replace (Runtime class dictionary)
- common_tank_structure.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → common_tank_structure.VehicleAppearanceCacheInfo.entityGameObject (Runtime property descriptor)
- common_tank_structure.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → common_tank_structure.VehicleAppearanceCacheInfo.forceDynAttachmentLoading (Runtime property descriptor)
- common_tank_structure.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → common_tank_structure.VehicleAppearanceCacheInfo.health (Runtime property descriptor)
- common_tank_structure.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → common_tank_structure.VehicleAppearanceCacheInfo.isCrewActive (Runtime property descriptor)
- common_tank_structure.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → common_tank_structure.VehicleAppearanceCacheInfo.isTurretDetached (Runtime property descriptor)
- common_tank_structure.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → common_tank_structure.VehicleAppearanceCacheInfo.outfitCD (Runtime property descriptor)
- common_tank_structure.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → common_tank_structure.VehicleAppearanceCacheInfo.respawnID (Runtime property descriptor)
- common_tank_structure.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → common_tank_structure.VehicleAppearanceCacheInfo.typeDescr (Runtime property descriptor)
- common_tank_structure.VehicleAppearanceCacheInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- common_tank_structure — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:53:09Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 13 relationships.
