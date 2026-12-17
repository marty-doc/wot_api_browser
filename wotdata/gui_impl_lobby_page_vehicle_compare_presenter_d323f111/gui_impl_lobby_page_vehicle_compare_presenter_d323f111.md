# gui.impl.lobby.page.vehicle_compare_presenter runtime API

- Module: gui.impl.lobby.page.vehicle_compare_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:36Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### gui.impl.lobby.page.vehicle_compare_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IItemsCache", 
    "IVehicleComparisonBasket", 
    "VehicleCompareModel", 
    "VehicleComparePresenter", 
    "VehicleModel", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "fillVehicleModel"
  ]
}

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache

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

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCompactDesr", 
      "initParameters"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "index", 
      "vehicle", 
      "crewLvl", 
      "crewSkills", 
      "selectedShellIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "getter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getIsEnabled", 
    "getVehicles", 
    "getVehiclesType", 
    "setIsEnabled", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/vehicle_compare_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/vehicle_compare_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/vehicle_compare_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/vehicle_compare_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/vehicle_compare_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.setVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/vehicle_compare_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_VehicleComparePresenter__comparisonBasket", 
    "_VehicleComparePresenter__itemsCache", 
    "_VehicleComparePresenter__onCountChanged", 
    "_VehicleComparePresenter__updateIsEnabled", 
    "_VehicleComparePresenter__updateVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__onCountChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/vehicle_compare_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__updateIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/vehicle_compare_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__updateVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/vehicle_compare_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/vehicle_compare_presenter.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/vehicle_compare_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "AT_SPG", 
    "CHINA", 
    "COLLECTOR_VEHICLES_TAG", 
    "CZECH", 
    "EARN_CRYSTALS", 
    "FRANCE", 
    "GERMANY", 
    "HEAVY_TANK", 
    "ITALY", 
    "JAPAN", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "POLAND", 
    "PREMIUM_IGR_TAG", 
    "PREMIUM_TAG", 
    "SPECIAL", 
    "SPG", 
    "SWEDEN", 
    "UK", 
    "USA", 
    "USSR", 
    "WOT_PLUS_TAG", 
    "_initialize", 
    "getIsPremium", 
    "getLongName", 
    "getName", 
    "getNation", 
    "getRoleKey", 
    "getTags", 
    "getTechName", 
    "getTier", 
    "getType", 
    "getVehicleCD", 
    "setIsPremium", 
    "setLongName", 
    "setName", 
    "setNation", 
    "setRoleKey", 
    "setTags", 
    "setTechName", 
    "setTier", 
    "setType", 
    "setVehicleCD"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getLongName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getRoleKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTechName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getVehicleCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setIsPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setLongName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setRoleKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTechName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTier

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setVehicleCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent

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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent", 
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

### gui.impl.lobby.page.vehicle_compare_presenter.fillVehicleModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "vehicleItem", 
      "tags"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/vehicle_model_helpers.py", 
    "first_line": 16, 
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

- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getVehicles (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getVehiclesType (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.setVehicles (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__onCountChanged (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__updateIsEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__updateVehicles (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getIsPremium (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getLongName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getNation (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getRoleKey (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTags (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTechName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTier (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getType (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getVehicleCD (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setIsPremium (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setLongName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setNation (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setRoleKey (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTags (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTechName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTier (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setType (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setVehicleCD (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:36Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 86 relationships.
