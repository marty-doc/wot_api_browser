# items.item_price runtime API

- Module: items.item_price
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:46Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### items.item_price

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "attribute_count": 5, 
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
  "attribute_count": 5, 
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
  "attribute_count": 5, 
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
  "callable": true
}

### items.item_price.getNextBerthPackPrice

- Kind: function
- Signature: (berths, berthsPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.item_price.getNextSlotPrice

- Kind: function
- Signature: (slots, slotsPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.item_price.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.item_price.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- items.item_price.Credits — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- items.item_price.Gold — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:46Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 2 relationships.
