# uilogging.shop.logging_constants runtime API

- Module: uilogging.shop.logging_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:04Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### uilogging.shop.logging_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Enum", 
    "FEATURE", 
    "ShopCloseItemStates", 
    "ShopLogActions", 
    "ShopLogButtons", 
    "ShopLogItemStates", 
    "ShopLogKeys", 
    "absolute_import"
  ]
}

### uilogging.shop.logging_constants.Enum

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

### uilogging.shop.logging_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.logging_constants.Enum", 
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

### uilogging.shop.logging_constants.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.shop.logging_constants.ShopCloseItemStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BACK_BUTTON", 
    "CLOSE_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.shop.logging_constants.ShopLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CLOSED", 
    "DISPLAYED", 
    "VEHICLE_BUY_VIEW_PURCHASE_BUTTON_CLICKED", 
    "VEHICLE_PACK_PURCHASE_CONFIRMATION_ACCEPTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.shop.logging_constants.ShopLogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "TO_PREVIEW_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.shop.logging_constants.ShopLogItemStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_PRODUCT", 
    "PLATFORM_PRODUCT", 
    "WITHOUT_CREW", 
    "WITH_AMMO", 
    "WITH_EQUIPMENT", 
    "WITH_SLOT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.shop.logging_constants.ShopLogKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "SHOP", 
    "SHOP_OVERLAY", 
    "SHOP_VIEW", 
    "STYLE_PREVIEW", 
    "VEHICLE_BUY_VIEW", 
    "VEHICLE_PACK_PREVIEW", 
    "VEHICLE_PACK_PURCHASE_CONFIRMATION", 
    "VEHICLE_PREVIEW", 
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

- uilogging.shop.logging_constants.Enum — DECLARES_METHOD → uilogging.shop.logging_constants.Enum._convert (Runtime class dictionary)
- uilogging.shop.logging_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.shop.logging_constants.ShopCloseItemStates — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.shop.logging_constants.ShopLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.shop.logging_constants.ShopLogButtons — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.shop.logging_constants.ShopLogItemStates — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.shop.logging_constants.ShopLogKeys — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:04Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 7 relationships.
