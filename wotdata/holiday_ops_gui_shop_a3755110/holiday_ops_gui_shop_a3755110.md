# holiday_ops.gui.shop runtime API

- Module: holiday_ops.gui.shop
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:13Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### holiday_ops.gui.shop

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.gui.shop.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.shop.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.shop.ConstInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.shop.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.shop.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "personality"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.shop.GoldPurchaseReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "attribute_count": 5, 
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
  "attribute_count": 1, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "reason", 
      "price", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/shop.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.shop.registerShopBuyGold

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/shop.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.shop.showBuyGoldForMasteryReward

- Kind: function
- Signature: (fullPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fullPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/shop.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.shop.showBuyGoldForPet

- Kind: function
- Signature: (fullPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fullPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/shop.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.shop.showBuyGoldForSack

- Kind: function
- Signature: (fullPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fullPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/shop.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.shop.showBuyGoldWebOverlay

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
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

- 2026-12-17T12:56:13Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 8 relationships.
