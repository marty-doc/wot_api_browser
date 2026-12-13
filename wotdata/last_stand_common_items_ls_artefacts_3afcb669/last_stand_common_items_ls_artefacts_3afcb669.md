# last_stand_common.items.ls_artefacts runtime API

- Module: last_stand_common.items.ls_artefacts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:45Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### last_stand_common.items.ls_artefacts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DynComponentsGroupEquipment", 
    "LSEquipment", 
    "LSEquipmentVariant", 
    "TYPE_CHECKING", 
    "_xml", 
    "absolute_import", 
    "formatVehicleInfoString", 
    "namedtuple"
  ]
}

### last_stand_common.items.ls_artefacts.DynComponentsGroupEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readConfig", 
    "durationSeconds", 
    "dynComponentsGroups"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### last_stand_common.items.ls_artefacts.DynComponentsGroupEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.items.ls_artefacts.DynComponentsGroupEquipment"
}

### last_stand_common.items.ls_artefacts.LSEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_fallbackVariant", 
    "_readConfig", 
    "_readVariant", 
    "equipmentItem", 
    "fallbackVariant", 
    "getVariant", 
    "usageCost", 
    "variantIdFormat", 
    "variants"
  ], 
  "bases": [
    "items.artefacts.DynComponentsGroupEquipment"
  ]
}

### last_stand_common.items.ls_artefacts.LSEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipment"
}

### last_stand_common.items.ls_artefacts.LSEquipment._readVariant

- Kind: method
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipment"
}

### last_stand_common.items.ls_artefacts.LSEquipment.fallbackVariant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipment"
}

### last_stand_common.items.ls_artefacts.LSEquipment.getVariant

- Kind: method
- Signature: (self, vehTypeDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipment"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

LSEquipmentVariant(id, cooldownSeconds, durationSeconds, usageCost, equipmentItem, dynComponentsGroups)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cooldownSeconds", 
    "durationSeconds", 
    "dynComponentsGroups", 
    "equipmentItem", 
    "id", 
    "usageCost"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new LSEquipmentVariant object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new LSEquipmentVariant object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant.cooldownSeconds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant.durationSeconds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant.dynComponentsGroups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant.equipmentItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant.usageCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### last_stand_common.items.ls_artefacts.formatVehicleInfoString

- Kind: function
- Signature: (fmtStr, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand_common.items.ls_artefacts.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- last_stand_common.items.ls_artefacts.DynComponentsGroupEquipment — DECLARES_METHOD → last_stand_common.items.ls_artefacts.DynComponentsGroupEquipment._readConfig (Runtime class dictionary)
- last_stand_common.items.ls_artefacts.DynComponentsGroupEquipment — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant — DECLARES_METHOD → last_stand_common.items.ls_artefacts.LSEquipmentVariant._asdict (Runtime class dictionary)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant — DECLARES_METHOD → last_stand_common.items.ls_artefacts.LSEquipmentVariant._make (Runtime class dictionary)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant — DECLARES_METHOD → last_stand_common.items.ls_artefacts.LSEquipmentVariant._replace (Runtime class dictionary)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant — DECLARES_PROPERTY → last_stand_common.items.ls_artefacts.LSEquipmentVariant.cooldownSeconds (Runtime property descriptor)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant — DECLARES_PROPERTY → last_stand_common.items.ls_artefacts.LSEquipmentVariant.durationSeconds (Runtime property descriptor)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant — DECLARES_PROPERTY → last_stand_common.items.ls_artefacts.LSEquipmentVariant.dynComponentsGroups (Runtime property descriptor)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant — DECLARES_PROPERTY → last_stand_common.items.ls_artefacts.LSEquipmentVariant.equipmentItem (Runtime property descriptor)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant — DECLARES_PROPERTY → last_stand_common.items.ls_artefacts.LSEquipmentVariant.id (Runtime property descriptor)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant — DECLARES_PROPERTY → last_stand_common.items.ls_artefacts.LSEquipmentVariant.usageCost (Runtime property descriptor)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand_common.items.ls_artefacts.LSEquipment — DECLARES_METHOD → last_stand_common.items.ls_artefacts.LSEquipment._readConfig (Runtime class dictionary)
- last_stand_common.items.ls_artefacts.LSEquipment — DECLARES_METHOD → last_stand_common.items.ls_artefacts.LSEquipment._readVariant (Runtime class dictionary)
- last_stand_common.items.ls_artefacts.LSEquipment — DECLARES_METHOD → last_stand_common.items.ls_artefacts.LSEquipment.getVariant (Runtime class dictionary)
- last_stand_common.items.ls_artefacts.LSEquipment — DECLARES_PROPERTY → last_stand_common.items.ls_artefacts.LSEquipment.fallbackVariant (Runtime property descriptor)
- last_stand_common.items.ls_artefacts.LSEquipment — INHERITS → items.artefacts.DynComponentsGroupEquipment (Runtime class __bases__)
- last_stand_common.items.ls_artefacts — IMPORTS → items._xml (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:45Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 18 relationships.
