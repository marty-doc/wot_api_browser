# items runtime API

- Module: items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:38Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "EQUIPMENT_TYPES", 
    "EQUIPMENT_TYPE_NAMES", 
    "HEAL_GROUP_HEAL_POINT", 
    "HEAL_GROUP_HOT", 
    "IS_CLIENT", 
    "ITEM_DEFS_PATH", 
    "ITEM_OPERATION", 
    "ITEM_TYPES", 
    "ITEM_TYPE_INDICES", 
    "ITEM_TYPE_NAMES", 
    "ItemsPrices", 
    "PREDEFINED_HEAL_GROUPS", 
    "ResMgr", 
    "SIMPLE_ITEM_TYPE_INDICES", 
    "SIMPLE_ITEM_TYPE_NAMES", 
    "SoftException", 
    "UNDEFINED_ITEM_CD", 
    "VEHICLE_COMPONENT_TYPE_INDICES", 
    "VEHICLE_COMPONENT_TYPE_NAMES", 
    "VehicleDescrCrew", 
    "_g_itemTypes", 
    "_readItemTypes", 
    "_xml", 
    "abilities_manager", 
    "absolute_import", 
    "allianceFromVehicleCD", 
    "artefacts", 
    "artefacts_helpers", 
    "attributes_helpers", 
    "avatars", 
    "badges_common", 
    "basic_item", 
    "battle_royale", 
    "clearXMLCache", 
    "combined_crew_skill", 
    "common_extras", 
    "components", 
    "crew_junk_convert_helper", 
    "customization_slot_tags_validator", 
    "customizations", 
    "decodeEnum", 
    "descr_modify_attrs", 
    "descr_modify_attrs_allowed", 
    "filterIntCDsByItemType", 
    "getTypeInfoByIndex", 
    "getTypeInfoByName", 
    "getTypeOfCompactDescr", 
    "getVehicleAlliance", 
    "i18n", 
    "init", 
    "intern", 
    "isFromSameAlliance", 
    "item_price", 
    "long", 
    "makeIntCompactDescrByID", 
    "named_vector", 
    "nations", 
    "params_utils", 
    "parseIntCompactDescr", 
    "passports", 
    "perks", 
    "readers", 
    "reduce", 
    "special_crew", 
    "stun", 
    "tankman_flags", 
    "tankmen", 
    "tankmen_cfg", 
    "type_traits", 
    "typing", 
    "unpackByte", 
    "utils", 
    "vehicle_items", 
    "vehicle_mechanics_types", 
    "vehicles", 
    "viewitems", 
    "writers"
  ]
}

### items.EQUIPMENT_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

### items.HEAL_GROUP_HEAL_POINT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.HEAL_GROUP_HOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.ITEM_DEFS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.ITEM_OPERATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "UPGRADE"
  ], 
  "bases": []
}

### items.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### items.ITEM_TYPE_INDICES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### items.ItemsPrices

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_tuplePrice", 
    "copy", 
    "get", 
    "getCrystalPrice", 
    "getPrice", 
    "getPrices", 
    "getSpecialItemPrices", 
    "hasPriceIn", 
    "intersect", 
    "items", 
    "override", 
    "tryGetPrice", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.ItemsPrices._tuplePrice

- Kind: method
- Signature: (priceInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.getCrystalPrice

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.getPrice

- Kind: method
- Signature: (self, descriptor, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.getPrices

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.getSpecialItemPrices

- Kind: method
- Signature: (self, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.hasPriceIn

- Kind: method
- Signature: (self, descriptor, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.intersect

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.override

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.tryGetPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ItemsPrices"
}

### items.ItemsPrices.update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ItemsPrices"
}

### items.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.ResMgr.addToCache

- Kind: method
- Signature: (ftPath, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ResMgr"
}

### items.ResMgr.findFirstPathOccurrence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ResMgr"
}

### items.ResMgr.isInCache

- Kind: method
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ResMgr"
}

### items.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ResMgr"
}

### items.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.ResMgr"
}

### items.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### items.UNDEFINED_ITEM_CD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items._readItemTypes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.allianceFromVehicleCD

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.clearXMLCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.decodeEnum

- Kind: function
- Signature: (value, enum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.filterIntCDsByItemType

- Kind: function
- Signature: (intCDs, itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.getTypeInfoByIndex

- Kind: function
- Signature: (typeIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.getTypeInfoByName

- Kind: function
- Signature: (typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.getVehicleAlliance

- Kind: function
- Signature: (vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.init

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true
}

### items.isFromSameAlliance

- Kind: function
- Signature: (typeCD1, typeCD2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.makeIntCompactDescrByID

- Kind: function
- Signature: (itemTypeName, nationID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.reduce

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

Attributes JSON:
{
  "callable": true
}

### items.unpackByte

- Kind: function
- Signature: (char)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- items.ItemsPrices — DECLARES_METHOD → items.ItemsPrices._tuplePrice (Runtime class dictionary)
- items.ItemsPrices — DECLARES_METHOD → items.ItemsPrices.copy (Runtime class dictionary)
- items.ItemsPrices — DECLARES_METHOD → items.ItemsPrices.get (Runtime class dictionary)
- items.ItemsPrices — DECLARES_METHOD → items.ItemsPrices.getCrystalPrice (Runtime class dictionary)
- items.ItemsPrices — DECLARES_METHOD → items.ItemsPrices.getPrice (Runtime class dictionary)
- items.ItemsPrices — DECLARES_METHOD → items.ItemsPrices.getPrices (Runtime class dictionary)
- items.ItemsPrices — DECLARES_METHOD → items.ItemsPrices.getSpecialItemPrices (Runtime class dictionary)
- items.ItemsPrices — DECLARES_METHOD → items.ItemsPrices.hasPriceIn (Runtime class dictionary)
- items.ItemsPrices — DECLARES_METHOD → items.ItemsPrices.intersect (Runtime class dictionary)
- items.ItemsPrices — DECLARES_METHOD → items.ItemsPrices.items (Runtime class dictionary)
- items.ItemsPrices — DECLARES_METHOD → items.ItemsPrices.override (Runtime class dictionary)
- items.ItemsPrices — DECLARES_METHOD → items.ItemsPrices.tryGetPrice (Runtime class dictionary)
- items.ItemsPrices — DECLARES_METHOD → items.ItemsPrices.update (Runtime class dictionary)
- items.ItemsPrices — INHERITS → __builtin__.object (Runtime class __bases__)
- items.ResMgr — DECLARES_METHOD → items.ResMgr.addToCache (Runtime class dictionary)
- items.ResMgr — DECLARES_METHOD → items.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- items.ResMgr — DECLARES_METHOD → items.ResMgr.isInCache (Runtime class dictionary)
- items.ResMgr — DECLARES_METHOD → items.ResMgr.openSection (Runtime class dictionary)
- items.ResMgr — DECLARES_METHOD → items.ResMgr.purge (Runtime class dictionary)
- items.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- items.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.long — INHERITS → __builtin__.object (Runtime class __bases__)
- items — EXPOSES_RUNTIME_INSTANCE → items.EQUIPMENT_TYPES (Instance found in module global namespace)
- items — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- items — IMPORTS → helpers.i18n (Runtime module namespace reference)
- items — IMPORTS → items.VehicleDescrCrew (Runtime module namespace reference)
- items — IMPORTS → items._xml (Runtime module namespace reference)
- items — IMPORTS → items.abilities_manager (Runtime module namespace reference)
- items — IMPORTS → items.artefacts (Runtime module namespace reference)
- items — IMPORTS → items.artefacts_helpers (Runtime module namespace reference)
- items — IMPORTS → items.attributes_helpers (Runtime module namespace reference)
- items — IMPORTS → items.avatars (Runtime module namespace reference)
- items — IMPORTS → items.badges_common (Runtime module namespace reference)
- items — IMPORTS → items.basic_item (Runtime module namespace reference)
- items — IMPORTS → items.battle_royale (Runtime module namespace reference)
- items — IMPORTS → items.combined_crew_skill (Runtime module namespace reference)
- items — IMPORTS → items.common_extras (Runtime module namespace reference)
- items — IMPORTS → items.components (Runtime module namespace reference)
- items — IMPORTS → items.crew_junk_convert_helper (Runtime module namespace reference)
- items — IMPORTS → items.customization_slot_tags_validator (Runtime module namespace reference)
- items — IMPORTS → items.customizations (Runtime module namespace reference)
- items — IMPORTS → items.descr_modify_attrs (Runtime module namespace reference)
- items — IMPORTS → items.descr_modify_attrs_allowed (Runtime module namespace reference)
- items — IMPORTS → items.item_price (Runtime module namespace reference)
- items — IMPORTS → items.named_vector (Runtime module namespace reference)
- items — IMPORTS → items.params_utils (Runtime module namespace reference)
- items — IMPORTS → items.passports (Runtime module namespace reference)
- items — IMPORTS → items.perks (Runtime module namespace reference)
- items — IMPORTS → items.readers (Runtime module namespace reference)
- items — IMPORTS → items.special_crew (Runtime module namespace reference)
- items — IMPORTS → items.stun (Runtime module namespace reference)
- items — IMPORTS → items.tankman_flags (Runtime module namespace reference)
- items — IMPORTS → items.tankmen (Runtime module namespace reference)
- items — IMPORTS → items.tankmen_cfg (Runtime module namespace reference)
- items — IMPORTS → items.type_traits (Runtime module namespace reference)
- items — IMPORTS → items.utils (Runtime module namespace reference)
- items — IMPORTS → items.vehicle_items (Runtime module namespace reference)
- items — IMPORTS → items.vehicle_mechanics_types (Runtime module namespace reference)
- items — IMPORTS → items.vehicles (Runtime module namespace reference)
- items — IMPORTS → items.writers (Runtime module namespace reference)
- items — IMPORTS → nations (Runtime module namespace reference)
- items — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:38Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 63 relationships.
