# resource_well.gui.game_control runtime API

- Module: resource_well.gui.game_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:49Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### resource_well.gui.game_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IResourceWellController", 
    "ResourceWellController", 
    "absolute_import", 
    "award_controller_handlers", 
    "registerGameControllers", 
    "registerResourceWellController", 
    "resource_well_controller"
  ]
}

### resource_well.gui.game_control.IResourceWellController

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

### resource_well.gui.game_control.IResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

### resource_well.gui.game_control.IResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.IResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.IResourceWellController", 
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

### resource_well.gui.game_control.ResourceWellController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "_ResourceWellController__clear", 
    "_ResourceWellController__clearNumberRequesters", 
    "_ResourceWellController__createConfig", 
    "_ResourceWellController__getInitialRemainingValues", 
    "_ResourceWellController__getRegularRewardLeftCount", 
    "_ResourceWellController__getSerialRewardLeftCount", 
    "_ResourceWellController__getTimeLeft", 
    "_ResourceWellController__initNumberRequesters", 
    "_ResourceWellController__itemsCache", 
    "_ResourceWellController__lobbyContext", 
    "_ResourceWellController__onClientUpdated", 
    "_ResourceWellController__onEventStateChange", 
    "_ResourceWellController__onEventUpdated", 
    "_ResourceWellController__onInventoryUpdated", 
    "_ResourceWellController__onRequesterUpdated", 
    "_ResourceWellController__onServerSettingsChanged", 
    "_ResourceWellController__onTokensUpdated", 
    "_ResourceWellController__setNumberInitialValues", 
    "_ResourceWellController__stop", 
    "_ResourceWellController__validateNumberRequesters", 
    "_getCallbacks", 
    "_getEvents", 
    "config", 
    "fini", 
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
    "init", 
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
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.resource_well.IResourceWellController", 
    "helpers.events_handler.EventsHandler"
  ]
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__clearNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__createConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__getInitialRemainingValues

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__getRegularRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__getSerialRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__initNumberRequesters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withStart"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__onEventStateChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__onEventUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__onInventoryUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__onRequesterUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__onTokensUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__setNumberInitialValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__validateNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

### resource_well.gui.game_control.ResourceWellController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.ResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.registerGameControllers

- Kind: function
- Signature: (controllersList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "controllersList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.registerResourceWellController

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
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/__init__.py", 
    "first_line": 8, 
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

- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController — DECLARES_PROPERTY → resource_well.gui.game_control.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.game_control.IResourceWellController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__clear (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__clearNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__createConfig (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__getInitialRemainingValues (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__getRegularRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__getSerialRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__getTimeLeft (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__initNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__onClientUpdated (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__onEventStateChange (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__onEventUpdated (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__onInventoryUpdated (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__onRequesterUpdated (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__onServerSettingsChanged (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__onTokensUpdated (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__setNumberInitialValues (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__stop (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._ResourceWellController__validateNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._getCallbacks (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController._getEvents (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.fini (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.init (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.onAvatarBecomePlayer (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.onDisconnected (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.onLobbyInited (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.ResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController — DECLARES_PROPERTY → resource_well.gui.game_control.ResourceWellController.config (Runtime property descriptor)
- resource_well.gui.game_control.ResourceWellController — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- resource_well.gui.game_control.ResourceWellController — INHERITS → skeletons.gui.resource_well.IResourceWellController (Runtime class __bases__)
- resource_well.gui.game_control — IMPORTS → resource_well.gui.game_control.award_controller_handlers (Runtime module namespace reference)
- resource_well.gui.game_control — IMPORTS → resource_well.gui.game_control.resource_well_controller (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:49Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 86 relationships.
