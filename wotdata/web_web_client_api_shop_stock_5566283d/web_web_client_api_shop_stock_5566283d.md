# web.web_client_api.shop.stock runtime API

- Module: web.web_client_api.shop.stock
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:41Z
- Symbols: 149
- Resources: 0

## Runtime symbols

### web.web_client_api.shop.stock

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "Field", 
    "GUI_ITEM_TYPE", 
    "ID_IN_LIST", 
    "IGoodiesCache", 
    "IItemsCache", 
    "IdInListCriteria", 
    "ItemPrice", 
    "ItemsWebApiMixin", 
    "Money", 
    "PredicateCondition", 
    "R", 
    "REQ_CRITERIA", 
    "RequestCriteria", 
    "ShopCrewCriteria", 
    "ShopItemType", 
    "SoftException", 
    "W2CSchema", 
    "WeakMethodProxy", 
    "_GUI_ITEMS_TYPE_MAP", 
    "_GetItemByCdSchema", 
    "_GetItemsByCdSchema", 
    "_GetItemsSchema", 
    "_ITEMS_CRITERIA_MAP", 
    "_InstalledEnhancements", 
    "_InventoryEnhancements", 
    "_PremiumPack", 
    "_SHOP_CUSTOMIZATION_TYPES", 
    "_SHOP_ITEM_TYPE_MAP", 
    "_parseCriteriaSpec", 
    "absolute_import", 
    "backport", 
    "basestring", 
    "dependency", 
    "formatters", 
    "getAllRecruitsInfo", 
    "getTypeOfCompactDescr", 
    "itertools", 
    "makeTankman", 
    "namedtuple", 
    "partial", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "w2c"
  ]
}

### web.web_client_api.shop.stock.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.stock.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.shop.stock.ID_IN_LIST

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_protector", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_conditions", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "web.web_client_api.shop.stock.IdInListCriteria"
}

### web.web_client_api.shop.stock.IGoodiesCache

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

### web.web_client_api.shop.stock.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache", 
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

### web.web_client_api.shop.stock.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache", 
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

### web.web_client_api.shop.stock.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache", 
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

### web.web_client_api.shop.stock.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache", 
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

### web.web_client_api.shop.stock.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache", 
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

### web.web_client_api.shop.stock.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache", 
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

### web.web_client_api.shop.stock.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache", 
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

### web.web_client_api.shop.stock.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache", 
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

### web.web_client_api.shop.stock.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache", 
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

### web.web_client_api.shop.stock.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache", 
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

### web.web_client_api.shop.stock.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache", 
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

### web.web_client_api.shop.stock.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache", 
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

### web.web_client_api.shop.stock.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache", 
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

### web.web_client_api.shop.stock.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache", 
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

### web.web_client_api.shop.stock.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### web.web_client_api.shop.stock.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.IItemsCache"
}

### web.web_client_api.shop.stock.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.IItemsCache"
}

### web.web_client_api.shop.stock.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.IItemsCache"
}

### web.web_client_api.shop.stock.IdInListCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
  ]
}

### web.web_client_api.shop.stock.ItemPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.stock.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.ItemPrice"
}

### web.web_client_api.shop.stock.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.ItemPrice"
}

### web.web_client_api.shop.stock.ItemsWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ItemsWebApiMixin__collectBoosters", 
    "_ItemsWebApiMixin__collectCrew", 
    "_ItemsWebApiMixin__collectGuiItems", 
    "_ItemsWebApiMixin__collectInstalledEnhancements", 
    "_ItemsWebApiMixin__collectInventoryEnhancements", 
    "_ItemsWebApiMixin__collectItems", 
    "_ItemsWebApiMixin__collectPremiumPacks", 
    "_ItemsWebApiMixin__getCompatVehicles", 
    "_ItemsWebApiMixin__getFittedVehicles", 
    "_ItemsWebApiMixin__getFormatter", 
    "_ItemsWebApiMixin__getItemByCD", 
    "_ItemsWebApiMixin__goodiesCache", 
    "_ItemsWebApiMixin__itemsCache", 
    "_ItemsWebApiMixin__makeFormatterKey", 
    "getItemByCD", 
    "getItems", 
    "getItemsByCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectBoosters

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectCrew

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectGuiItems

- Kind: method
- Signature: (self, itemType, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectInstalledEnhancements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectInventoryEnhancements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectItems

- Kind: method
- Signature: (self, itemType, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectPremiumPacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getCompatVehicles

- Kind: method
- Signature: (self, itemType, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getFittedVehicles

- Kind: method
- Signature: (self, itemType, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getFormatter

- Kind: method
- Signature: (self, itemType, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getItemByCD

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cd", 
      "allowedFields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__makeFormatterKey

- Kind: method
- Signature: (self, itemType, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ItemsWebApiMixin.getItemByCD

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.stock.ItemsWebApiMixin.getItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.stock.ItemsWebApiMixin.getItemsByCD

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.stock.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.stock.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "function", 
      "other"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### web.web_client_api.shop.stock.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "values", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.Money"
}

### web.web_client_api.shop.stock.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.Money"
}

### web.web_client_api.shop.stock.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.Money"
}

### web.web_client_api.shop.stock.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.Money"
}

### web.web_client_api.shop.stock.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.Money"
}

### web.web_client_api.shop.stock.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.Money"
}

### web.web_client_api.shop.stock.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "rate", 
      "default", 
      "useDiscounts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.Money"
}

### web.web_client_api.shop.stock.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "moneyTuple"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "values"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.PredicateCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester._CriteriaCondition"
  ]
}

### web.web_client_api.shop.stock.PredicateCondition.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.PredicateCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.PredicateCondition.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.PredicateCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.stock.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.RequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.stock.RequestCriteria.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.RequestCriteria"
}

### web.web_client_api.shop.stock.RequestCriteria.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.RequestCriteria.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.RequestCriteria.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.ShopCrewCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "PREMIUM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.stock.ShopItemType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ATTACHMENT", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "DECAL", 
    "DEVICE", 
    "EMBLEM", 
    "ENHANCEMENT", 
    "EQUIPMENT", 
    "INSCRIPTION", 
    "MODIFICATION", 
    "MODULE", 
    "PAINT", 
    "PREMIUM", 
    "PROJECTION_DECAL", 
    "SHELL", 
    "STYLE", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.shop.stock.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### web.web_client_api.shop.stock.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.shop.stock.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.stock._GetItemByCdSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "cd", 
    "fields"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.shop.stock._GetItemsByCdSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "cds", 
    "fields"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.shop.stock._GetItemsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "criteria", 
    "fields", 
    "id_list", 
    "type"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.shop.stock._InstalledEnhancements

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_InstalledEnhancements(vehIntCD, enhancements)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "enhancements", 
    "vehIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### web.web_client_api.shop.stock._InstalledEnhancements._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock._InstalledEnhancements", 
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

### web.web_client_api.shop.stock._InstalledEnhancements._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _InstalledEnhancements object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock._InstalledEnhancements", 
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

### web.web_client_api.shop.stock._InstalledEnhancements._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _InstalledEnhancements object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock._InstalledEnhancements", 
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

### web.web_client_api.shop.stock._InstalledEnhancements.enhancements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._InstalledEnhancements"
}

### web.web_client_api.shop.stock._InstalledEnhancements.vehIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._InstalledEnhancements"
}

### web.web_client_api.shop.stock._InventoryEnhancements

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_InventoryEnhancements(id, count)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "id"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### web.web_client_api.shop.stock._InventoryEnhancements._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock._InventoryEnhancements", 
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

### web.web_client_api.shop.stock._InventoryEnhancements._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _InventoryEnhancements object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock._InventoryEnhancements", 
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

### web.web_client_api.shop.stock._InventoryEnhancements._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _InventoryEnhancements object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.stock._InventoryEnhancements", 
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

### web.web_client_api.shop.stock._InventoryEnhancements.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._InventoryEnhancements"
}

### web.web_client_api.shop.stock._InventoryEnhancements.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._InventoryEnhancements"
}

### web.web_client_api.shop.stock._PremiumPack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "buyPrice", 
    "duration", 
    "id", 
    "longDescriptionSpecial", 
    "shortDescriptionSpecial", 
    "userName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.stock._PremiumPack.buyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._PremiumPack"
}

### web.web_client_api.shop.stock._PremiumPack.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._PremiumPack"
}

### web.web_client_api.shop.stock._PremiumPack.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._PremiumPack"
}

### web.web_client_api.shop.stock._PremiumPack.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._PremiumPack"
}

### web.web_client_api.shop.stock._PremiumPack.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._PremiumPack"
}

### web.web_client_api.shop.stock._PremiumPack.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._PremiumPack"
}

### web.web_client_api.shop.stock._parseCriteriaSpec

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "itemType", 
      "spec", 
      "idList"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/shop/stock.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.stock.getAllRecruitsInfo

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.stock.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.makeTankman

- Kind: function
- Signature: (crewItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/crew.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.stock.namedtuple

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

### web.web_client_api.shop.stock.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.stock.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### web.web_client_api.shop.stock.viewvalues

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

### web.web_client_api.shop.stock.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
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

- web.web_client_api.shop.stock.Field — DECLARES_METHOD → web.web_client_api.shop.stock.Field.hasType (Runtime class dictionary)
- web.web_client_api.shop.stock.Field — DECLARES_METHOD → web.web_client_api.shop.stock.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.shop.stock.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.shop.stock.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.stock.IGoodiesCache.clear (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.stock.IGoodiesCache.fini (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.stock.IGoodiesCache.getDemountKit (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.stock.IGoodiesCache.getDemountKits (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.stock.IGoodiesCache.getDiscount (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.stock.IGoodiesCache.getDiscounts (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.stock.IGoodiesCache.getGoodie (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.stock.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.stock.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.stock.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.stock.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.stock.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.stock.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache — DECLARES_METHOD → web.web_client_api.shop.stock.IGoodiesCache.init (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- web.web_client_api.shop.stock.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.stock.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.shop.stock.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.stock.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.shop.stock.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.stock.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.shop.stock.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.stock.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.shop.stock.IItemsCache — DECLARES_PROPERTY → web.web_client_api.shop.stock.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.shop.stock.IItemsCache — DECLARES_PROPERTY → web.web_client_api.shop.stock.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.shop.stock.IItemsCache — DECLARES_PROPERTY → web.web_client_api.shop.stock.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.shop.stock.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.shop.stock.IdInListCriteria — INHERITS → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Runtime class __bases__)
- web.web_client_api.shop.stock.ItemPrice — DECLARES_METHOD → web.web_client_api.shop.stock.ItemPrice.getActionPrc (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemPrice — DECLARES_METHOD → web.web_client_api.shop.stock.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemPrice — DECLARES_METHOD → web.web_client_api.shop.stock.ItemPrice.getCurrency (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemPrice — DECLARES_METHOD → web.web_client_api.shop.stock.ItemPrice.isActionPrice (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemPrice — DECLARES_METHOD → web.web_client_api.shop.stock.ItemPrice.isDefined (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemPrice — DECLARES_PROPERTY → web.web_client_api.shop.stock.ItemPrice.defPrice (Runtime property descriptor)
- web.web_client_api.shop.stock.ItemPrice — DECLARES_PROPERTY → web.web_client_api.shop.stock.ItemPrice.price (Runtime property descriptor)
- web.web_client_api.shop.stock.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectBoosters (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectCrew (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectGuiItems (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectInstalledEnhancements (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectInventoryEnhancements (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectItems (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectPremiumPacks (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getCompatVehicles (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getFittedVehicles (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getFormatter (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getItemByCD (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__makeFormatterKey (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stock.ItemsWebApiMixin.getItemByCD (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stock.ItemsWebApiMixin.getItems (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.stock.ItemsWebApiMixin.getItemsByCD (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money._Money__convert (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money._copy (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money._setValue (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.apply (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.copy (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.exchange (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.extractMoneyDict (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.get (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.getCurrency (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.getNegative (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.getPositive (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.getSetCurrencies (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.getShortage (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.getSignValue (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.hasMoney (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.isCompound (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.isCurrencyDefined (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.isDefined (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.isSet (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.items (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.iterallitems (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.iteritems (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.makeFrom (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.makeFromMoneyTuple (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.makeMoney (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.replace (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.replaceAll (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.toAbs (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.toDict (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.toDictsList (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.toMoneyTuple (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.toNonNegative (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_METHOD → web.web_client_api.shop.stock.Money.toSignDict (Runtime class dictionary)
- web.web_client_api.shop.stock.Money — DECLARES_PROPERTY → web.web_client_api.shop.stock.Money.bpcoin (Runtime property descriptor)
- web.web_client_api.shop.stock.Money — DECLARES_PROPERTY → web.web_client_api.shop.stock.Money.credits (Runtime property descriptor)
- web.web_client_api.shop.stock.Money — DECLARES_PROPERTY → web.web_client_api.shop.stock.Money.crystal (Runtime property descriptor)
- web.web_client_api.shop.stock.Money — DECLARES_PROPERTY → web.web_client_api.shop.stock.Money.currencies (Runtime property descriptor)
- web.web_client_api.shop.stock.Money — DECLARES_PROPERTY → web.web_client_api.shop.stock.Money.equipCoin (Runtime property descriptor)
- web.web_client_api.shop.stock.Money — DECLARES_PROPERTY → web.web_client_api.shop.stock.Money.eventCoin (Runtime property descriptor)
- web.web_client_api.shop.stock.Money — DECLARES_PROPERTY → web.web_client_api.shop.stock.Money.gold (Runtime property descriptor)
- web.web_client_api.shop.stock.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.PredicateCondition — DECLARES_METHOD → web.web_client_api.shop.stock.PredicateCondition.getIntCDProtector (Runtime class dictionary)
- web.web_client_api.shop.stock.PredicateCondition — DECLARES_METHOD → web.web_client_api.shop.stock.PredicateCondition.lookInInventory (Runtime class dictionary)
- web.web_client_api.shop.stock.PredicateCondition — INHERITS → gui.shared.utils.requesters.ItemsRequester._CriteriaCondition (Runtime class __bases__)
- web.web_client_api.shop.stock.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.shop.stock.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.shop.stock.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.shop.stock.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.shop.stock.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.shop.stock.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.shop.stock.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.shop.stock.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.RequestCriteria — DECLARES_METHOD → web.web_client_api.shop.stock.RequestCriteria.getConditions (Runtime class dictionary)
- web.web_client_api.shop.stock.RequestCriteria — DECLARES_METHOD → web.web_client_api.shop.stock.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- web.web_client_api.shop.stock.RequestCriteria — DECLARES_METHOD → web.web_client_api.shop.stock.RequestCriteria.lookInInventory (Runtime class dictionary)
- web.web_client_api.shop.stock.RequestCriteria — DECLARES_PROPERTY → web.web_client_api.shop.stock.RequestCriteria.conditions (Runtime property descriptor)
- web.web_client_api.shop.stock.RequestCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.ShopCrewCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.ShopItemType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.shop.stock.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- web.web_client_api.shop.stock.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.shop.stock.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock._GetItemByCdSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.stock._GetItemsByCdSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.stock._GetItemsSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.stock._InstalledEnhancements — DECLARES_METHOD → web.web_client_api.shop.stock._InstalledEnhancements._asdict (Runtime class dictionary)
- web.web_client_api.shop.stock._InstalledEnhancements — DECLARES_METHOD → web.web_client_api.shop.stock._InstalledEnhancements._make (Runtime class dictionary)
- web.web_client_api.shop.stock._InstalledEnhancements — DECLARES_METHOD → web.web_client_api.shop.stock._InstalledEnhancements._replace (Runtime class dictionary)
- web.web_client_api.shop.stock._InstalledEnhancements — DECLARES_PROPERTY → web.web_client_api.shop.stock._InstalledEnhancements.enhancements (Runtime property descriptor)
- web.web_client_api.shop.stock._InstalledEnhancements — DECLARES_PROPERTY → web.web_client_api.shop.stock._InstalledEnhancements.vehIntCD (Runtime property descriptor)
- web.web_client_api.shop.stock._InstalledEnhancements — INHERITS → __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.shop.stock._InventoryEnhancements — DECLARES_METHOD → web.web_client_api.shop.stock._InventoryEnhancements._asdict (Runtime class dictionary)
- web.web_client_api.shop.stock._InventoryEnhancements — DECLARES_METHOD → web.web_client_api.shop.stock._InventoryEnhancements._make (Runtime class dictionary)
- web.web_client_api.shop.stock._InventoryEnhancements — DECLARES_METHOD → web.web_client_api.shop.stock._InventoryEnhancements._replace (Runtime class dictionary)
- web.web_client_api.shop.stock._InventoryEnhancements — DECLARES_PROPERTY → web.web_client_api.shop.stock._InventoryEnhancements.count (Runtime property descriptor)
- web.web_client_api.shop.stock._InventoryEnhancements — DECLARES_PROPERTY → web.web_client_api.shop.stock._InventoryEnhancements.id (Runtime property descriptor)
- web.web_client_api.shop.stock._InventoryEnhancements — INHERITS → __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.shop.stock._PremiumPack — DECLARES_PROPERTY → web.web_client_api.shop.stock._PremiumPack.buyPrice (Runtime property descriptor)
- web.web_client_api.shop.stock._PremiumPack — DECLARES_PROPERTY → web.web_client_api.shop.stock._PremiumPack.duration (Runtime property descriptor)
- web.web_client_api.shop.stock._PremiumPack — DECLARES_PROPERTY → web.web_client_api.shop.stock._PremiumPack.id (Runtime property descriptor)
- web.web_client_api.shop.stock._PremiumPack — DECLARES_PROPERTY → web.web_client_api.shop.stock._PremiumPack.longDescriptionSpecial (Runtime property descriptor)
- web.web_client_api.shop.stock._PremiumPack — DECLARES_PROPERTY → web.web_client_api.shop.stock._PremiumPack.shortDescriptionSpecial (Runtime property descriptor)
- web.web_client_api.shop.stock._PremiumPack — DECLARES_PROPERTY → web.web_client_api.shop.stock._PremiumPack.userName (Runtime property descriptor)
- web.web_client_api.shop.stock._PremiumPack — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock — EXPOSES_RUNTIME_INSTANCE → web.web_client_api.shop.stock.IdInListCriteria (Instance found in module global namespace)
- web.web_client_api.shop.stock — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- web.web_client_api.shop.stock — IMPORTS → helpers.dependency (Runtime module namespace reference)
- web.web_client_api.shop.stock — IMPORTS → itertools (Runtime module namespace reference)
- web.web_client_api.shop.stock — IMPORTS → typing (Runtime module namespace reference)
- web.web_client_api.shop.stock — IMPORTS → web.web_client_api.shop.formatters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:41Z | runtime_introspection | Read-only REPL inventory: 149 symbols and 145 relationships.
