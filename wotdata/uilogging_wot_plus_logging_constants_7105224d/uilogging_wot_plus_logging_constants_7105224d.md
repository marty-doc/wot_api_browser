# uilogging.wot_plus.logging_constants runtime API

- Module: uilogging.wot_plus.logging_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:05Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### uilogging.wot_plus.logging_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AccountDashboardFeature", 
    "Enum", 
    "FEATURE", 
    "InfoPageInfo", 
    "MIN_VIEW_TIME", 
    "PremiumAccountStateStr", 
    "ReservesKeys", 
    "RewardScreenTooltips", 
    "SubscriptionPageKeys", 
    "SubscriptionStateMixinKeys", 
    "WotPlusInfoPageSource", 
    "WotPlusKeys", 
    "WotPlusLogActions", 
    "WotPlusStateStr", 
    "absolute_import", 
    "namedtuple"
  ]
}

### uilogging.wot_plus.logging_constants.AccountDashboardFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EXCLUDED_MAPS_WIDGET", 
    "RESERVE_WIDGET", 
    "SUBSCRIPTION_WIDGET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.logging_constants.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.wot_plus.logging_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.logging_constants.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.wot_plus.logging_constants.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.wot_plus.logging_constants.InfoPageInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

InfoPageInfo(item, parent_screen)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "item", 
    "parent_screen"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### uilogging.wot_plus.logging_constants.InfoPageInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.logging_constants.InfoPageInfo", 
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

### uilogging.wot_plus.logging_constants.InfoPageInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new InfoPageInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.logging_constants.InfoPageInfo", 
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

### uilogging.wot_plus.logging_constants.InfoPageInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new InfoPageInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.logging_constants.InfoPageInfo", 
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

### uilogging.wot_plus.logging_constants.InfoPageInfo.item

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.wot_plus.logging_constants.InfoPageInfo"
}

### uilogging.wot_plus.logging_constants.InfoPageInfo.parent_screen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.wot_plus.logging_constants.InfoPageInfo"
}

### uilogging.wot_plus.logging_constants.MIN_VIEW_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### uilogging.wot_plus.logging_constants.PremiumAccountStateStr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.logging_constants.ReservesKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CREDITS_ACTIVATE", 
    "CREDITS_INFO", 
    "GOLD_ACTIVATE", 
    "GOLD_INFO", 
    "INFO_TOOLTIP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.logging_constants.RewardScreenTooltips

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ATTENDANCE_REWARD", 
    "EXCLUDED_MAP", 
    "EXCLUSIVE_VEHICLE", 
    "FREE_EQUIPMENT_MOVEMENT", 
    "GOLD_RESERVE", 
    "PASSIVE_CREW_XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.logging_constants.SubscriptionPageKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CTA_BUTTON", 
    "INFO_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.logging_constants.SubscriptionStateMixinKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "PREMIUM", 
    "WOT_PLUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.logging_constants.WotPlusInfoPageSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GOLD_RESERVES", 
    "REWARD_SCREEN", 
    "SHOP", 
    "SUBSCRIPTION_PAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.logging_constants.WotPlusKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACCOUNT_DASHBOARD", 
    "CLOSE_BUTTON", 
    "DETAILS_BUTTON", 
    "HANGAR", 
    "HEADER_TOOLTIP", 
    "INFO_BUTTON", 
    "RESERVE_AWARD_VIEW", 
    "RESERVE_VIEW", 
    "REWARD_SCREEN", 
    "SUBSCRIPTION_PAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.logging_constants.WotPlusLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLICK", 
    "CLOSE", 
    "VIEWED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.logging_constants.WotPlusStateStr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "SUSPENDED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.logging_constants.namedtuple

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

- uilogging.wot_plus.logging_constants.AccountDashboardFeature — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.Enum — DECLARES_METHOD → uilogging.wot_plus.logging_constants.Enum._convert (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.InfoPageInfo — DECLARES_METHOD → uilogging.wot_plus.logging_constants.InfoPageInfo._asdict (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.InfoPageInfo — DECLARES_METHOD → uilogging.wot_plus.logging_constants.InfoPageInfo._make (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.InfoPageInfo — DECLARES_METHOD → uilogging.wot_plus.logging_constants.InfoPageInfo._replace (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.InfoPageInfo — DECLARES_PROPERTY → uilogging.wot_plus.logging_constants.InfoPageInfo.item (Runtime property descriptor)
- uilogging.wot_plus.logging_constants.InfoPageInfo — DECLARES_PROPERTY → uilogging.wot_plus.logging_constants.InfoPageInfo.parent_screen (Runtime property descriptor)
- uilogging.wot_plus.logging_constants.InfoPageInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.PremiumAccountStateStr — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.ReservesKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.RewardScreenTooltips — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.SubscriptionPageKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.SubscriptionStateMixinKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.WotPlusInfoPageSource — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.WotPlusKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.WotPlusLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.WotPlusStateStr — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:05Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 18 relationships.
