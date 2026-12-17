# uilogging.shop.loggers runtime API

- Module: uilogging.shop.loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:04Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### uilogging.shop.loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "FEATURE", 
    "MetricsLogger", 
    "Set", 
    "ShopBundleVehiclePreviewFlowLogger", 
    "ShopBundleVehiclePreviewMetricsLogger", 
    "ShopBuyVehicleMetricsLogger", 
    "ShopCloseItemStates", 
    "ShopLogActions", 
    "ShopLogButtons", 
    "ShopLogItemStates", 
    "ShopLogKeys", 
    "ShopMetricsLogger", 
    "ShopPreviewFlowLogger", 
    "ShopPreviewMetricsLogger", 
    "ShopVehiclePreviewFlowLogger", 
    "ShopVehiclePreviewMetricsLogger", 
    "ShopVehicleStylePreviewFlowLogger", 
    "ShopVehicleStylePreviewMetricsLogger", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "base64UrlDecode", 
    "getPreviewUILoggers", 
    "getProductCodeForPreviewLog", 
    "json", 
    "logging", 
    "noexcept"
  ]
}

### uilogging.shop.loggers.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.shop.loggers.MetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### uilogging.shop.loggers.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.loggers.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.loggers.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel", 
      "timeLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20", 
      "0.0"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.loggers.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### uilogging.shop.loggers.ShopBundleVehiclePreviewFlowLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "logOpenPreview"
  ], 
  "bases": [
    "uilogging.shop.base_loggers.ShopPreviewFlowLogger"
  ]
}

### uilogging.shop.loggers.ShopBundleVehiclePreviewFlowLogger.logOpenPreview

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopBundleVehiclePreviewFlowLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_uniqueItemCode", 
    "logBundlePurchased", 
    "logOpenPurchaseConfirmation", 
    "logPurchaseConfirmationClosed", 
    "onViewClosed", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.shop.base_loggers.ShopPreviewMetricsLogger"
  ]
}

### uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.logBundlePurchased

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.logOpenPurchaseConfirmation

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.logPurchaseConfirmationClosed

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.onViewClosed

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.onViewOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopBuyVehicleMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_itemStates", 
    "_uniqueItemCode", 
    "addItemState", 
    "clearItemStates", 
    "logVehiclePurchaseButtonClicked", 
    "onViewClosed", 
    "onViewOpen", 
    "reset"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.addItemState

- Kind: method
- Signature: (self, itemState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopBuyVehicleMetricsLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/loggers.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.clearItemStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopBuyVehicleMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/loggers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.logVehiclePurchaseButtonClicked

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopBuyVehicleMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.onViewClosed

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopBuyVehicleMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.onViewOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopBuyVehicleMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopBuyVehicleMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/loggers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.loggers.ShopCloseItemStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BACK_BUTTON", 
    "CLOSE_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.shop.loggers.ShopLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CLOSED", 
    "DISPLAYED", 
    "VEHICLE_BUY_VIEW_PURCHASE_BUTTON_CLICKED", 
    "VEHICLE_PACK_PURCHASE_CONFIRMATION_ACCEPTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.shop.loggers.ShopLogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "TO_PREVIEW_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.shop.loggers.ShopLogItemStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_PRODUCT", 
    "PLATFORM_PRODUCT", 
    "WITHOUT_CREW", 
    "WITH_AMMO", 
    "WITH_EQUIPMENT", 
    "WITH_SLOT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.shop.loggers.ShopLogKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "SHOP", 
    "SHOP_OVERLAY", 
    "SHOP_VIEW", 
    "STYLE_PREVIEW", 
    "VEHICLE_BUY_VIEW", 
    "VEHICLE_PACK_PREVIEW", 
    "VEHICLE_PACK_PURCHASE_CONFIRMATION", 
    "VEHICLE_PREVIEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.shop.loggers.ShopMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_item", 
    "onViewClosed"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.shop.loggers.ShopMetricsLogger.onViewClosed

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopPreviewFlowLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "logOpenPreview"
  ], 
  "bases": [
    "uilogging.base.logger.FlowLogger"
  ]
}

### uilogging.shop.loggers.ShopPreviewFlowLogger.logOpenPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopPreviewFlowLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/base_loggers.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.loggers.ShopPreviewMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "logBundlePurchased", 
    "logOpenPurchaseConfirmation", 
    "logPurchaseConfirmationClosed", 
    "onViewClosed", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.shop.loggers.ShopPreviewMetricsLogger.logBundlePurchased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopPreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/base_loggers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.loggers.ShopPreviewMetricsLogger.logOpenPurchaseConfirmation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopPreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/base_loggers.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.loggers.ShopPreviewMetricsLogger.logPurchaseConfirmationClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopPreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/base_loggers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.loggers.ShopPreviewMetricsLogger.onViewClosed

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopPreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/base_loggers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopPreviewMetricsLogger.onViewOpen

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopPreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/base_loggers.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopVehiclePreviewFlowLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "logOpenPreview"
  ], 
  "bases": [
    "uilogging.shop.base_loggers.ShopPreviewFlowLogger"
  ]
}

### uilogging.shop.loggers.ShopVehiclePreviewFlowLogger.logOpenPreview

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopVehiclePreviewFlowLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_uniqueItemCode", 
    "onViewClosed", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.shop.base_loggers.ShopPreviewMetricsLogger"
  ]
}

### uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger.onViewClosed

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger.onViewOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopVehicleStylePreviewFlowLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "logOpenPreview"
  ], 
  "bases": [
    "uilogging.shop.base_loggers.ShopPreviewFlowLogger"
  ]
}

### uilogging.shop.loggers.ShopVehicleStylePreviewFlowLogger.logOpenPreview

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopVehicleStylePreviewFlowLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_uniqueItemCode", 
    "onViewClosed", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.shop.base_loggers.ShopPreviewMetricsLogger"
  ]
}

### uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger.onViewClosed

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger.onViewOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### uilogging.shop.loggers._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### uilogging.shop.loggers.base64UrlDecode

- Kind: function
- Signature: (encodedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "encodedValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/base64_utils.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.loggers.getPreviewUILoggers

- Kind: function
- Signature: (isBundlePack, vehicleCD, buyParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "isBundlePack", 
      "vehicleCD", 
      "buyParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/loggers.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.loggers.getProductCodeForPreviewLog

- Kind: function
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.loggers.noexcept

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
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

- uilogging.shop.loggers.MetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.shop.loggers.MetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.shop.loggers.MetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.shop.loggers.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.shop.loggers.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- uilogging.shop.loggers.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- uilogging.shop.loggers.ShopBundleVehiclePreviewFlowLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopBundleVehiclePreviewFlowLogger.logOpenPreview (Runtime class dictionary)
- uilogging.shop.loggers.ShopBundleVehiclePreviewFlowLogger — INHERITS → uilogging.shop.base_loggers.ShopPreviewFlowLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.logBundlePurchased (Runtime class dictionary)
- uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.logOpenPurchaseConfirmation (Runtime class dictionary)
- uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.logPurchaseConfirmationClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.onViewClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.onViewOpen (Runtime class dictionary)
- uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger — INHERITS → uilogging.shop.base_loggers.ShopPreviewMetricsLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopBuyVehicleMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.addItemState (Runtime class dictionary)
- uilogging.shop.loggers.ShopBuyVehicleMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.clearItemStates (Runtime class dictionary)
- uilogging.shop.loggers.ShopBuyVehicleMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.logVehiclePurchaseButtonClicked (Runtime class dictionary)
- uilogging.shop.loggers.ShopBuyVehicleMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.onViewClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopBuyVehicleMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.onViewOpen (Runtime class dictionary)
- uilogging.shop.loggers.ShopBuyVehicleMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.reset (Runtime class dictionary)
- uilogging.shop.loggers.ShopBuyVehicleMetricsLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopCloseItemStates — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.shop.loggers.ShopLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.shop.loggers.ShopLogButtons — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.shop.loggers.ShopLogItemStates — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.shop.loggers.ShopLogKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.shop.loggers.ShopMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopMetricsLogger.onViewClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopMetricsLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopPreviewFlowLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopPreviewFlowLogger.logOpenPreview (Runtime class dictionary)
- uilogging.shop.loggers.ShopPreviewFlowLogger — INHERITS → uilogging.base.logger.FlowLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopPreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopPreviewMetricsLogger.logBundlePurchased (Runtime class dictionary)
- uilogging.shop.loggers.ShopPreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopPreviewMetricsLogger.logOpenPurchaseConfirmation (Runtime class dictionary)
- uilogging.shop.loggers.ShopPreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopPreviewMetricsLogger.logPurchaseConfirmationClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopPreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopPreviewMetricsLogger.onViewClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopPreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopPreviewMetricsLogger.onViewOpen (Runtime class dictionary)
- uilogging.shop.loggers.ShopPreviewMetricsLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopVehiclePreviewFlowLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopVehiclePreviewFlowLogger.logOpenPreview (Runtime class dictionary)
- uilogging.shop.loggers.ShopVehiclePreviewFlowLogger — INHERITS → uilogging.shop.base_loggers.ShopPreviewFlowLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger.onViewClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger.onViewOpen (Runtime class dictionary)
- uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger — INHERITS → uilogging.shop.base_loggers.ShopPreviewMetricsLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopVehicleStylePreviewFlowLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopVehicleStylePreviewFlowLogger.logOpenPreview (Runtime class dictionary)
- uilogging.shop.loggers.ShopVehicleStylePreviewFlowLogger — INHERITS → uilogging.shop.base_loggers.ShopPreviewFlowLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger.onViewClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger.onViewOpen (Runtime class dictionary)
- uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger — INHERITS → uilogging.shop.base_loggers.ShopPreviewMetricsLogger (Runtime class __bases__)
- uilogging.shop.loggers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.shop.loggers — IMPORTS → json (Runtime module namespace reference)
- uilogging.shop.loggers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:04Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 49 relationships.
