# one_time_gift.gui.gui_constants runtime API

- Module: one_time_gift.gui.gui_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:48Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### one_time_gift.gui.gui_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "ConstInjector", 
    "ONE_TIME_GIFT_TOOLTIP_SET", 
    "OTG_EQUIPMENT_SET_BONUS_NAME", 
    "OTG_FREE_BRANCH_BONUS_NAME", 
    "OTG_LOCK_SOURCE_NAME", 
    "OTG_MISSION_TOKEN_BONUS_NAME", 
    "OTG_MISSION_TOKEN_PREFIX", 
    "SCH_CLIENT_MSG_TYPE", 
    "TOOLTIP_CONSTANTS", 
    "absolute_import", 
    "m_constants"
  ]
}

### one_time_gift.gui.gui_constants.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.gui_constants.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.gui_constants.CONST_CONTAINER"
}

### one_time_gift.gui.gui_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.gui_constants.CONST_CONTAINER"
}

### one_time_gift.gui.gui_constants.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.gui_constants.CONST_CONTAINER"
}

### one_time_gift.gui.gui_constants.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.gui_constants.CONST_CONTAINER"
}

### one_time_gift.gui.gui_constants.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.gui_constants.CONST_CONTAINER"
}

### one_time_gift.gui.gui_constants.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.gui_constants.CONST_CONTAINER"
}

### one_time_gift.gui.gui_constants.ConstInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.gui_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.gui_constants.ConstInjector"
}

### one_time_gift.gui.gui_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.gui_constants.ConstInjector"
}

### one_time_gift.gui.gui_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.gui_constants.ConstInjector"
}

### one_time_gift.gui.gui_constants.OTG_EQUIPMENT_SET_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.gui_constants.OTG_FREE_BRANCH_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.gui_constants.OTG_LOCK_SOURCE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.gui_constants.OTG_MISSION_TOKEN_BONUS_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.gui_constants.OTG_MISSION_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.gui_constants.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "OTG_ADDITIONAL_REWARDS_RECEIVED", 
    "OTG_COLLECTOR_REWARDS_RECEIVED", 
    "OTG_VEHICLES_RECEIVED", 
    "OTG_WDR_COMPENSATION_RECEIVED", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### one_time_gift.gui.gui_constants.TOOLTIP_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ONE_TIME_GIFT_VEHICLE_TOOLTIP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- one_time_gift.gui.gui_constants.CONST_CONTAINER — DECLARES_METHOD → one_time_gift.gui.gui_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- one_time_gift.gui.gui_constants.CONST_CONTAINER — DECLARES_METHOD → one_time_gift.gui.gui_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- one_time_gift.gui.gui_constants.CONST_CONTAINER — DECLARES_METHOD → one_time_gift.gui.gui_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- one_time_gift.gui.gui_constants.CONST_CONTAINER — DECLARES_METHOD → one_time_gift.gui.gui_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- one_time_gift.gui.gui_constants.CONST_CONTAINER — DECLARES_METHOD → one_time_gift.gui.gui_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- one_time_gift.gui.gui_constants.CONST_CONTAINER — DECLARES_METHOD → one_time_gift.gui.gui_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- one_time_gift.gui.gui_constants.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.gui_constants.ConstInjector — DECLARES_METHOD → one_time_gift.gui.gui_constants.ConstInjector._isEligible (Runtime class dictionary)
- one_time_gift.gui.gui_constants.ConstInjector — DECLARES_METHOD → one_time_gift.gui.gui_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- one_time_gift.gui.gui_constants.ConstInjector — DECLARES_METHOD → one_time_gift.gui.gui_constants.ConstInjector.inject (Runtime class dictionary)
- one_time_gift.gui.gui_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.gui_constants.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- one_time_gift.gui.gui_constants.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- one_time_gift.gui.gui_constants.TOOLTIP_CONSTANTS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- one_time_gift.gui.gui_constants — IMPORTS → messenger.m_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:48Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 15 relationships.
