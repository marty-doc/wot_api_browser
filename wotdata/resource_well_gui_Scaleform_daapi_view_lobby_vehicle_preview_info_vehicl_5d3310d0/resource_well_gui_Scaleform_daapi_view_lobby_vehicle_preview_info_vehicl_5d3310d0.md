# resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel runtime API

- Module: resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:59Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "IResourceWellController", 
    "PurchaseMode", 
    "R", 
    "VehiclePreviewBottomPanel", 
    "VehiclePreviewBottomPanelWellMeta", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WellPanelModel", 
    "_BottomPanelView", 
    "absolute_import", 
    "convertPurchaseToEventMode", 
    "dependency", 
    "fillVehicleInfo", 
    "findFirst", 
    "showResourcesLoadingWindow", 
    "viewvalues"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "config", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onEventUpdated", 
    "onNumberRequesterUpdated", 
    "onSettingsChanged", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.PurchaseMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ONE_SERIAL_PRODUCT", 
    "SEQUENTIAL_PRODUCT", 
    "TWO_PARALLEL_PRODUCTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeInjectView", 
    "setRewardID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehiclePreviewBottomPanelWellMeta.VehiclePreviewBottomPanelWellMeta"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/vehicle_preview_bottom_panel.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.setRewardID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/vehicle_preview_bottom_panel.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelWellMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getEventMode", 
    "getIsVisible", 
    "getRegularRewardsCount", 
    "getTopRewardsCount", 
    "getVehicleInfoType", 
    "onAction", 
    "setEventMode", 
    "setIsVisible", 
    "setRegularRewardsCount", 
    "setTopRewardsCount", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/well_panel_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.getEventMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/well_panel_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.getIsVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/well_panel_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.getRegularRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/well_panel_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.getTopRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/well_panel_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/well_panel_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.setEventMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/well_panel_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.setIsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/well_panel_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.setRegularRewardsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/well_panel_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.setTopRewardsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/well_panel_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BottomPanelView__onNumberRequesterUpdated", 
    "_BottomPanelView__resourceWell", 
    "_BottomPanelView__showResourcesLoading", 
    "_BottomPanelView__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoaded", 
    "setRewardID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView._BottomPanelView__onNumberRequesterUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/vehicle_preview_bottom_panel.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView._BottomPanelView__showResourcesLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/vehicle_preview_bottom_panel.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView._BottomPanelView__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/vehicle_preview_bottom_panel.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/vehicle_preview_bottom_panel.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/vehicle_preview_bottom_panel.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView.setRewardID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/vehicle_preview_bottom_panel.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView"
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.convertPurchaseToEventMode

- Kind: function
- Signature: (mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/resource_well_helpers.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.fillVehicleInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehInfo", 
      "vehicle", 
      "separateIGRTag", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/vehicle_helper.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.showResourcesLoadingWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewardID", 
      "stopRequesterInDestroy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "resource_well/scripts/client/resource_well/gui/shared/event_dispatcher.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.viewvalues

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

- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.IResourceWellController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.PurchaseMode — INHERITS → enum.Enum (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.VehiclePreviewBottomPanelWellMeta — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel._makeInjectView (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel.setRewardID (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.VehiclePreviewBottomPanel — INHERITS → gui.Scaleform.daapi.view.meta.VehiclePreviewBottomPanelWellMeta.VehiclePreviewBottomPanelWellMeta (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewFlags — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewFlags.getViewType (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl._finalize (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl._getPopOverLayer (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl._onLoading (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.createContextMenu (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.createContextMenuContent (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.createPopOver (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.createPopOverContent (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.createToolTip (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.createToolTipContent (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings.clear (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings.flags (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings.layoutID (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings.model (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings.proxy (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings.sharedLayoutID (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel._initialize (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.getEventMode (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.getIsVisible (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.getRegularRewardsCount (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.getTopRewardsCount (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.getVehicleInfoType (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.setEventMode (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.setIsVisible (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.setRegularRewardsCount (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.setTopRewardsCount (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel.vehicleInfo (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel.WellPanelModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView._BottomPanelView__onNumberRequesterUpdated (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView._BottomPanelView__showResourcesLoading (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView._BottomPanelView__updateModel (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView._getEvents (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView._onLoaded (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView — DECLARES_METHOD → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView.setRewardID (Runtime class dictionary)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView — DECLARES_PROPERTY → resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView.viewModel (Runtime property descriptor)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel._BottomPanelView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- resource_well.gui.Scaleform.daapi.view.lobby.vehicle_preview.info.vehicle_preview_bottom_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:59Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 81 relationships.
