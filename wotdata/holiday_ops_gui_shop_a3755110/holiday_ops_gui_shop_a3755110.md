# holiday_ops.gui.shop runtime API

- Module: holiday_ops.gui.shop
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:17Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### holiday_ops.gui.shop

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ConstInjector", 
    "GoldPurchaseReason", 
    "HOGoldPurchaseReason", 
    "Source", 
    "_getParams", 
    "absolute_import", 
    "registerShopBuyGold", 
    "showBuyGoldForMasteryReward", 
    "showBuyGoldForPet", 
    "showBuyGoldForSack", 
    "showBuyGoldWebOverlay"
  ]
}

### holiday_ops.gui.shop.ConstInjector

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

### holiday_ops.gui.shop.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.shop.ConstInjector"
}

### holiday_ops.gui.shop.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.shop.ConstInjector"
}

### holiday_ops.gui.shop.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.shop.ConstInjector"
}

### holiday_ops.gui.shop.GoldPurchaseReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_PASS", 
    "BATTLE_PASS_LEVELS", 
    "BERTH", 
    "BUNDLE", 
    "CREW", 
    "CUSTOMIZATION", 
    "EQUIPMENT", 
    "MASTERY_REWARD", 
    "PERSONAL_RESERVES", 
    "PET", 
    "RENT", 
    "SACK", 
    "SLOT", 
    "VEHICLE", 
    "XP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.shop.HOGoldPurchaseReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MASTERY_REWARD", 
    "PET", 
    "SACK", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.shop.GoldPurchaseReason", 
    "constants_utils.ConstInjector"
  ]
}

### holiday_ops.gui.shop.Source

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "EXTERNAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.shop._getParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.shop.registerShopBuyGold

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.shop.showBuyGoldForMasteryReward

- Kind: function
- Signature: (fullPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.shop.showBuyGoldForPet

- Kind: function
- Signature: (fullPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.shop.showBuyGoldForSack

- Kind: function
- Signature: (fullPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.shop.showBuyGoldWebOverlay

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

- holiday_ops.gui.shop.ConstInjector — DECLARES_METHOD → holiday_ops.gui.shop.ConstInjector._isEligible (Runtime class dictionary)
- holiday_ops.gui.shop.ConstInjector — DECLARES_METHOD → holiday_ops.gui.shop.ConstInjector.getExtraAttrs (Runtime class dictionary)
- holiday_ops.gui.shop.ConstInjector — DECLARES_METHOD → holiday_ops.gui.shop.ConstInjector.inject (Runtime class dictionary)
- holiday_ops.gui.shop.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.shop.GoldPurchaseReason — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.shop.HOGoldPurchaseReason — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.gui.shop.HOGoldPurchaseReason — INHERITS → gui.shop.GoldPurchaseReason (Runtime class __bases__)
- holiday_ops.gui.shop.Source — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:17Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 8 relationships.
