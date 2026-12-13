# blueprints.FragmentTypes runtime API

- Module: blueprints.FragmentTypes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:06Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### blueprints.FragmentTypes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BlueprintFragment", 
    "BlueprintTypes", 
    "BlueprintsException", 
    "ITEM_TYPES", 
    "IntelligenceDataFragment", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "NationalBlueprintFragment", 
    "VehicleBlueprintFragment", 
    "_LEGACY_SENTINEL_VEHICLE_ID", 
    "_NATION_IDS", 
    "_NO_NATION_ID", 
    "_getFragmentSpecs", 
    "_makeIntCompDescr", 
    "absolute_import", 
    "fromIntFragmentCD", 
    "g_cache", 
    "getAllResearchableVehicles", 
    "getFragmentSpecs", 
    "getFragmentType", 
    "isSimilar", 
    "isUniversalFragment", 
    "isValidFragment", 
    "isValidFragmentType", 
    "long", 
    "lru_cache", 
    "nations", 
    "normalizeFragment", 
    "round_py2_style", 
    "toIntFragmentCD", 
    "typing", 
    "upgradeLegacyFragmentCD", 
    "vehicles", 
    "wchoices"
  ]
}

### blueprints.FragmentTypes.BlueprintFragment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "FTYPE", 
    "decayExtraFragments", 
    "fromIntFragmentCD", 
    "getRequiredFragmentCounts", 
    "getRequiredIntelligenceDataCounts", 
    "getXPValueForFragments", 
    "isUniversal", 
    "makeIntCompDescr", 
    "nationID", 
    "total", 
    "vehTypeCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### blueprints.FragmentTypes.BlueprintFragment.decayExtraFragments

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintFragment.fromIntFragmentCD

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintFragment.getRequiredFragmentCounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintFragment.getRequiredIntelligenceDataCounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintFragment.getXPValueForFragments

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintFragment.isUniversal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintFragment.makeIntCompDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintFragment.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment"
}

### blueprints.FragmentTypes.BlueprintTypes

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

### blueprints.FragmentTypes.BlueprintsException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### blueprints.FragmentTypes.ITEM_TYPES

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

### blueprints.FragmentTypes.IntelligenceDataFragment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FTYPE", 
    "isUniversal", 
    "nationID"
  ], 
  "bases": [
    "blueprints.FragmentTypes.BlueprintFragment"
  ]
}

### blueprints.FragmentTypes.IntelligenceDataFragment.isUniversal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.IntelligenceDataFragment"
}

### blueprints.FragmentTypes.IntelligenceDataFragment.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "blueprints.FragmentTypes.IntelligenceDataFragment"
}

### blueprints.FragmentTypes.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.NationalBlueprintFragment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FTYPE", 
    "fromNation", 
    "isUniversal"
  ], 
  "bases": [
    "blueprints.FragmentTypes.BlueprintFragment"
  ]
}

### blueprints.FragmentTypes.NationalBlueprintFragment.fromNation

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.NationalBlueprintFragment"
}

### blueprints.FragmentTypes.NationalBlueprintFragment.isUniversal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.NationalBlueprintFragment"
}

### blueprints.FragmentTypes.VehicleBlueprintFragment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "FTYPE", 
    "_VehicleBlueprintFragment__getNationalRequiredOptions", 
    "asIntelligenceDataCD", 
    "asNationalCD", 
    "decayExtraFragments", 
    "decays", 
    "fromVehicleType", 
    "getRequiredFragmentCounts", 
    "getRequiredIntelligenceDataCounts", 
    "getXPValueForFragments", 
    "nationalRequiredOptions", 
    "progressPerFragment", 
    "require"
  ], 
  "bases": [
    "blueprints.FragmentTypes.BlueprintFragment"
  ]
}

### blueprints.FragmentTypes.VehicleBlueprintFragment._VehicleBlueprintFragment__getNationalRequiredOptions

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

### blueprints.FragmentTypes.VehicleBlueprintFragment.asIntelligenceDataCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

### blueprints.FragmentTypes.VehicleBlueprintFragment.asNationalCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

### blueprints.FragmentTypes.VehicleBlueprintFragment.decayExtraFragments

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

### blueprints.FragmentTypes.VehicleBlueprintFragment.fromVehicleType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

### blueprints.FragmentTypes.VehicleBlueprintFragment.getRequiredFragmentCounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

### blueprints.FragmentTypes.VehicleBlueprintFragment.getRequiredIntelligenceDataCounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

### blueprints.FragmentTypes.VehicleBlueprintFragment.getXPValueForFragments

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment"
}

### blueprints.FragmentTypes._LEGACY_SENTINEL_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### blueprints.FragmentTypes._NO_NATION_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### blueprints.FragmentTypes._getFragmentSpecs

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes._makeIntCompDescr

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.fromIntFragmentCD

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.g_cache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_g_cache__cfg", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "blueprints.g_cache"
}

### blueprints.FragmentTypes.getAllResearchableVehicles

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.getFragmentSpecs

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.getFragmentType

- Kind: function
- Signature: (ifragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.isSimilar

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.isUniversalFragment

- Kind: function
- Signature: (maybeFragment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.isValidFragment

- Kind: function
- Signature: (maybeFragment, defaultUnlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.isValidFragmentType

- Kind: function
- Signature: (maybeFragment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.long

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

### blueprints.FragmentTypes.lru_cache

- Kind: function
- Signature: (maxsize=100, typed=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.normalizeFragment

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.round_py2_style

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.toIntFragmentCD

- Kind: function
- Signature: (fragment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.upgradeLegacyFragmentCD

- Kind: function
- Signature: (ifragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.FragmentTypes.wchoices

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ncounts", 
    "nseq"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### blueprints.FragmentTypes.wchoices.ncounts

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.wchoices"
}

### blueprints.FragmentTypes.wchoices.nseq

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.wchoices"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- blueprints.FragmentTypes.BlueprintFragment — DECLARES_METHOD → blueprints.FragmentTypes.BlueprintFragment.decayExtraFragments (Runtime class dictionary)
- blueprints.FragmentTypes.BlueprintFragment — DECLARES_METHOD → blueprints.FragmentTypes.BlueprintFragment.fromIntFragmentCD (Runtime class dictionary)
- blueprints.FragmentTypes.BlueprintFragment — DECLARES_METHOD → blueprints.FragmentTypes.BlueprintFragment.getRequiredFragmentCounts (Runtime class dictionary)
- blueprints.FragmentTypes.BlueprintFragment — DECLARES_METHOD → blueprints.FragmentTypes.BlueprintFragment.getRequiredIntelligenceDataCounts (Runtime class dictionary)
- blueprints.FragmentTypes.BlueprintFragment — DECLARES_METHOD → blueprints.FragmentTypes.BlueprintFragment.getXPValueForFragments (Runtime class dictionary)
- blueprints.FragmentTypes.BlueprintFragment — DECLARES_METHOD → blueprints.FragmentTypes.BlueprintFragment.isUniversal (Runtime class dictionary)
- blueprints.FragmentTypes.BlueprintFragment — DECLARES_METHOD → blueprints.FragmentTypes.BlueprintFragment.makeIntCompDescr (Runtime class dictionary)
- blueprints.FragmentTypes.BlueprintFragment — DECLARES_PROPERTY → blueprints.FragmentTypes.BlueprintFragment.nationID (Runtime property descriptor)
- blueprints.FragmentTypes.BlueprintFragment — INHERITS → __builtin__.object (Runtime class __bases__)
- blueprints.FragmentTypes.BlueprintsException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- blueprints.FragmentTypes.IntelligenceDataFragment — DECLARES_METHOD → blueprints.FragmentTypes.IntelligenceDataFragment.isUniversal (Runtime class dictionary)
- blueprints.FragmentTypes.IntelligenceDataFragment — DECLARES_PROPERTY → blueprints.FragmentTypes.IntelligenceDataFragment.nationID (Runtime property descriptor)
- blueprints.FragmentTypes.IntelligenceDataFragment — INHERITS → blueprints.FragmentTypes.BlueprintFragment (Runtime class __bases__)
- blueprints.FragmentTypes.NationalBlueprintFragment — DECLARES_METHOD → blueprints.FragmentTypes.NationalBlueprintFragment.fromNation (Runtime class dictionary)
- blueprints.FragmentTypes.NationalBlueprintFragment — DECLARES_METHOD → blueprints.FragmentTypes.NationalBlueprintFragment.isUniversal (Runtime class dictionary)
- blueprints.FragmentTypes.NationalBlueprintFragment — INHERITS → blueprints.FragmentTypes.BlueprintFragment (Runtime class __bases__)
- blueprints.FragmentTypes.VehicleBlueprintFragment — DECLARES_METHOD → blueprints.FragmentTypes.VehicleBlueprintFragment._VehicleBlueprintFragment__getNationalRequiredOptions (Runtime class dictionary)
- blueprints.FragmentTypes.VehicleBlueprintFragment — DECLARES_METHOD → blueprints.FragmentTypes.VehicleBlueprintFragment.decayExtraFragments (Runtime class dictionary)
- blueprints.FragmentTypes.VehicleBlueprintFragment — DECLARES_METHOD → blueprints.FragmentTypes.VehicleBlueprintFragment.fromVehicleType (Runtime class dictionary)
- blueprints.FragmentTypes.VehicleBlueprintFragment — DECLARES_METHOD → blueprints.FragmentTypes.VehicleBlueprintFragment.getRequiredFragmentCounts (Runtime class dictionary)
- blueprints.FragmentTypes.VehicleBlueprintFragment — DECLARES_METHOD → blueprints.FragmentTypes.VehicleBlueprintFragment.getRequiredIntelligenceDataCounts (Runtime class dictionary)
- blueprints.FragmentTypes.VehicleBlueprintFragment — DECLARES_METHOD → blueprints.FragmentTypes.VehicleBlueprintFragment.getXPValueForFragments (Runtime class dictionary)
- blueprints.FragmentTypes.VehicleBlueprintFragment — DECLARES_PROPERTY → blueprints.FragmentTypes.VehicleBlueprintFragment.asIntelligenceDataCD (Runtime property descriptor)
- blueprints.FragmentTypes.VehicleBlueprintFragment — DECLARES_PROPERTY → blueprints.FragmentTypes.VehicleBlueprintFragment.asNationalCD (Runtime property descriptor)
- blueprints.FragmentTypes.VehicleBlueprintFragment — INHERITS → blueprints.FragmentTypes.BlueprintFragment (Runtime class __bases__)
- blueprints.FragmentTypes.long — INHERITS → __builtin__.object (Runtime class __bases__)
- blueprints.FragmentTypes.wchoices — DECLARES_METHOD → blueprints.FragmentTypes.wchoices.ncounts (Runtime class dictionary)
- blueprints.FragmentTypes.wchoices — DECLARES_METHOD → blueprints.FragmentTypes.wchoices.nseq (Runtime class dictionary)
- blueprints.FragmentTypes.wchoices — INHERITS → __builtin__.object (Runtime class __bases__)
- blueprints.FragmentTypes — EXPOSES_RUNTIME_INSTANCE → blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- blueprints.FragmentTypes — EXPOSES_RUNTIME_INSTANCE → blueprints.g_cache (Instance found in module global namespace)
- blueprints.FragmentTypes — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- blueprints.FragmentTypes — IMPORTS → items.vehicles (Runtime module namespace reference)
- blueprints.FragmentTypes — IMPORTS → nations (Runtime module namespace reference)
- blueprints.FragmentTypes — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:18Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 35 relationships.
