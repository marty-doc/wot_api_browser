# gui.impl.common.personal_reserves.personal_reserves_shared_constants runtime API

- Module: gui.impl.common.personal_reserves.personal_reserves_shared_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:10Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.impl.common.personal_reserves.personal_reserves_shared_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BATTLE_XP_PREMIUM_BOOSTER_ID", 
    "BOOSTERS_CATEGORY_VIEW_ORDER", 
    "BOOSTER_STATE_TO_BOOSTER_MODEL_STATE", 
    "BOOST_CATEGORY_TO_RESERVE_TYPE_LOOKUP", 
    "BUY_AND_ACTIVATE_TIMEOUT", 
    "BoosterCategory", 
    "CLAN_RESOURCE_ORDER_BY_GROUP", 
    "COMBINED_XP_BOOSTER_ID", 
    "CREDITS_PREMIUM_BOOSTER_ID", 
    "EVENT_BOOSTER_IDS", 
    "EVENT_RESOURCE_ORDER", 
    "FORT_ORDER_TYPE", 
    "FRONT_LINE_BOOSTER_ID", 
    "GOODIES_TYPE_TO_CLAN_BOOSTERS", 
    "GOODIE_RESOURCE_TYPE", 
    "GOODIE_STATE", 
    "MAX_ACTIVATED_BY_CATEGORY", 
    "MAX_ACTIVE_EVENT_BOOSTERS", 
    "MAX_ACTIVE_PERSONAL_BOOSTERS", 
    "PERSONAL_RESOURCE_ORDER", 
    "PR2BoosterIDs", 
    "PREMIUM_BOOSTER_IDS", 
    "ReserveState", 
    "ReserveType", 
    "UNATTAINABLE_BOOSTER_IDS", 
    "absolute_import"
  ]
}

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.BATTLE_XP_PREMIUM_BOOSTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.BUY_AND_ACTIVATE_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.BoosterCategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLAN", 
    "EVENT", 
    "PERSONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.COMBINED_XP_BOOSTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.CREDITS_PREMIUM_BOOSTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.FORT_ORDER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTIVATED", 
    "ADDITIONAL_BRIEFING", 
    "ADDITIONAL_BRIEFING_2_0", 
    "ALL", 
    "ARTILLERY", 
    "BOMBER", 
    "COMBAT_PAYMENTS", 
    "COMBAT_PAYMENTS_2_0", 
    "COMPATIBLES", 
    "CONSUMABLES", 
    "EVACUATION", 
    "EVACUATION_EXPIRE", 
    "HEAVY_TRANSPORT", 
    "HEAVY_TRANSPORT_2_0", 
    "MILITARY_EXERCISES", 
    "MILITARY_EXERCISES_2_0", 
    "REQUISITION", 
    "REQUISITION_2_0", 
    "REQUISITION_EXPIRE", 
    "SPECIAL_MISSION", 
    "TACTICAL_TRAINING", 
    "TACTICAL_TRAINING_2_0", 
    "_EXPIRATION_TO_SOURCE", 
    "isOrderCompatible", 
    "isOrderPermanent"
  ], 
  "bases": []
}

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.FORT_ORDER_TYPE.isOrderCompatible

- Kind: method
- Signature: (orderID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_constants.FORT_ORDER_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "orderID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 3579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.FORT_ORDER_TYPE.isOrderPermanent

- Kind: method
- Signature: (orderID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_constants.FORT_ORDER_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "orderID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 3575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.FRONT_LINE_BOOSTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.GOODIE_RESOURCE_TYPE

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

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.GOODIE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "USED"
  ], 
  "bases": []
}

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.MAX_ACTIVE_EVENT_BOOSTERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.MAX_ACTIVE_PERSONAL_BOOSTERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.PR2BoosterIDs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ADVANCED_ITEMS", 
    "ALL_EXPIRABLE_ITEMS", 
    "ALL_ITEMS", 
    "ALL_NON_EXPIRABLE_ITEMS", 
    "CRED", 
    "CRED_DEF", 
    "EXPIRABLE_ADVANCED_ITEMS", 
    "EXPIRABLE_STANDARD_ITEMS", 
    "EXPR_CRED_DEF_14D", 
    "EXPR_CRED_DEF_28D", 
    "EXPR_CRED_DEF_7D", 
    "EXPR_XP_14D", 
    "EXPR_XP_28D", 
    "EXPR_XP_7D", 
    "EXPR_XP_CREW_FREE_14D", 
    "EXPR_XP_CREW_FREE_28D", 
    "EXPR_XP_CREW_FREE_7D", 
    "EXPR_XP_CREW_FREE_DEF_14D", 
    "EXPR_XP_CREW_FREE_DEF_28D", 
    "EXPR_XP_CREW_FREE_DEF_7D", 
    "EXPR_XP_DEF_14D", 
    "EXPR_XP_DEF_28D", 
    "EXPR_XP_DEF_7D", 
    "STANDARD_ITEMS", 
    "XP", 
    "XP_CREW_FREE", 
    "XP_CREW_FREE_DEF", 
    "XP_DEF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.ReserveState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "USED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.common.personal_reserves.personal_reserves_shared_constants.ReserveType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLAN", 
    "EVENT", 
    "PERSONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.common.personal_reserves.personal_reserves_shared_constants.BoosterCategory — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_constants.FORT_ORDER_TYPE — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_constants.FORT_ORDER_TYPE.isOrderCompatible (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_constants.FORT_ORDER_TYPE — DECLARES_METHOD → gui.impl.common.personal_reserves.personal_reserves_shared_constants.FORT_ORDER_TYPE.isOrderPermanent (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_constants.PR2BoosterIDs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_constants.ReserveState — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_constants.ReserveType — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:10Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 6 relationships.
