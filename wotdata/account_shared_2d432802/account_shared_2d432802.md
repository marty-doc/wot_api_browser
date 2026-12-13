# account_shared runtime API

- Module: account_shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:47Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### account_shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "AmmoIterator", 
    "CustomizationType", 
    "FairplayViolationType", 
    "FairplayViolations", 
    "ITEM_TYPES", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LayoutIterator", 
    "NotificationItem", 
    "SoftException", 
    "Tuple", 
    "Union", 
    "_VERSION_REGEXP", 
    "absolute_import", 
    "collections", 
    "currentWeekPlayDaysCount", 
    "getAmmoDiff", 
    "getClientMainVersion", 
    "getCustomizationItem", 
    "getEquipmentsDiff", 
    "getFairPlayViolationName", 
    "getViolationsByMask", 
    "isValidClientVersion", 
    "parseVersion", 
    "re", 
    "readClientServerVersion", 
    "time", 
    "total_ordering", 
    "validateCustomizationItem", 
    "vehicles"
  ]
}

### account_shared.AmmoIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_shared.AmmoIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_shared.AmmoIterator"
}

### account_shared.CustomizationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_shared.FairplayViolationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AFK", 
    "DESERTER", 
    "PRIORITY", 
    "SUICIDE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_shared.FairplayViolations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AFK", 
    "AFK_NO_WARNING_MSG", 
    "BR_DESERTER", 
    "COMP7_DESERTER", 
    "COMP7_DESERTER_NO_WARNING_MSG", 
    "COMP7_LIGHT_DESERTER", 
    "DESERTER", 
    "EPIC_DESERTER", 
    "EVENT_AFK", 
    "EVENT_DESERTER", 
    "FUN_RANDOM_AFK", 
    "FUN_RANDOM_AFK_NO_WARNING_MSG", 
    "FUN_RANDOM_DESERTER", 
    "GRINCH_AFK", 
    "GRINCH_DESERTER", 
    "LS_AFK", 
    "LS_AFK_WARNING_MSG", 
    "LS_DESERTER", 
    "SUICIDE", 
    "_FairplayViolations__type2violations", 
    "_FairplayViolations__violation2type", 
    "getViolationType", 
    "getViolationsByType", 
    "setViolationType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_shared.FairplayViolations.getViolationType

- Kind: method
- Signature: (cls, violationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_shared.FairplayViolations"
}

### account_shared.FairplayViolations.getViolationsByType

- Kind: method
- Signature: (cls, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_shared.FairplayViolations"
}

### account_shared.FairplayViolations.setViolationType

- Kind: method
- Signature: (cls, violationName, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_shared.FairplayViolations"
}

### account_shared.ITEM_TYPES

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

### account_shared.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_shared.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_shared.LayoutIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_shared.LayoutIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_shared.LayoutIterator"
}

### account_shared.NotificationItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_NotificationItem__compare"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_shared.NotificationItem._NotificationItem__compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_shared.NotificationItem"
}

### account_shared.SoftException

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

### account_shared.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### account_shared.currentWeekPlayDaysCount

- Kind: function
- Signature: (curTime, newDayStart, newWeekStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_shared.getAmmoDiff

- Kind: function
- Signature: (ammo1, ammo2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_shared.getClientMainVersion

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_shared.getCustomizationItem

- Kind: function
- Signature: (custType, custID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_shared.getEquipmentsDiff

- Kind: function
- Signature: (eqs1, eqs2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_shared.getFairPlayViolationName

- Kind: function
- Signature: (violationsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_shared.getViolationsByMask

- Kind: function
- Signature: (violationsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_shared.isValidClientVersion

- Kind: function
- Signature: (clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_shared.parseVersion

- Kind: function
- Signature: (version)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_shared.readClientServerVersion

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_shared.total_ordering

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_shared.validateCustomizationItem

- Kind: function
- Signature: (custData)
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

- account_shared.AmmoIterator — DECLARES_METHOD → account_shared.AmmoIterator.next (Runtime class dictionary)
- account_shared.AmmoIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- account_shared.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- account_shared.FairplayViolationType — INHERITS → __builtin__.object (Runtime class __bases__)
- account_shared.FairplayViolations — DECLARES_METHOD → account_shared.FairplayViolations.getViolationType (Runtime class dictionary)
- account_shared.FairplayViolations — DECLARES_METHOD → account_shared.FairplayViolations.getViolationsByType (Runtime class dictionary)
- account_shared.FairplayViolations — DECLARES_METHOD → account_shared.FairplayViolations.setViolationType (Runtime class dictionary)
- account_shared.FairplayViolations — INHERITS → __builtin__.object (Runtime class __bases__)
- account_shared.LayoutIterator — DECLARES_METHOD → account_shared.LayoutIterator.next (Runtime class dictionary)
- account_shared.LayoutIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- account_shared.NotificationItem — DECLARES_METHOD → account_shared.NotificationItem._NotificationItem__compare (Runtime class dictionary)
- account_shared.NotificationItem — INHERITS → __builtin__.object (Runtime class __bases__)
- account_shared.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- account_shared.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- account_shared — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- account_shared — IMPORTS → collections (Runtime module namespace reference)
- account_shared — IMPORTS → items.vehicles (Runtime module namespace reference)
- account_shared — IMPORTS → re (Runtime module namespace reference)
- account_shared — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:10Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 19 relationships.
