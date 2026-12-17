# items.item_price runtime API

- Module: items.item_price
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:22Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### items.item_price

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Credits", 
    "Gold", 
    "PRICE_TYPE", 
    "absolute_import", 
    "getItemPrice", 
    "getNextBerthPackPrice", 
    "getNextSlotPrice", 
    "old_div", 
    "viewvalues"
  ]
}

### items.item_price.Credits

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

### items.item_price.Gold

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

### items.item_price.PRICE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT", 
    "PERSONAL", 
    "PROMO"
  ], 
  "bases": []
}

### items.item_price.getItemPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "item", 
      "gameParams", 
      "goodies", 
      "goodieTarget"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/item_price.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.item_price.getNextBerthPackPrice

- Kind: function
- Signature: (berths, berthsPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "berths", 
      "berthsPrices"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/item_price.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.item_price.getNextSlotPrice

- Kind: function
- Signature: (slots, slotsPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slots", 
      "slotsPrices"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/item_price.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.item_price.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.item_price.viewvalues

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
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.item_price.Credits — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- items.item_price.Gold — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:22Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 2 relationships.
