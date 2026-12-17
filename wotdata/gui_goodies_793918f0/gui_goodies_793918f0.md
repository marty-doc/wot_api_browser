# gui.goodies runtime API

- Module: gui.goodies
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:31Z
- Symbols: 97
- Resources: 0

## Runtime symbols

### gui.goodies

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BoosterStateProvider", 
    "DependencyManager", 
    "GoodiesCache", 
    "IBoostersStateProvider", 
    "IGoodiesCache", 
    "IStorageNovelty", 
    "StorageNovelty", 
    "booster_state_provider", 
    "demount_kit", 
    "getGoodiesCacheConfig", 
    "getStorageNoveltyConfig", 
    "goodie_items", 
    "goodies_cache", 
    "goodies_constants", 
    "storage_novelty"
  ]
}

### gui.goodies.BoosterStateProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_filterOutExpired", 
    "_timeTillNextNotification", 
    "addBooster", 
    "buildCache", 
    "clear", 
    "fini", 
    "getActiveBoosterTypes", 
    "getActiveResources", 
    "getBooster", 
    "getBoosterPriceData", 
    "getBoosters", 
    "getClanReserves", 
    "haveBooster", 
    "isBoosterHiddenInShop", 
    "onAvatarBecomeNonPlayer", 
    "onAvatarBecomePlayer", 
    "personalGoodies"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.goodies.BoosterStateProvider._filterOutExpired

- Kind: method
- Signature: (self, stateInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider._timeTillNextNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider.addBooster

- Kind: method
- Signature: (self, bID, booster, stateInfo, resourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "bID", 
      "booster", 
      "stateInfo", 
      "resourceData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider.buildCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider.getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider.getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider.getBooster

- Kind: method
- Signature: (self, boosterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider.getBoosterPriceData

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider.getBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider.getClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider.haveBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider.isBoosterHiddenInShop

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider.onAvatarBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.BoosterStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/booster_state_provider.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.BoosterStateProvider.personalGoodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.BoosterStateProvider"
}

### gui.goodies.DependencyManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_DependencyManager__replacedServices", 
    "_DependencyManager__services", 
    "_validate", 
    "addConfig", 
    "addInstance", 
    "addRuntime", 
    "clear", 
    "getService", 
    "replaceInstance"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.goodies.DependencyManager._validate

- Kind: method
- Signature: (self, class_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.DependencyManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "class_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.DependencyManager.addConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.DependencyManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.DependencyManager.addInstance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.DependencyManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "class_", 
      "obj", 
      "finalizer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.DependencyManager.addRuntime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.DependencyManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "class_", 
      "creator", 
      "finalizer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.DependencyManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.DependencyManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.DependencyManager.getService

- Kind: method
- Signature: (self, class_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.DependencyManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "class_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.DependencyManager.replaceInstance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.DependencyManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "class_", 
      "obj", 
      "finalizer", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_GoodiesCache__clearCache", 
    "_GoodiesCache__getGoodieItem", 
    "_GoodiesCache__getGoodies", 
    "_GoodiesCache__makeGoodie", 
    "_items", 
    "clear", 
    "fini", 
    "getActiveBoosterTypes", 
    "getActiveResources", 
    "getBooster", 
    "getBoosterPriceData", 
    "getBoosters", 
    "getClanReserves", 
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
    "haveBooster", 
    "init", 
    "isBoosterHiddenInShop", 
    "itemsCache", 
    "personalGoodies"
  ], 
  "bases": [
    "skeletons.gui.goodies.IGoodiesCache"
  ]
}

### gui.goodies.GoodiesCache._GoodiesCache__clearCache

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache._GoodiesCache__getGoodieItem

- Kind: method
- Signature: (self, itemID, itemShopRef, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemID", 
      "itemShopRef", 
      "currency"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache._GoodiesCache__getGoodies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "goodies", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache._GoodiesCache__makeGoodie

- Kind: method
- Signature: (self, goodieID, goodieDescription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "goodieID", 
      "goodieDescription"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache._items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.GoodiesCache"
}

### gui.goodies.GoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getBoosterPriceData

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseFormID", 
      "currency"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.haveBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.isBoosterHiddenInShop

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.GoodiesCache.personalGoodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.GoodiesCache"
}

### gui.goodies.IBoostersStateProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.goodies.IBoostersStateProvider.getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IBoostersStateProvider.getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IBoostersStateProvider.getBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IBoostersStateProvider.getBoosterPriceData

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IBoostersStateProvider.getBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IBoostersStateProvider.getClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IBoostersStateProvider.haveBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IBoostersStateProvider.isBoosterHiddenInShop

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IBoostersStateProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IBoostersStateProvider.personalGoodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.IBoostersStateProvider"
}

### gui.goodies.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.goodies.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.IStorageNovelty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

### gui.goodies.StorageNovelty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_StorageNovelty__goodiesCache", 
    "_StorageNovelty__isRecertificationFormsEnabled", 
    "_StorageNovelty__itemsCache", 
    "_StorageNovelty__lobbyContext", 
    "_StorageNovelty__noveltyData", 
    "_StorageNovelty__onCacheResync", 
    "_StorageNovelty__onGoodiesUpdated", 
    "_StorageNovelty__resolveNovelty", 
    "fini", 
    "getItemsStatus", 
    "init", 
    "isItemsEnabled", 
    "noveltyCount", 
    "setAsSeen", 
    "showNovelty"
  ], 
  "bases": [
    "skeletons.gui.storage_novelty.IStorageNovelty"
  ]
}

### gui.goodies.StorageNovelty._StorageNovelty__isRecertificationFormsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.StorageNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/storage_novelty.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.StorageNovelty._StorageNovelty__noveltyData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.StorageNovelty"
}

### gui.goodies.StorageNovelty._StorageNovelty__onCacheResync

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.StorageNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/storage_novelty.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.goodies.StorageNovelty._StorageNovelty__onGoodiesUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.StorageNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/storage_novelty.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.goodies.StorageNovelty._StorageNovelty__resolveNovelty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.StorageNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/storage_novelty.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.StorageNovelty.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.StorageNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/storage_novelty.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.StorageNovelty.getItemsStatus

- Kind: method
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.StorageNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/storage_novelty.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.StorageNovelty.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.StorageNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/storage_novelty.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.StorageNovelty.isItemsEnabled

- Kind: method
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.StorageNovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/storage_novelty.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.StorageNovelty.noveltyCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.StorageNovelty"
}

### gui.goodies.StorageNovelty.setAsSeen

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.StorageNovelty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/storage_novelty.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.StorageNovelty.showNovelty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.StorageNovelty"
}

### gui.goodies.getGoodiesCacheConfig

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "manager"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/__init__.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.getStorageNoveltyConfig

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "manager"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/__init__.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider._filterOutExpired (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider._timeTillNextNotification (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider.addBooster (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider.buildCache (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider.clear (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider.fini (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider.getActiveBoosterTypes (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider.getActiveResources (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider.getBooster (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider.getBoosterPriceData (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider.getBoosters (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider.getClanReserves (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider.haveBooster (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider.isBoosterHiddenInShop (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider.onAvatarBecomeNonPlayer (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_METHOD → gui.goodies.BoosterStateProvider.onAvatarBecomePlayer (Runtime class dictionary)
- gui.goodies.BoosterStateProvider — DECLARES_PROPERTY → gui.goodies.BoosterStateProvider.personalGoodies (Runtime property descriptor)
- gui.goodies.BoosterStateProvider — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.goodies.DependencyManager — DECLARES_METHOD → gui.goodies.DependencyManager._validate (Runtime class dictionary)
- gui.goodies.DependencyManager — DECLARES_METHOD → gui.goodies.DependencyManager.addConfig (Runtime class dictionary)
- gui.goodies.DependencyManager — DECLARES_METHOD → gui.goodies.DependencyManager.addInstance (Runtime class dictionary)
- gui.goodies.DependencyManager — DECLARES_METHOD → gui.goodies.DependencyManager.addRuntime (Runtime class dictionary)
- gui.goodies.DependencyManager — DECLARES_METHOD → gui.goodies.DependencyManager.clear (Runtime class dictionary)
- gui.goodies.DependencyManager — DECLARES_METHOD → gui.goodies.DependencyManager.getService (Runtime class dictionary)
- gui.goodies.DependencyManager — DECLARES_METHOD → gui.goodies.DependencyManager.replaceInstance (Runtime class dictionary)
- gui.goodies.DependencyManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache._GoodiesCache__clearCache (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache._GoodiesCache__getGoodieItem (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache._GoodiesCache__getGoodies (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache._GoodiesCache__makeGoodie (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.clear (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.fini (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getActiveBoosterTypes (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getActiveResources (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getBooster (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getBoosterPriceData (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getBoosters (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getClanReserves (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getDemountKit (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getDemountKits (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getDiscount (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getDiscounts (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getGoodie (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.haveBooster (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.init (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_METHOD → gui.goodies.GoodiesCache.isBoosterHiddenInShop (Runtime class dictionary)
- gui.goodies.GoodiesCache — DECLARES_PROPERTY → gui.goodies.GoodiesCache._items (Runtime property descriptor)
- gui.goodies.GoodiesCache — DECLARES_PROPERTY → gui.goodies.GoodiesCache.personalGoodies (Runtime property descriptor)
- gui.goodies.GoodiesCache — INHERITS → skeletons.gui.goodies.IGoodiesCache (Runtime class __bases__)
- gui.goodies.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.IBoostersStateProvider.getActiveBoosterTypes (Runtime class dictionary)
- gui.goodies.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.IBoostersStateProvider.getActiveResources (Runtime class dictionary)
- gui.goodies.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.IBoostersStateProvider.getBooster (Runtime class dictionary)
- gui.goodies.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.IBoostersStateProvider.getBoosterPriceData (Runtime class dictionary)
- gui.goodies.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.IBoostersStateProvider.getBoosters (Runtime class dictionary)
- gui.goodies.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.IBoostersStateProvider.getClanReserves (Runtime class dictionary)
- gui.goodies.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.IBoostersStateProvider.haveBooster (Runtime class dictionary)
- gui.goodies.IBoostersStateProvider — DECLARES_METHOD → gui.goodies.IBoostersStateProvider.isBoosterHiddenInShop (Runtime class dictionary)
- gui.goodies.IBoostersStateProvider — DECLARES_PROPERTY → gui.goodies.IBoostersStateProvider.personalGoodies (Runtime property descriptor)
- gui.goodies.IBoostersStateProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.IGoodiesCache — DECLARES_METHOD → gui.goodies.IGoodiesCache.clear (Runtime class dictionary)
- gui.goodies.IGoodiesCache — DECLARES_METHOD → gui.goodies.IGoodiesCache.fini (Runtime class dictionary)
- gui.goodies.IGoodiesCache — DECLARES_METHOD → gui.goodies.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.goodies.IGoodiesCache — DECLARES_METHOD → gui.goodies.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.goodies.IGoodiesCache — DECLARES_METHOD → gui.goodies.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.goodies.IGoodiesCache — DECLARES_METHOD → gui.goodies.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.goodies.IGoodiesCache — DECLARES_METHOD → gui.goodies.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.goodies.IGoodiesCache — DECLARES_METHOD → gui.goodies.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.goodies.IGoodiesCache — DECLARES_METHOD → gui.goodies.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.goodies.IGoodiesCache — DECLARES_METHOD → gui.goodies.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.goodies.IGoodiesCache — DECLARES_METHOD → gui.goodies.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.goodies.IGoodiesCache — DECLARES_METHOD → gui.goodies.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.goodies.IGoodiesCache — DECLARES_METHOD → gui.goodies.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.goodies.IGoodiesCache — DECLARES_METHOD → gui.goodies.IGoodiesCache.init (Runtime class dictionary)
- gui.goodies.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.goodies.IStorageNovelty — INHERITS → skeletons.gui.INovelty (Runtime class __bases__)
- gui.goodies.StorageNovelty — DECLARES_METHOD → gui.goodies.StorageNovelty._StorageNovelty__isRecertificationFormsEnabled (Runtime class dictionary)
- gui.goodies.StorageNovelty — DECLARES_METHOD → gui.goodies.StorageNovelty._StorageNovelty__onCacheResync (Runtime class dictionary)
- gui.goodies.StorageNovelty — DECLARES_METHOD → gui.goodies.StorageNovelty._StorageNovelty__onGoodiesUpdated (Runtime class dictionary)
- gui.goodies.StorageNovelty — DECLARES_METHOD → gui.goodies.StorageNovelty._StorageNovelty__resolveNovelty (Runtime class dictionary)
- gui.goodies.StorageNovelty — DECLARES_METHOD → gui.goodies.StorageNovelty.fini (Runtime class dictionary)
- gui.goodies.StorageNovelty — DECLARES_METHOD → gui.goodies.StorageNovelty.getItemsStatus (Runtime class dictionary)
- gui.goodies.StorageNovelty — DECLARES_METHOD → gui.goodies.StorageNovelty.init (Runtime class dictionary)
- gui.goodies.StorageNovelty — DECLARES_METHOD → gui.goodies.StorageNovelty.isItemsEnabled (Runtime class dictionary)
- gui.goodies.StorageNovelty — DECLARES_METHOD → gui.goodies.StorageNovelty.setAsSeen (Runtime class dictionary)
- gui.goodies.StorageNovelty — DECLARES_PROPERTY → gui.goodies.StorageNovelty._StorageNovelty__noveltyData (Runtime property descriptor)
- gui.goodies.StorageNovelty — DECLARES_PROPERTY → gui.goodies.StorageNovelty.noveltyCount (Runtime property descriptor)
- gui.goodies.StorageNovelty — DECLARES_PROPERTY → gui.goodies.StorageNovelty.showNovelty (Runtime property descriptor)
- gui.goodies.StorageNovelty — INHERITS → skeletons.gui.storage_novelty.IStorageNovelty (Runtime class __bases__)
- gui.goodies — IMPORTS → gui.goodies.booster_state_provider (Runtime module namespace reference)
- gui.goodies — IMPORTS → gui.goodies.demount_kit (Runtime module namespace reference)
- gui.goodies — IMPORTS → gui.goodies.goodie_items (Runtime module namespace reference)
- gui.goodies — IMPORTS → gui.goodies.goodies_cache (Runtime module namespace reference)
- gui.goodies — IMPORTS → gui.goodies.goodies_constants (Runtime module namespace reference)
- gui.goodies — IMPORTS → gui.goodies.storage_novelty (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:31Z | runtime_introspection | Read-only REPL inventory: 97 symbols and 100 relationships.
