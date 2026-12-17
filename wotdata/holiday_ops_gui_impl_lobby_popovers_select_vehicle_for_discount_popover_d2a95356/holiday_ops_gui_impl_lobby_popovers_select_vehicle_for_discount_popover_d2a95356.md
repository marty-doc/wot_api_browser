# holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover runtime API

- Module: holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:26Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ApplyVehicleDiscountProcessor", 
    "CACHE_SYNC_REASON", 
    "DiscountPopoverModel", 
    "DiscountVehicleCardTooltip", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS", 
    "IItemsCache", 
    "NotificationPriorityLevel", 
    "R", 
    "REQ_CRITERIA", 
    "SelectVehicleForDiscountPopover", 
    "SystemMessages", 
    "VariadicDiscount", 
    "ViewComponent", 
    "absolute_import", 
    "backport", 
    "decorators", 
    "dependency", 
    "getTypeOfCompactDescr", 
    "json", 
    "viewvalues"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_CUSTOM_ERRORS_MAP", 
    "_errorHandler", 
    "_festivityFactory", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getDiscount", 
    "getLevel", 
    "getNationsOrder", 
    "getNationsOrderType", 
    "getVehicles", 
    "getVehiclesType", 
    "onSelectVehicle", 
    "onSetVariadicID", 
    "setDiscount", 
    "setLevel", 
    "setNationsOrder", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/discount_popover_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/discount_popover_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/discount_popover_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getNationsOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/discount_popover_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getNationsOrderType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/discount_popover_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/discount_popover_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/discount_popover_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/discount_popover_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/discount_popover_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setNationsOrder

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/discount_popover_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/popovers/discount_popover_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_DiscountVehicleCardTooltip__fillVehiclesList", 
    "_DiscountVehicleCardTooltip__getCard", 
    "_DiscountVehicleCardTooltip__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip._DiscountVehicleCardTooltip__fillVehiclesList

- Kind: method
- Signature: (self, vehicleIntCD, vehiclesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleIntCD", 
      "vehiclesList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/discount_vehicle_card_tooltip.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip._DiscountVehicleCardTooltip__getCard

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/discount_vehicle_card_tooltip.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/discount_vehicle_card_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.GUI_ITEM_TYPE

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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache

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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA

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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA", 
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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA", 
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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA", 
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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA", 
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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA", 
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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA", 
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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA", 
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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SelectVehicleForDiscountPopover__itemsCache", 
    "_SelectVehicleForDiscountPopover__onResync", 
    "_SelectVehicleForDiscountPopover__onSelectVehicle", 
    "_SelectVehicleForDiscountPopover__onSetVariadicID", 
    "_SelectVehicleForDiscountPopover__setItem", 
    "_SelectVehicleForDiscountPopover__updateData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/select_vehicle_for_discount_popover.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onSelectVehicle

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onSetVariadicID

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/select_vehicle_for_discount_popover.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__setItem

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/select_vehicle_for_discount_popover.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/select_vehicle_for_discount_popover.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/select_vehicle_for_discount_popover.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/select_vehicle_for_discount_popover.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/select_vehicle_for_discount_popover.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._toModelItem

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/select_vehicle_for_discount_popover.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/select_vehicle_for_discount_popover.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VariadicDiscount__getVehicleDiscounts", 
    "_itemsCache", 
    "getDiscountValue", 
    "getID", 
    "getSelectedVehicle", 
    "getTankLevel", 
    "getVehiclesByDiscount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount._VariadicDiscount__getVehicleDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/variadic_discount.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getDiscountValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/variadic_discount.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/variadic_discount.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/variadic_discount.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getTankLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/variadic_discount.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getVehiclesByDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/variadic_discount.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent"
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.getTypeOfCompactDescr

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

### holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.viewvalues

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

- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor._request (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ApplyVehicleDiscountProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getDiscount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getNationsOrder (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getNationsOrderType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getVehicles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.getVehiclesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setDiscount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setNationsOrder (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel.setVehicles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountPopoverModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip._DiscountVehicleCardTooltip__fillVehiclesList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip._DiscountVehicleCardTooltip__getCard (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.DiscountVehicleCardTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.NotificationPriorityLevel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onResync (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onSelectVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__onSetVariadicID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__setItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._SelectVehicleForDiscountPopover__updateData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover._toModelItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.SelectVehicleForDiscountPopover — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount._VariadicDiscount__getVehicleDiscounts (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getDiscountValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getSelectedVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getTankLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount.getVehiclesByDiscount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.VariadicDiscount — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.select_vehicle_for_discount_popover — IMPORTS → json (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:26Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 86 relationships.
