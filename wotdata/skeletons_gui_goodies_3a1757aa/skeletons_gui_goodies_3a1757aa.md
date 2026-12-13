# skeletons.gui.goodies runtime API

- Module: skeletons.gui.goodies
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:01Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### skeletons.gui.goodies

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IBoostersStateProvider", 
    "IGoodiesCache", 
    "TYPE_CHECKING", 
    "absolute_import"
  ]
}

### skeletons.gui.goodies.IBoostersStateProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "getActiveBoosterTypes", 
    "getActiveResources", 
    "getBooster", 
    "getBoosterPriceData", 
    "getBoosters", 
    "getClanReserves", 
    "haveBooster", 
    "isBoosterHiddenInShop", 
    "personalGoodies"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.goodies.IBoostersStateProvider.getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IBoostersStateProvider"
}

### skeletons.gui.goodies.IBoostersStateProvider.getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IBoostersStateProvider"
}

### skeletons.gui.goodies.IBoostersStateProvider.getBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IBoostersStateProvider"
}

### skeletons.gui.goodies.IBoostersStateProvider.getBoosterPriceData

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IBoostersStateProvider"
}

### skeletons.gui.goodies.IBoostersStateProvider.getBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IBoostersStateProvider"
}

### skeletons.gui.goodies.IBoostersStateProvider.getClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IBoostersStateProvider"
}

### skeletons.gui.goodies.IBoostersStateProvider.haveBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IBoostersStateProvider"
}

### skeletons.gui.goodies.IBoostersStateProvider.isBoosterHiddenInShop

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IBoostersStateProvider"
}

### skeletons.gui.goodies.IBoostersStateProvider.personalGoodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.goodies.IBoostersStateProvider"
}

### skeletons.gui.goodies.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### skeletons.gui.goodies.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IGoodiesCache"
}

### skeletons.gui.goodies.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IGoodiesCache"
}

### skeletons.gui.goodies.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IGoodiesCache"
}

### skeletons.gui.goodies.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IGoodiesCache"
}

### skeletons.gui.goodies.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IGoodiesCache"
}

### skeletons.gui.goodies.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IGoodiesCache"
}

### skeletons.gui.goodies.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IGoodiesCache"
}

### skeletons.gui.goodies.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IGoodiesCache"
}

### skeletons.gui.goodies.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IGoodiesCache"
}

### skeletons.gui.goodies.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IGoodiesCache"
}

### skeletons.gui.goodies.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IGoodiesCache"
}

### skeletons.gui.goodies.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IGoodiesCache"
}

### skeletons.gui.goodies.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IGoodiesCache"
}

### skeletons.gui.goodies.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.goodies.IGoodiesCache"
}

### skeletons.gui.goodies.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.goodies.IBoostersStateProvider — DECLARES_METHOD → skeletons.gui.goodies.IBoostersStateProvider.getActiveBoosterTypes (Runtime class dictionary)
- skeletons.gui.goodies.IBoostersStateProvider — DECLARES_METHOD → skeletons.gui.goodies.IBoostersStateProvider.getActiveResources (Runtime class dictionary)
- skeletons.gui.goodies.IBoostersStateProvider — DECLARES_METHOD → skeletons.gui.goodies.IBoostersStateProvider.getBooster (Runtime class dictionary)
- skeletons.gui.goodies.IBoostersStateProvider — DECLARES_METHOD → skeletons.gui.goodies.IBoostersStateProvider.getBoosterPriceData (Runtime class dictionary)
- skeletons.gui.goodies.IBoostersStateProvider — DECLARES_METHOD → skeletons.gui.goodies.IBoostersStateProvider.getBoosters (Runtime class dictionary)
- skeletons.gui.goodies.IBoostersStateProvider — DECLARES_METHOD → skeletons.gui.goodies.IBoostersStateProvider.getClanReserves (Runtime class dictionary)
- skeletons.gui.goodies.IBoostersStateProvider — DECLARES_METHOD → skeletons.gui.goodies.IBoostersStateProvider.haveBooster (Runtime class dictionary)
- skeletons.gui.goodies.IBoostersStateProvider — DECLARES_METHOD → skeletons.gui.goodies.IBoostersStateProvider.isBoosterHiddenInShop (Runtime class dictionary)
- skeletons.gui.goodies.IBoostersStateProvider — DECLARES_PROPERTY → skeletons.gui.goodies.IBoostersStateProvider.personalGoodies (Runtime property descriptor)
- skeletons.gui.goodies.IBoostersStateProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.goodies.IGoodiesCache — DECLARES_METHOD → skeletons.gui.goodies.IGoodiesCache.clear (Runtime class dictionary)
- skeletons.gui.goodies.IGoodiesCache — DECLARES_METHOD → skeletons.gui.goodies.IGoodiesCache.fini (Runtime class dictionary)
- skeletons.gui.goodies.IGoodiesCache — DECLARES_METHOD → skeletons.gui.goodies.IGoodiesCache.getDemountKit (Runtime class dictionary)
- skeletons.gui.goodies.IGoodiesCache — DECLARES_METHOD → skeletons.gui.goodies.IGoodiesCache.getDemountKits (Runtime class dictionary)
- skeletons.gui.goodies.IGoodiesCache — DECLARES_METHOD → skeletons.gui.goodies.IGoodiesCache.getDiscount (Runtime class dictionary)
- skeletons.gui.goodies.IGoodiesCache — DECLARES_METHOD → skeletons.gui.goodies.IGoodiesCache.getDiscounts (Runtime class dictionary)
- skeletons.gui.goodies.IGoodiesCache — DECLARES_METHOD → skeletons.gui.goodies.IGoodiesCache.getGoodie (Runtime class dictionary)
- skeletons.gui.goodies.IGoodiesCache — DECLARES_METHOD → skeletons.gui.goodies.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- skeletons.gui.goodies.IGoodiesCache — DECLARES_METHOD → skeletons.gui.goodies.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- skeletons.gui.goodies.IGoodiesCache — DECLARES_METHOD → skeletons.gui.goodies.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- skeletons.gui.goodies.IGoodiesCache — DECLARES_METHOD → skeletons.gui.goodies.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- skeletons.gui.goodies.IGoodiesCache — DECLARES_METHOD → skeletons.gui.goodies.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- skeletons.gui.goodies.IGoodiesCache — DECLARES_METHOD → skeletons.gui.goodies.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- skeletons.gui.goodies.IGoodiesCache — DECLARES_METHOD → skeletons.gui.goodies.IGoodiesCache.init (Runtime class dictionary)
- skeletons.gui.goodies.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:01Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 25 relationships.
