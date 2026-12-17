# gui.game_control.extension_stubs.resource_well_controller runtime API

- Module: gui.game_control.extension_stubs.resource_well_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:30Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### gui.game_control.extension_stubs.resource_well_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Dict", 
    "Event", 
    "EventManager", 
    "IResourceWellController", 
    "List", 
    "Optional", 
    "ResourceWellController", 
    "Set", 
    "TYPE_CHECKING", 
    "_RESOURCE_WELL_CONFIG_STUB", 
    "_ResourceWellConfig", 
    "absolute_import", 
    "namedtuple"
  ]
}

### gui.game_control.extension_stubs.resource_well_controller.Dict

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
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### gui.game_control.extension_stubs.resource_well_controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.game_control.extension_stubs.resource_well_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.extension_stubs.resource_well_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.EventManager"
}

### gui.game_control.extension_stubs.resource_well_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController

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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController", 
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

### gui.game_control.extension_stubs.resource_well_controller.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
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
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.resource_well.IResourceWellController"
  ]
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/resource_well_controller.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.resource_well_controller.Set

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

### gui.game_control.extension_stubs.resource_well_controller.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.game_control.extension_stubs.resource_well_controller._RESOURCE_WELL_CONFIG_STUB

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "isEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "season", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "finishTime", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "remindTime", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "rewards", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "startTime", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "infoPageUrl", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ResourceWellConfig(isEnabled, season, finishTime, remindTime, rewards, startTime, infoPageUrl)

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "finishTime", 
    "infoPageUrl", 
    "isEnabled", 
    "remindTime", 
    "rewards", 
    "season", 
    "startTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig", 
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

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ResourceWellConfig object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig", 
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

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ResourceWellConfig object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig", 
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

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.finishTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.infoPageUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.remindTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.season

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.startTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

### gui.game_control.extension_stubs.resource_well_controller.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.extension_stubs.resource_well_controller.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.EventManager — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.EventManager — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.EventManager — DECLARES_PROPERTY → gui.game_control.extension_stubs.resource_well_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.Event — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.Event.clear (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getBalance (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardLimit (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardSequence (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isActive (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isEnabled (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isFinished (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isNotStarted (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isPaused (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardReceived (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardsOver (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isStarted (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — DECLARES_PROPERTY → gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.config (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.fini (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getAvailableRewards (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getBalance (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getCurrentPoints (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getCurrentRewardID (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getPurchaseMode (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardLeftCount (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardLimit (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardSequence (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardStyleID (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardVehicle (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isActive (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isEnabled (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isFinished (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isForbiddenAccount (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isNotStarted (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isPaused (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardReceived (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardVehicle (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardsOver (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isStarted (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.startNumberRequesters (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.stopNumberRequesters (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — DECLARES_PROPERTY → gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.config (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController — INHERITS → skeletons.gui.resource_well.IResourceWellController (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig._asdict (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig._make (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig — DECLARES_METHOD → gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig._replace (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig — DECLARES_PROPERTY → gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.finishTime (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig — DECLARES_PROPERTY → gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.infoPageUrl (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig — DECLARES_PROPERTY → gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.isEnabled (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig — DECLARES_PROPERTY → gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.remindTime (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig — DECLARES_PROPERTY → gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.rewards (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig — DECLARES_PROPERTY → gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.season (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig — DECLARES_PROPERTY → gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.startTime (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller — EXPOSES_RUNTIME_INSTANCE → gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:30Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 83 relationships.
