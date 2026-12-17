# goodies.goodie_helpers runtime API

- Module: goodies.goodie_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:48Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### goodies.goodie_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "BuyGoldTankmen", 
    "BuyPet", 
    "BuyPremiumAccount", 
    "BuySlot", 
    "BuyVehicle", 
    "CURRENCY_TO_RESOURCE", 
    "CURRENCY_TO_RESOURCE_TYPE", 
    "Credits", 
    "CrewExperience", 
    "DemountOptionalDevice", 
    "DropSkill", 
    "EpicMeta", 
    "EpicPostBattle", 
    "Experience", 
    "FreeExperience", 
    "FreeXpCrewXpMultiResourceList", 
    "FreeXpMainXpMultiResourceList", 
    "FrontlineExperience", 
    "GOODIE_CONDITION_TO_TEXT", 
    "GOODIE_CONDITION_TYPE", 
    "GOODIE_RESOURCE_TO_TEXT", 
    "GOODIE_RESOURCE_TYPE", 
    "GOODIE_TARGET_TO_TEXT", 
    "GOODIE_TARGET_TYPE", 
    "GOODIE_TEXT_TO_CONDITION", 
    "GOODIE_TEXT_TO_RESOURCE", 
    "GOODIE_TEXT_TO_TARGET", 
    "Gold", 
    "GoodieData", 
    "GoodieDefinition", 
    "GoodieException", 
    "GoodieExpirationData", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "MaxVehicleLevel", 
    "PostBattle", 
    "RESOURCES", 
    "RESOURCE_TO_GOODIE_LOOKUP", 
    "TYPE_CHECKING", 
    "Type", 
    "XpTransfer", 
    "_CONDITIONS", 
    "_TARGETS", 
    "absolute_import", 
    "calcDefaultPrice", 
    "deepcopy", 
    "division", 
    "getPremiumCost", 
    "getPriceWithDiscount", 
    "loadDefinitions", 
    "loadPdata", 
    "namedtuple", 
    "viewitems", 
    "wipe"
  ]
}

### goodies.goodie_helpers.BuyGoldTankmen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.HangarTarget"
  ]
}

### goodies.goodie_helpers.BuyPet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTarget"
  ]
}

### goodies.goodie_helpers.BuyPremiumAccount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.HangarTarget"
  ]
}

### goodies.goodie_helpers.BuySlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.HangarTarget"
  ]
}

### goodies.goodie_helpers.BuyVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.HangarTarget"
  ]
}

### goodies.goodie_helpers.Credits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

### goodies.goodie_helpers.CrewExperience

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

### goodies.goodie_helpers.DemountOptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.HangarTarget"
  ]
}

### goodies.goodie_helpers.DropSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTarget"
  ]
}

### goodies.goodie_helpers.EpicMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTargetAvatar"
  ]
}

### goodies.goodie_helpers.EpicPostBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.PostBattle"
  ]
}

### goodies.goodie_helpers.Experience

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

### goodies.goodie_helpers.FreeExperience

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

### goodies.goodie_helpers.FreeXpCrewXpMultiResourceList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getSupportedResourceSubTypes"
  ], 
  "bases": [
    "goodies.goodie_multiple_resources.GoodieMultiResourceList"
  ]
}

### goodies.goodie_helpers.FreeXpCrewXpMultiResourceList._getSupportedResourceSubTypes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.FreeXpCrewXpMultiResourceList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_multiple_resources.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.FreeXpMainXpMultiResourceList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getSupportedResourceSubTypes"
  ], 
  "bases": [
    "goodies.goodie_multiple_resources.GoodieMultiResourceList"
  ]
}

### goodies.goodie_helpers.FreeXpMainXpMultiResourceList._getSupportedResourceSubTypes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.FreeXpMainXpMultiResourceList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_multiple_resources.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.FrontlineExperience

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

### goodies.goodie_helpers.GOODIE_CONDITION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "MAX_VEHICLE_LEVEL"
  ], 
  "bases": []
}

### goodies.goodie_helpers.GOODIE_RESOURCE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREDITS", 
    "CREW_XP", 
    "FL_XP", 
    "FREE_XP", 
    "FREE_XP_CREW_XP", 
    "FREE_XP_MAIN_XP", 
    "GOLD", 
    "XP"
  ], 
  "bases": []
}

### goodies.goodie_helpers.GOODIE_TARGET_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "EPIC_POST_BATTLE", 
    "ON_BUY_GOLD_TANKMEN", 
    "ON_BUY_PET", 
    "ON_BUY_PREMIUM", 
    "ON_BUY_SLOT", 
    "ON_BUY_VEHICLE", 
    "ON_DEMOUNT_OPTIONAL_DEVICE", 
    "ON_DROP_SKILL", 
    "ON_EPIC_META", 
    "ON_POST_BATTLE", 
    "XP_TRANSFER"
  ], 
  "bases": []
}

### goodies.goodie_helpers.Gold

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

### goodies.goodie_helpers.GoodieData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GoodieData(variety, target, enabled, lifetime, useby, counter, autostart, condition, resource, expireAfter, roundToEndOfGameDay)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autostart", 
    "condition", 
    "counter", 
    "enabled", 
    "expireAfter", 
    "lifetime", 
    "resource", 
    "roundToEndOfGameDay", 
    "target", 
    "useby", 
    "variety"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### goodies.goodie_helpers.GoodieData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.GoodieData", 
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

### goodies.goodie_helpers.GoodieData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GoodieData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.GoodieData", 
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

### goodies.goodie_helpers.GoodieData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GoodieData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.GoodieData", 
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

### goodies.goodie_helpers.GoodieData.autostart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

### goodies.goodie_helpers.GoodieData.condition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

### goodies.goodie_helpers.GoodieData.counter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

### goodies.goodie_helpers.GoodieData.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

### goodies.goodie_helpers.GoodieData.expireAfter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

### goodies.goodie_helpers.GoodieData.lifetime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

### goodies.goodie_helpers.GoodieData.resource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

### goodies.goodie_helpers.GoodieData.roundToEndOfGameDay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

### goodies.goodie_helpers.GoodieData.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

### goodies.goodie_helpers.GoodieData.useby

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

### goodies.goodie_helpers.GoodieData.variety

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieData"
}

### goodies.goodie_helpers.GoodieDefinition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "apply", 
    "apply_delta", 
    "autostart", 
    "condition", 
    "counter", 
    "createDisabledGoodie", 
    "createGoodie", 
    "enabled", 
    "expireAfter", 
    "isActivatable", 
    "isCountable", 
    "isExpirable", 
    "isPastUseBy", 
    "isTimeLimited", 
    "lifetime", 
    "resource", 
    "roundToEndOfGameDay", 
    "target", 
    "uid", 
    "useby", 
    "value", 
    "variety"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### goodies.goodie_helpers.GoodieDefinition.apply

- Kind: method
- Signature: (self, resources, applyToZero)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resources", 
      "applyToZero"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.GoodieDefinition.apply_delta

- Kind: method
- Signature: (self, resource, applyToZero)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resource", 
      "applyToZero"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.GoodieDefinition.createDisabledGoodie

- Kind: method
- Signature: (self, counter, expirations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "counter", 
      "expirations"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.GoodieDefinition.createGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "state", 
      "finishTime", 
      "counter", 
      "expirations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.GoodieDefinition.isActivatable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.GoodieDefinition.isCountable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.GoodieDefinition.isExpirable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.GoodieDefinition.isPastUseBy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.GoodieDefinition.isTimeLimited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.GoodieDefinition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieDefinition.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.GoodieException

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

### goodies.goodie_helpers.GoodieExpirationData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GoodieExpirationData(booster, timestamp, amount)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "amount", 
    "booster", 
    "timestamp"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### goodies.goodie_helpers.GoodieExpirationData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.GoodieExpirationData", 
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

### goodies.goodie_helpers.GoodieExpirationData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GoodieExpirationData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.GoodieExpirationData", 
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

### goodies.goodie_helpers.GoodieExpirationData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GoodieExpirationData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "goodies.goodie_helpers.GoodieExpirationData", 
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

### goodies.goodie_helpers.GoodieExpirationData.amount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieExpirationData"
}

### goodies.goodie_helpers.GoodieExpirationData.booster

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieExpirationData"
}

### goodies.goodie_helpers.GoodieExpirationData.timestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_helpers.GoodieExpirationData"
}

### goodies.goodie_helpers.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.LOG_ERROR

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

### goodies.goodie_helpers.MaxVehicleLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieConditions.Condition"
  ]
}

### goodies.goodie_helpers.PostBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTargetVehicle"
  ]
}

### goodies.goodie_helpers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### goodies.goodie_helpers.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

### goodies.goodie_helpers.XpTransfer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieTargets.GoodieTarget"
  ]
}

### goodies.goodie_helpers.calcDefaultPrice

- Kind: function
- Signature: (default, actual)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "default", 
      "actual"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_helpers.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "memo", 
      "_nil"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.getPremiumCost

- Kind: function
- Signature: (premiumCosts, goodie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "premiumCosts", 
      "goodie"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_helpers.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.getPriceWithDiscount

- Kind: function
- Signature: (price, resourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "price", 
      "resourceData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_helpers.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.loadDefinitions

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_helpers.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.loadPdata

- Kind: function
- Signature: (pdataGoodies, goodies, logID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "pdataGoodies", 
      "goodies", 
      "logID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_helpers.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_helpers.namedtuple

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

### goodies.goodie_helpers.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### goodies.goodie_helpers.wipe

- Kind: function
- Signature: (goodies, pdata, leaveGold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "goodies", 
      "pdata", 
      "leaveGold"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_helpers.py", 
    "first_line": 267, 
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

- goodies.goodie_helpers.BuyGoldTankmen — INHERITS → goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.goodie_helpers.BuyPet — INHERITS → goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)
- goodies.goodie_helpers.BuyPremiumAccount — INHERITS → goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.goodie_helpers.BuySlot — INHERITS → goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.goodie_helpers.BuyVehicle — INHERITS → goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.goodie_helpers.Credits — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.goodie_helpers.CrewExperience — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.goodie_helpers.DemountOptionalDevice — INHERITS → goodies.GoodieTargets.HangarTarget (Runtime class __bases__)
- goodies.goodie_helpers.DropSkill — INHERITS → goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)
- goodies.goodie_helpers.EpicMeta — INHERITS → goodies.GoodieTargets.GoodieTargetAvatar (Runtime class __bases__)
- goodies.goodie_helpers.EpicPostBattle — INHERITS → goodies.GoodieTargets.PostBattle (Runtime class __bases__)
- goodies.goodie_helpers.Experience — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.goodie_helpers.FreeExperience — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.goodie_helpers.FreeXpCrewXpMultiResourceList — DECLARES_METHOD → goodies.goodie_helpers.FreeXpCrewXpMultiResourceList._getSupportedResourceSubTypes (Runtime class dictionary)
- goodies.goodie_helpers.FreeXpCrewXpMultiResourceList — INHERITS → goodies.goodie_multiple_resources.GoodieMultiResourceList (Runtime class __bases__)
- goodies.goodie_helpers.FreeXpMainXpMultiResourceList — DECLARES_METHOD → goodies.goodie_helpers.FreeXpMainXpMultiResourceList._getSupportedResourceSubTypes (Runtime class dictionary)
- goodies.goodie_helpers.FreeXpMainXpMultiResourceList — INHERITS → goodies.goodie_multiple_resources.GoodieMultiResourceList (Runtime class __bases__)
- goodies.goodie_helpers.FrontlineExperience — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.goodie_helpers.Gold — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.goodie_helpers.GoodieData — DECLARES_METHOD → goodies.goodie_helpers.GoodieData._asdict (Runtime class dictionary)
- goodies.goodie_helpers.GoodieData — DECLARES_METHOD → goodies.goodie_helpers.GoodieData._make (Runtime class dictionary)
- goodies.goodie_helpers.GoodieData — DECLARES_METHOD → goodies.goodie_helpers.GoodieData._replace (Runtime class dictionary)
- goodies.goodie_helpers.GoodieData — DECLARES_PROPERTY → goodies.goodie_helpers.GoodieData.autostart (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData — DECLARES_PROPERTY → goodies.goodie_helpers.GoodieData.condition (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData — DECLARES_PROPERTY → goodies.goodie_helpers.GoodieData.counter (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData — DECLARES_PROPERTY → goodies.goodie_helpers.GoodieData.enabled (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData — DECLARES_PROPERTY → goodies.goodie_helpers.GoodieData.expireAfter (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData — DECLARES_PROPERTY → goodies.goodie_helpers.GoodieData.lifetime (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData — DECLARES_PROPERTY → goodies.goodie_helpers.GoodieData.resource (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData — DECLARES_PROPERTY → goodies.goodie_helpers.GoodieData.roundToEndOfGameDay (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData — DECLARES_PROPERTY → goodies.goodie_helpers.GoodieData.target (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData — DECLARES_PROPERTY → goodies.goodie_helpers.GoodieData.useby (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData — DECLARES_PROPERTY → goodies.goodie_helpers.GoodieData.variety (Runtime property descriptor)
- goodies.goodie_helpers.GoodieData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- goodies.goodie_helpers.GoodieDefinition — DECLARES_METHOD → goodies.goodie_helpers.GoodieDefinition.apply (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition — DECLARES_METHOD → goodies.goodie_helpers.GoodieDefinition.apply_delta (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition — DECLARES_METHOD → goodies.goodie_helpers.GoodieDefinition.createDisabledGoodie (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition — DECLARES_METHOD → goodies.goodie_helpers.GoodieDefinition.createGoodie (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition — DECLARES_METHOD → goodies.goodie_helpers.GoodieDefinition.isActivatable (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition — DECLARES_METHOD → goodies.goodie_helpers.GoodieDefinition.isCountable (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition — DECLARES_METHOD → goodies.goodie_helpers.GoodieDefinition.isExpirable (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition — DECLARES_METHOD → goodies.goodie_helpers.GoodieDefinition.isPastUseBy (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition — DECLARES_METHOD → goodies.goodie_helpers.GoodieDefinition.isTimeLimited (Runtime class dictionary)
- goodies.goodie_helpers.GoodieDefinition — INHERITS → __builtin__.object (Runtime class __bases__)
- goodies.goodie_helpers.GoodieException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- goodies.goodie_helpers.GoodieExpirationData — DECLARES_METHOD → goodies.goodie_helpers.GoodieExpirationData._asdict (Runtime class dictionary)
- goodies.goodie_helpers.GoodieExpirationData — DECLARES_METHOD → goodies.goodie_helpers.GoodieExpirationData._make (Runtime class dictionary)
- goodies.goodie_helpers.GoodieExpirationData — DECLARES_METHOD → goodies.goodie_helpers.GoodieExpirationData._replace (Runtime class dictionary)
- goodies.goodie_helpers.GoodieExpirationData — DECLARES_PROPERTY → goodies.goodie_helpers.GoodieExpirationData.amount (Runtime property descriptor)
- goodies.goodie_helpers.GoodieExpirationData — DECLARES_PROPERTY → goodies.goodie_helpers.GoodieExpirationData.booster (Runtime property descriptor)
- goodies.goodie_helpers.GoodieExpirationData — DECLARES_PROPERTY → goodies.goodie_helpers.GoodieExpirationData.timestamp (Runtime property descriptor)
- goodies.goodie_helpers.GoodieExpirationData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- goodies.goodie_helpers.MaxVehicleLevel — INHERITS → goodies.GoodieConditions.Condition (Runtime class __bases__)
- goodies.goodie_helpers.PostBattle — INHERITS → goodies.GoodieTargets.GoodieTargetVehicle (Runtime class __bases__)
- goodies.goodie_helpers.Type — INHERITS → typing.Generic (Runtime class __bases__)
- goodies.goodie_helpers.XpTransfer — INHERITS → goodies.GoodieTargets.GoodieTarget (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:48Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 56 relationships.
