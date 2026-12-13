# gui.impl.lobby.awards.items_collection_provider runtime API

- Module: gui.impl.lobby.awards.items_collection_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:53:52Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.impl.lobby.awards.items_collection_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "EMPTY_TUPLE", 
    "IPurchaseCache", 
    "MultipleProductAwardRewardsMainPacker", 
    "PREFETCHERS", 
    "_OrderHelper", 
    "_addCompensation", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "awardsFactory", 
    "deepcopy", 
    "dependency", 
    "getMultipleProductAwardsBonusPacker", 
    "logging", 
    "mergeBonuses", 
    "packProductBonusModelAndTooltipData", 
    "typing"
  ]
}

### gui.impl.lobby.awards.items_collection_provider.IPurchaseCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "canBeRequestedFromProduct", 
    "fini", 
    "getCachedPurchase", 
    "getProductCode", 
    "init", 
    "requestPurchaseByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.canBeRequestedFromProduct

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.IPurchaseCache"
}

### gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.IPurchaseCache"
}

### gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.getCachedPurchase

- Kind: method
- Signature: (self, pId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.IPurchaseCache"
}

### gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.getProductCode

- Kind: method
- Signature: (self, pId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.IPurchaseCache"
}

### gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.IPurchaseCache"
}

### gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.requestPurchaseByID

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.IPurchaseCache"
}

### gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_MultipleProductAwardRewardsMainPacker__extendSortedBonusList", 
    "_MultipleProductAwardRewardsMainPacker__prefetchEssentialData", 
    "_MultipleProductAwardRewardsMainPacker__purchaseCache", 
    "getWholeBonusesData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker._MultipleProductAwardRewardsMainPacker__extendSortedBonusList

- Kind: method
- Signature: (self, sortedBList, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker"
}

### gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker._MultipleProductAwardRewardsMainPacker__prefetchEssentialData

- Kind: method
- Signature: (self, bonuses, productCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker"
}

### gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker.getWholeBonusesData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker"
}

### gui.impl.lobby.awards.items_collection_provider._OrderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getItemByDictKey", 
    "_getItemByID", 
    "buildSortedBonusList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.awards.items_collection_provider._OrderHelper._getItemByDictKey

- Kind: method
- Signature: (cls, key, validSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider._OrderHelper"
}

### gui.impl.lobby.awards.items_collection_provider._OrderHelper._getItemByID

- Kind: method
- Signature: (cls, itemID, validSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider._OrderHelper"
}

### gui.impl.lobby.awards.items_collection_provider._OrderHelper.buildSortedBonusList

- Kind: method
- Signature: (cls, validData, order, entitlements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider._OrderHelper"
}

### gui.impl.lobby.awards.items_collection_provider._addCompensation

- Kind: function
- Signature: (compensation, toUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.awards.items_collection_provider._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.awards.items_collection_provider.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.awards.items_collection_provider.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.awards.items_collection_provider.awardsFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.awards.items_collection_provider.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.awards.items_collection_provider.getMultipleProductAwardsBonusPacker

- Kind: function
- Signature: (productCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.awards.items_collection_provider.mergeBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.awards.items_collection_provider.packProductBonusModelAndTooltipData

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

- gui.impl.lobby.awards.items_collection_provider.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.fini (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.getProductCode (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.init (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.IPurchaseCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker — DECLARES_METHOD → gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker._MultipleProductAwardRewardsMainPacker__extendSortedBonusList (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker — DECLARES_METHOD → gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker._MultipleProductAwardRewardsMainPacker__prefetchEssentialData (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker — DECLARES_METHOD → gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker.getWholeBonusesData (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.items_collection_provider._OrderHelper — DECLARES_METHOD → gui.impl.lobby.awards.items_collection_provider._OrderHelper._getItemByDictKey (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider._OrderHelper — DECLARES_METHOD → gui.impl.lobby.awards.items_collection_provider._OrderHelper._getItemByID (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider._OrderHelper — DECLARES_METHOD → gui.impl.lobby.awards.items_collection_provider._OrderHelper.buildSortedBonusList (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider._OrderHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.items_collection_provider — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.awards.items_collection_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.awards.items_collection_provider — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.awards.items_collection_provider — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:52Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 19 relationships.
