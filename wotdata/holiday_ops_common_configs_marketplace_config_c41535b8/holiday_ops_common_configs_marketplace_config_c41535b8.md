# holiday_ops_common.configs.marketplace_config runtime API

- Module: holiday_ops_common.configs.marketplace_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:29Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### holiday_ops_common.configs.marketplace_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CEIL_EPSILON", 
    "Callable", 
    "CategoryItem", 
    "Dict", 
    "List", 
    "MarketplaceConfig", 
    "MarketplaceConsts", 
    "Optional", 
    "Union", 
    "absolute_import", 
    "ceil", 
    "lmap", 
    "viewitems"
  ]
}

### holiday_ops_common.configs.marketplace_config.CEIL_EPSILON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### holiday_ops_common.configs.marketplace_config.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.marketplace_config.CategoryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_actionDiscountProcessors", 
    "_itemData", 
    "calculateDiscount", 
    "calculateDiscountForBuyReward", 
    "calculateDiscountForCheckPrevHOLevel", 
    "getActions", 
    "getID", 
    "getPrice", 
    "getTotalPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.marketplace_config.CategoryItem.calculateDiscount

- Kind: method
- Signature: (self, inventoryChecker, prevHOLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.marketplace_config.CategoryItem"
}

### holiday_ops_common.configs.marketplace_config.CategoryItem.calculateDiscountForBuyReward

- Kind: method
- Signature: (actionData, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.marketplace_config.CategoryItem"
}

### holiday_ops_common.configs.marketplace_config.CategoryItem.calculateDiscountForCheckPrevHOLevel

- Kind: method
- Signature: (actionData, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.marketplace_config.CategoryItem"
}

### holiday_ops_common.configs.marketplace_config.CategoryItem.getActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.marketplace_config.CategoryItem"
}

### holiday_ops_common.configs.marketplace_config.CategoryItem.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.marketplace_config.CategoryItem"
}

### holiday_ops_common.configs.marketplace_config.CategoryItem.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.marketplace_config.CategoryItem"
}

### holiday_ops_common.configs.marketplace_config.CategoryItem.getTotalPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.marketplace_config.CategoryItem"
}

### holiday_ops_common.configs.marketplace_config.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### holiday_ops_common.configs.marketplace_config.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### holiday_ops_common.configs.marketplace_config.MarketplaceConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_config", 
    "getCategory", 
    "getCategoryByID", 
    "getCategoryByName", 
    "getCategoryItem", 
    "getCategoryItems", 
    "getCategoryNameByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategory

- Kind: method
- Signature: (self, categoryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.marketplace_config.MarketplaceConfig"
}

### holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryByID

- Kind: method
- Signature: (self, categoryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.marketplace_config.MarketplaceConfig"
}

### holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryByName

- Kind: method
- Signature: (self, categoryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.marketplace_config.MarketplaceConfig"
}

### holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryItem

- Kind: method
- Signature: (self, categoryID, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.marketplace_config.MarketplaceConfig"
}

### holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryItems

- Kind: method
- Signature: (self, categoryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.marketplace_config.MarketplaceConfig"
}

### holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryNameByID

- Kind: method
- Signature: (self, categoryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.marketplace_config.MarketplaceConfig"
}

### holiday_ops_common.configs.marketplace_config.MarketplaceConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIONS", 
    "BUY_REWARDS", 
    "CATEGORY_ITEMS", 
    "CATEGORY_NAME", 
    "CHECK_PREV_HO_LEVEL", 
    "CONFIG_NAME", 
    "ITEM_ACTIONS", 
    "ITEM_ID", 
    "ITEM_PRICE", 
    "ITEM_REWARDS", 
    "REWARD_DISCOUNT", 
    "REWARD_SKIP_DUPLICATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.marketplace_config.ceil

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.configs.marketplace_config.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.configs.marketplace_config.viewitems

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

- holiday_ops_common.configs.marketplace_config.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.CategoryItem — DECLARES_METHOD → holiday_ops_common.configs.marketplace_config.CategoryItem.calculateDiscount (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.CategoryItem — DECLARES_METHOD → holiday_ops_common.configs.marketplace_config.CategoryItem.calculateDiscountForBuyReward (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.CategoryItem — DECLARES_METHOD → holiday_ops_common.configs.marketplace_config.CategoryItem.calculateDiscountForCheckPrevHOLevel (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.CategoryItem — DECLARES_METHOD → holiday_ops_common.configs.marketplace_config.CategoryItem.getActions (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.CategoryItem — DECLARES_METHOD → holiday_ops_common.configs.marketplace_config.CategoryItem.getID (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.CategoryItem — DECLARES_METHOD → holiday_ops_common.configs.marketplace_config.CategoryItem.getPrice (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.CategoryItem — DECLARES_METHOD → holiday_ops_common.configs.marketplace_config.CategoryItem.getTotalPrice (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.CategoryItem — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.List — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.MarketplaceConfig — DECLARES_METHOD → holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategory (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.MarketplaceConfig — DECLARES_METHOD → holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryByID (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.MarketplaceConfig — DECLARES_METHOD → holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryByName (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.MarketplaceConfig — DECLARES_METHOD → holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryItem (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.MarketplaceConfig — DECLARES_METHOD → holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryItems (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.MarketplaceConfig — DECLARES_METHOD → holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryNameByID (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.MarketplaceConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.MarketplaceConsts — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:29Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 22 relationships.
