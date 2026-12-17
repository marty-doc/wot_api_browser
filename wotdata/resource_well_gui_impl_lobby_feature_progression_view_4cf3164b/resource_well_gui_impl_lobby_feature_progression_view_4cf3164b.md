# resource_well.gui.impl.lobby.feature.progression_view runtime API

- Module: resource_well.gui.impl.lobby.feature.progression_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:56Z
- Symbols: 161
- Resources: 0

## Runtime symbols

### resource_well.gui.impl.lobby.feature.progression_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "IResourceWellController", 
    "PERSONAL_NUMBER_STYLE_TABS", 
    "ProgressTooltip", 
    "ProgressionState", 
    "ProgressionView", 
    "ProgressionViewModel", 
    "ProgressionWindow", 
    "PurchaseMode", 
    "R", 
    "RESOURCE_WELL_SOUND_SPACE", 
    "ResourceWellTakeBackProcessor", 
    "RewardModel", 
    "RewardState", 
    "SerialNumberTooltip", 
    "SimpleNotifier", 
    "TabID", 
    "VEHPREVIEW_CONSTANTS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "_FULL_PROGRESS", 
    "absolute_import", 
    "adisp_process", 
    "args2params", 
    "dependency", 
    "fillVehicleInfo", 
    "getLobbyStateMachine", 
    "getRewardStyle", 
    "getSerialNumber", 
    "isEventEndingsSoon", 
    "replaceNoneKwargsModel", 
    "round", 
    "showHangar", 
    "showMainWindow", 
    "showResourceWellVehiclePreview", 
    "showResourcesLoadingWindow", 
    "time_utils", 
    "typing"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController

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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip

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
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip._onLoading

- Kind: method
- Signature: (self, progress, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/tooltips/progress_tooltip.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip"
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "FORBIDDEN", 
    "NOPROGRESS", 
    "NOVEHICLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ProgressionView__contributeResources", 
    "_ProgressionView__extractResources", 
    "_ProgressionView__fillEventInfo", 
    "_ProgressionView__fillProgression", 
    "_ProgressionView__fillRewards", 
    "_ProgressionView__fillSelectReward", 
    "_ProgressionView__getCurrentRewardID", 
    "_ProgressionView__getProgressionState", 
    "_ProgressionView__getReminderTimeLeft", 
    "_ProgressionView__getRewardModel", 
    "_ProgressionView__getRewardState", 
    "_ProgressionView__goBack", 
    "_ProgressionView__onEventUpdated", 
    "_ProgressionView__onNumberRequesterUpdated", 
    "_ProgressionView__onResourcesReturn", 
    "_ProgressionView__onSettingsChanged", 
    "_ProgressionView__previewCallback", 
    "_ProgressionView__resourceWell", 
    "_ProgressionView__selectReward", 
    "_ProgressionView__showHangar", 
    "_ProgressionView__showPreview", 
    "_ProgressionView__updateEventTime", 
    "_ProgressionView__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__contributeResources

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__extractResources

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillEventInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillProgression

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillRewards

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillSelectReward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getReminderTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getRewardModel

- Kind: method
- Signature: (self, rewardID, reward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rewardID", 
      "reward"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getRewardState

- Kind: method
- Signature: (self, rewardID, rewardVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rewardID", 
      "rewardVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onEventUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onNumberRequesterUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onResourcesReturn

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__previewCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__selectReward

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__showHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__showPreview

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__updateEventTime

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_initialize", 
    "getCurrentRewardId", 
    "getEndDate", 
    "getEventMode", 
    "getIsEventEndingSoon", 
    "getProgression", 
    "getProgressionState", 
    "getRewards", 
    "getRewardsType", 
    "getShowBlur", 
    "getTimeLeft", 
    "onAboutClick", 
    "onClose", 
    "onHangarShow", 
    "onPreview", 
    "onResourcesContribute", 
    "onResourcesReturn", 
    "onRewardSelected", 
    "setCurrentRewardId", 
    "setEndDate", 
    "setEventMode", 
    "setIsEventEndingSoon", 
    "setProgression", 
    "setProgressionState", 
    "setRewards", 
    "setShowBlur", 
    "setTimeLeft"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getCurrentRewardId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getEventMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getIsEventEndingSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getShowBlur

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setCurrentRewardId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setEventMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setIsEventEndingSoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setProgression

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setProgressionState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setShowBlur

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setTimeLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/progression_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.PurchaseMode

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

### resource_well.gui.impl.lobby.feature.progression_view.RESOURCE_WELL_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ResourceWellTakeBackProcessor__resourceWell", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor", 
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
    "filename": "resource_well/scripts/client/resource_well/gui/feature/processors.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/processors.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/processors.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getHasStyle", 
    "getPersonalNumber", 
    "getRewardId", 
    "getState", 
    "getVehicleInfoType", 
    "getVehiclesLeftCount", 
    "getVehiclesLimit", 
    "setHasStyle", 
    "setPersonalNumber", 
    "setRewardId", 
    "setState", 
    "setVehiclesLeftCount", 
    "setVehiclesLimit", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/reward_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getHasStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/reward_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getPersonalNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/reward_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getRewardId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/reward_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/reward_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/reward_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getVehiclesLeftCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/reward_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getVehiclesLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/reward_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setHasStyle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/reward_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setPersonalNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/reward_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setRewardId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/reward_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/reward_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setVehiclesLeftCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/reward_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setVehiclesLimit

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/gen/view_models/views/lobby/reward_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

### resource_well.gui.impl.lobby.feature.progression_view.RewardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVE", 
    "ALREADY_IN_GARAGE", 
    "ALREADY_RECEIVED", 
    "COUNT_NOT_AVAILABLE", 
    "NOT_AVAILABLE", 
    "SOLD_OUT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.SerialNumberTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.TabID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BASE_VEHICLE", 
    "NONE", 
    "PERSONAL_NUMBER_VEHICLE", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.VEHPREVIEW_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.ViewFlags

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

### resource_well.gui.impl.lobby.feature.progression_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewFlags", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl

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

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewSettings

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

### resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewSettings", 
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

### resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewSettings"
}

### resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewSettings"
}

### resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewSettings"
}

### resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewSettings"
}

### resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewSettings"
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl", 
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
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl", 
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
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl"
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl"
}

### resource_well.gui.impl.lobby.feature.progression_view._FULL_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### resource_well.gui.impl.lobby.feature.progression_view.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.fillVehicleInfo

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

### resource_well.gui.impl.lobby.feature.progression_view.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.getRewardStyle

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

### resource_well.gui.impl.lobby.feature.progression_view.getSerialNumber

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

### resource_well.gui.impl.lobby.feature.progression_view.isEventEndingsSoon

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

### resource_well.gui.impl.lobby.feature.progression_view.replaceNoneKwargsModel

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
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "number", 
      "ndigits"
    ], 
    "code_flags": 8259, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/newround.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.showMainWindow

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

### resource_well.gui.impl.lobby.feature.progression_view.showResourceWellVehiclePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "vehicleCD", 
      "rewardID", 
      "style", 
      "previewStyle", 
      "topPanelData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "resource_well/scripts/client/resource_well/gui/shared/event_dispatcher.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.progression_view.showResourcesLoadingWindow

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip._onLoading (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip.viewModel (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionState — INHERITS → enum.Enum (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel._initialize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getCurrentRewardId (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getEndDate (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getEventMode (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getIsEventEndingSoon (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getProgression (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getProgressionState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getRewardsType (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getShowBlur (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getTimeLeft (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setCurrentRewardId (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setEndDate (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setEventMode (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setIsEventEndingSoon (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setProgression (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setProgressionState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setShowBlur (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setTimeLeft (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__contributeResources (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__extractResources (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillEventInfo (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillProgression (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillSelectReward (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getProgressionState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getReminderTimeLeft (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getRewardModel (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getRewardState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__goBack (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onEventUpdated (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onNumberRequesterUpdated (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onResourcesReturn (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onSettingsChanged (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__previewCallback (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__selectReward (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__showHangar (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__showPreview (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__updateEventTime (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__updateModel (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._finalize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._getEvents (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._onLoading (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView.createToolTipContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.progression_view.ProgressionView.viewModel (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.PurchaseMode — INHERITS → enum.Enum (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor._errorHandler (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor._request (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor._successHandler (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.RewardModel._initialize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getHasStyle (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getPersonalNumber (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getRewardId (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getVehicleInfoType (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getVehiclesLeftCount (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getVehiclesLimit (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setHasStyle (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setPersonalNumber (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setRewardId (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setVehiclesLeftCount (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setVehiclesLimit (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.progression_view.RewardModel.vehicleInfo (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.RewardState — INHERITS → enum.Enum (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.SerialNumberTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.SimpleNotifier — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.TabID — INHERITS → enum.IntEnum (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.VEHPREVIEW_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ViewFlags — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewFlags.getViewType (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._finalize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._onLoading (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createContextMenu (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createPopOver (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createToolTip (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ViewSettings — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.clear (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewSettings — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.flags (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.ViewSettings — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.layoutID (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.ViewSettings — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.model (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.ViewSettings — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.proxy (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.ViewSettings — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onClosed (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onMinimize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.cascade (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.center (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.move (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.area (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.windowModel (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- resource_well.gui.impl.lobby.feature.progression_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- resource_well.gui.impl.lobby.feature.progression_view — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- resource_well.gui.impl.lobby.feature.progression_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:56Z | runtime_introspection | Read-only REPL inventory: 161 symbols and 151 relationships.
