# frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter runtime API

- Module: frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:23Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FLCarouselVehicleTooltipView", 
    "FLVehicleInventoryPresenter", 
    "R", 
    "VehicleInventoryPresenter", 
    "absolute_import"
  ]
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getBpProgression", 
    "_getDailyXPFactor", 
    "_getIsBpEntityValid"
  ], 
  "bases": [
    "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
  ]
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView._getBpProgression

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tooltips/carousel_vehicle_tooltip.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView._getDailyXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tooltips/carousel_vehicle_tooltip.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView._getIsBpEntityValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tooltips/carousel_vehicle_tooltip.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsBpEntityValid", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_inventory_presenter.VehicleInventoryPresenter"
  ]
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter._getIsBpEntityValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/fl_vehicle_inventory_presenter.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/fl_vehicle_inventory_presenter.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_VehicleInventoryPresenter__battlePass", 
    "_VehicleInventoryPresenter__getCurrentArenaBonusType", 
    "_VehicleInventoryPresenter__getTelecomRentStatus", 
    "_VehicleInventoryPresenter__invalidateSelectedVehicle", 
    "_VehicleInventoryPresenter__isTelecomRentalsEnabled", 
    "_VehicleInventoryPresenter__lobbyContext", 
    "_VehicleInventoryPresenter__onBattlePassSettingsChanged", 
    "_VehicleInventoryPresenter__onBuySlot", 
    "_VehicleInventoryPresenter__onCacheResync", 
    "_VehicleInventoryPresenter__onGoBuyVehicle", 
    "_VehicleInventoryPresenter__onGoRecoverVehicle", 
    "_VehicleInventoryPresenter__onSelectVehicle", 
    "_VehicleInventoryPresenter__onTelecomPendingRentChanged", 
    "_VehicleInventoryPresenter__onTokensUpdated", 
    "_VehicleInventoryPresenter__onVehicleChanged", 
    "_VehicleInventoryPresenter__updateModel", 
    "_VehicleInventoryPresenter__updateSelectedModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_autoSelectVehicle", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getIsBpEntityValid", 
    "_itemsCache", 
    "_onLoading", 
    "createToolTipContent", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__getCurrentArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__getTelecomRentStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__invalidateSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__isTelecomRentalsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onBattlePassSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onBuySlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoBuyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoRecoverVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onSelectVehicle

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onTelecomPendingRentChanged

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onTokensUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__updateSelectedModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._autoSelectVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._getIsBpEntityValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter.onPrbEntitySwitched

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_inventory_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView._getBpProgression (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView._getDailyXPFactor (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView._getIsBpEntityValid (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLCarouselVehicleTooltipView — INHERITS → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter._getIsBpEntityValid (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.FLVehicleInventoryPresenter — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_inventory_presenter.VehicleInventoryPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__getCurrentArenaBonusType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__getTelecomRentStatus (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__invalidateSelectedVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__isTelecomRentalsEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onBuySlot (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onCacheResync (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoBuyVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onGoRecoverVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onSelectVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onTelecomPendingRentChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onTokensUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__onVehicleChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._VehicleInventoryPresenter__updateSelectedModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._autoSelectVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._getCallbacks (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._getIsBpEntityValid (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter.onPrbEntitySwitched (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.fl_vehicle_inventory_presenter.VehicleInventoryPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:23Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 33 relationships.
