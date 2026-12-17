# web.web_client_api.vehicles runtime API

- Module: web.web_client_api.vehicles
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:52Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### web.web_client_api.vehicles

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "DismountEnhancementProcessor", 
    "Field", 
    "IItemsCache", 
    "ItemsWebApiMixin", 
    "SetEnhancementProcessor", 
    "VehiclesWebApi", 
    "W2CSchema", 
    "_VehicleEnhancementDismountSchema", 
    "_VehicleEnhancementEquipSchema", 
    "_VehicleInfoSchema", 
    "absolute_import", 
    "dependency", 
    "long", 
    "nations", 
    "params", 
    "vehicles", 
    "w2c", 
    "w2capi"
  ]
}

### web.web_client_api.vehicles.DismountEnhancementProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### web.web_client_api.vehicles.DismountEnhancementProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.DismountEnhancementProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.vehicles.Field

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

### web.web_client_api.vehicles.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.Field", 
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

### web.web_client_api.vehicles.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.Field", 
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

### web.web_client_api.vehicles.IItemsCache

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

### web.web_client_api.vehicles.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.vehicles.IItemsCache"
}

### web.web_client_api.vehicles.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.IItemsCache", 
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

### web.web_client_api.vehicles.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.IItemsCache", 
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

### web.web_client_api.vehicles.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.vehicles.IItemsCache"
}

### web.web_client_api.vehicles.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.IItemsCache", 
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

### web.web_client_api.vehicles.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.IItemsCache", 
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

### web.web_client_api.vehicles.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.vehicles.IItemsCache"
}

### web.web_client_api.vehicles.ItemsWebApiMixin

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

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectBoosters

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin", 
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

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectCrew

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin", 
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

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectGuiItems

- Kind: method
- Signature: (self, itemType, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin", 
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

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectInstalledEnhancements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin", 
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

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectInventoryEnhancements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin", 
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

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectItems

- Kind: method
- Signature: (self, itemType, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin", 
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

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectPremiumPacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin", 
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

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getCompatVehicles

- Kind: method
- Signature: (self, itemType, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin", 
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

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getFittedVehicles

- Kind: method
- Signature: (self, itemType, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin", 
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

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getFormatter

- Kind: method
- Signature: (self, itemType, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin", 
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

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getItemByCD

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin", 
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

### web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__makeFormatterKey

- Kind: method
- Signature: (self, itemType, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin", 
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

### web.web_client_api.vehicles.ItemsWebApiMixin.getItemByCD

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin", 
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

### web.web_client_api.vehicles.ItemsWebApiMixin.getItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin", 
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

### web.web_client_api.vehicles.ItemsWebApiMixin.getItemsByCD

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.ItemsWebApiMixin", 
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

### web.web_client_api.vehicles.SetEnhancementProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### web.web_client_api.vehicles.SetEnhancementProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.SetEnhancementProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.vehicles.VehiclesWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehiclesWebApi__getAvgDamageShells", 
    "_VehiclesWebApi__getPiercingPowerShells", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "dismountVehicleEnhancement", 
    "getHandlers", 
    "itemsCache", 
    "setVehicleEnhancement", 
    "vehicleInfo", 
    "vehicleParams", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema", 
    "web.web_client_api.shop.stock.ItemsWebApiMixin"
  ]
}

### web.web_client_api.vehicles.VehiclesWebApi._VehiclesWebApi__getAvgDamageShells

- Kind: method
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.VehiclesWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/vehicles/__init__.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.vehicles.VehiclesWebApi._VehiclesWebApi__getPiercingPowerShells

- Kind: method
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.VehiclesWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/vehicles/__init__.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.vehicles.VehiclesWebApi.dismountVehicleEnhancement

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.VehiclesWebApi", 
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

### web.web_client_api.vehicles.VehiclesWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.VehiclesWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.vehicles.VehiclesWebApi.setVehicleEnhancement

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.VehiclesWebApi", 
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

### web.web_client_api.vehicles.VehiclesWebApi.vehicleInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.VehiclesWebApi", 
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

### web.web_client_api.vehicles.VehiclesWebApi.vehicleParams

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.vehicles.VehiclesWebApi", 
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

### web.web_client_api.vehicles.W2CSchema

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

### web.web_client_api.vehicles._VehicleEnhancementDismountSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "slot", 
    "vehicle_int_cd"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.vehicles._VehicleEnhancementEquipSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "enhancement_id", 
    "slot", 
    "vehicle_int_cd"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.vehicles._VehicleInfoSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "vehicle_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.vehicles.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.vehicles.w2c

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

### web.web_client_api.vehicles.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "key", 
      "finiHandlerName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 383, 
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

- web.web_client_api.vehicles.DismountEnhancementProcessor — DECLARES_METHOD → web.web_client_api.vehicles.DismountEnhancementProcessor._request (Runtime class dictionary)
- web.web_client_api.vehicles.DismountEnhancementProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- web.web_client_api.vehicles.Field — DECLARES_METHOD → web.web_client_api.vehicles.Field.hasType (Runtime class dictionary)
- web.web_client_api.vehicles.Field — DECLARES_METHOD → web.web_client_api.vehicles.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.vehicles.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.vehicles.IItemsCache — DECLARES_METHOD → web.web_client_api.vehicles.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.vehicles.IItemsCache — DECLARES_METHOD → web.web_client_api.vehicles.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.vehicles.IItemsCache — DECLARES_METHOD → web.web_client_api.vehicles.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.vehicles.IItemsCache — DECLARES_METHOD → web.web_client_api.vehicles.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.vehicles.IItemsCache — DECLARES_PROPERTY → web.web_client_api.vehicles.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.vehicles.IItemsCache — DECLARES_PROPERTY → web.web_client_api.vehicles.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.vehicles.IItemsCache — DECLARES_PROPERTY → web.web_client_api.vehicles.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.vehicles.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.vehicles.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectBoosters (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectCrew (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectGuiItems (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectInstalledEnhancements (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectInventoryEnhancements (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectItems (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__collectPremiumPacks (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getCompatVehicles (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getFittedVehicles (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getFormatter (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__getItemByCD (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.vehicles.ItemsWebApiMixin._ItemsWebApiMixin__makeFormatterKey (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.vehicles.ItemsWebApiMixin.getItemByCD (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.vehicles.ItemsWebApiMixin.getItems (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin — DECLARES_METHOD → web.web_client_api.vehicles.ItemsWebApiMixin.getItemsByCD (Runtime class dictionary)
- web.web_client_api.vehicles.ItemsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.vehicles.SetEnhancementProcessor — DECLARES_METHOD → web.web_client_api.vehicles.SetEnhancementProcessor._request (Runtime class dictionary)
- web.web_client_api.vehicles.SetEnhancementProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- web.web_client_api.vehicles.VehiclesWebApi — DECLARES_METHOD → web.web_client_api.vehicles.VehiclesWebApi._VehiclesWebApi__getAvgDamageShells (Runtime class dictionary)
- web.web_client_api.vehicles.VehiclesWebApi — DECLARES_METHOD → web.web_client_api.vehicles.VehiclesWebApi._VehiclesWebApi__getPiercingPowerShells (Runtime class dictionary)
- web.web_client_api.vehicles.VehiclesWebApi — DECLARES_METHOD → web.web_client_api.vehicles.VehiclesWebApi.dismountVehicleEnhancement (Runtime class dictionary)
- web.web_client_api.vehicles.VehiclesWebApi — DECLARES_METHOD → web.web_client_api.vehicles.VehiclesWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.vehicles.VehiclesWebApi — DECLARES_METHOD → web.web_client_api.vehicles.VehiclesWebApi.setVehicleEnhancement (Runtime class dictionary)
- web.web_client_api.vehicles.VehiclesWebApi — DECLARES_METHOD → web.web_client_api.vehicles.VehiclesWebApi.vehicleInfo (Runtime class dictionary)
- web.web_client_api.vehicles.VehiclesWebApi — DECLARES_METHOD → web.web_client_api.vehicles.VehiclesWebApi.vehicleParams (Runtime class dictionary)
- web.web_client_api.vehicles.VehiclesWebApi — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.vehicles.VehiclesWebApi — INHERITS → web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- web.web_client_api.vehicles.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.vehicles._VehicleEnhancementDismountSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.vehicles._VehicleEnhancementEquipSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.vehicles._VehicleInfoSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.vehicles.long — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.vehicles — IMPORTS → gui.shared.items_parameters.params (Runtime module namespace reference)
- web.web_client_api.vehicles — IMPORTS → helpers.dependency (Runtime module namespace reference)
- web.web_client_api.vehicles — IMPORTS → items.vehicles (Runtime module namespace reference)
- web.web_client_api.vehicles — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:52Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 49 relationships.
