# blueprints.FragmentTypes runtime API

- Module: blueprints.FragmentTypes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:57Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### blueprints.FragmentTypes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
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
  "attribute_count": 11, 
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
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.BlueprintFragment.fromIntFragmentCD

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fragmentCD", 
      "enableException"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.BlueprintFragment.getRequiredFragmentCounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.BlueprintFragment.getRequiredIntelligenceDataCounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.BlueprintFragment.getXPValueForFragments

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.BlueprintFragment.isUniversal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.BlueprintFragment.makeIntCompDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.BlueprintFragment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "normalized"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 0, 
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
  "attribute_count": 3, 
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
  "owner_class": "blueprints.FragmentTypes.IntelligenceDataFragment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### blueprints.FragmentTypes.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### blueprints.FragmentTypes.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### blueprints.FragmentTypes.NationalBlueprintFragment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "blueprints.FragmentTypes.NationalBlueprintFragment", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### blueprints.FragmentTypes.NationalBlueprintFragment.isUniversal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.NationalBlueprintFragment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.VehicleBlueprintFragment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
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
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.VehicleBlueprintFragment.fromVehicleType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehNameOrTypeDescr", 
      "enableException"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.VehicleBlueprintFragment.getRequiredFragmentCounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.VehicleBlueprintFragment.getRequiredIntelligenceDataCounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.VehicleBlueprintFragment.getXPValueForFragments

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.VehicleBlueprintFragment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### blueprints.FragmentTypes._makeIntCompDescr

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### blueprints.FragmentTypes.fromIntFragmentCD

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ifragmentCD", 
      "enableException"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/__init__.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.getFragmentSpecs

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### blueprints.FragmentTypes.getFragmentType

- Kind: function
- Signature: (ifragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ifragmentCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.isSimilar

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "fragmentTypeCD1", 
      "fragmentTypeCD2", 
      "strict"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.isUniversalFragment

- Kind: function
- Signature: (maybeFragment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "maybeFragment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.isValidFragment

- Kind: function
- Signature: (maybeFragment, defaultUnlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "maybeFragment", 
      "defaultUnlocks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.isValidFragmentType

- Kind: function
- Signature: (maybeFragment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "maybeFragment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 6, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "maxsize", 
      "typed"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "100", 
      "False"
    ], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.normalizeFragment

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### blueprints.FragmentTypes.round_py2_style

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.toIntFragmentCD

- Kind: function
- Signature: (fragment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fragment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.upgradeLegacyFragmentCD

- Kind: function
- Signature: (ifragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ifragmentCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.wchoices

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "blueprints.FragmentTypes.wchoices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/random_utils.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### blueprints.FragmentTypes.wchoices.nseq

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "blueprints.FragmentTypes.wchoices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/random_utils.py", 
    "first_line": 29, 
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

- 2026-12-17T11:50:57Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 35 relationships.
