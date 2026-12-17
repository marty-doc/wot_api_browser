# resource_well.messenger.formatters.service_channel runtime API

- Module: resource_well.messenger.formatters.service_channel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:01Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### resource_well.messenger.formatters.service_channel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "IResourceWellController", 
    "MessageData", 
    "PurchaseMode", 
    "R", 
    "ResourceWellLockButtonDecorator", 
    "ResourceWellNoVehiclesFormatter", 
    "ResourceWellRewardFormatter", 
    "TimeFormatter", 
    "WaitItemsSyncFormatter", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_settings", 
    "text_styles", 
    "time_utils"
  ]
}

### resource_well.messenger.formatters.service_channel.IResourceWellController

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

### resource_well.messenger.formatters.service_channel.IResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

### resource_well.messenger.formatters.service_channel.IResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.IResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController", 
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

### resource_well.messenger.formatters.service_channel.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### resource_well.messenger.formatters.service_channel.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.MessageData", 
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

### resource_well.messenger.formatters.service_channel.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.MessageData", 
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

### resource_well.messenger.formatters.service_channel.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.MessageData", 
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

### resource_well.messenger.formatters.service_channel.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.messenger.formatters.service_channel.MessageData"
}

### resource_well.messenger.formatters.service_channel.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.messenger.formatters.service_channel.MessageData"
}

### resource_well.messenger.formatters.service_channel.PurchaseMode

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

### resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ResourceWellLockButtonDecorator__resourceWell", 
    "_ResourceWellLockButtonDecorator__update", 
    "_ResourceWellLockButtonDecorator__updateEntityButtons", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator._ResourceWellLockButtonDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/decorators.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator._ResourceWellLockButtonDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/decorators.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "resource_well/scripts/client/resource_well/notification/decorators.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/decorators.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ResourceWellNoVehiclesFormatter__BUTTON_TEMPLATE", 
    "_ResourceWellNoVehiclesFormatter__R_MESSAGES", 
    "_ResourceWellNoVehiclesFormatter__TEMPLATE", 
    "_ResourceWellNoVehiclesFormatter__resourceWell", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

### resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ResourceWellRewardFormatter__R_MESSAGES", 
    "_ResourceWellRewardFormatter__TEMPLATE", 
    "_ResourceWellRewardFormatter__getAdditionalMessage", 
    "_ResourceWellRewardFormatter__getMainMessage", 
    "_ResourceWellRewardFormatter__resourceWell", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

### resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getAdditionalMessage

- Kind: method
- Signature: (self, rewardID, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rewardID", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/messenger/formatters/service_channel.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getMainMessage

- Kind: method
- Signature: (self, rewardID, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rewardID", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/messenger/formatters/service_channel.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.messenger.formatters.service_channel.TimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.messenger.formatters.service_channel.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_WaitItemsSyncFormatter__onSyncCompleted", 
    "_WaitItemsSyncFormatter__registerHandler", 
    "_WaitItemsSyncFormatter__unregisterHandler", 
    "_itemsCache", 
    "_waitForSyncItems", 
    "isAsync"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 646, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._waitForSyncItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.messenger.formatters.service_channel.adisp_process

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController — DECLARES_PROPERTY → resource_well.messenger.formatters.service_channel.IResourceWellController.config (Runtime property descriptor)
- resource_well.messenger.formatters.service_channel.IResourceWellController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → resource_well.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)
- resource_well.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → resource_well.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- resource_well.messenger.formatters.service_channel.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel.PurchaseMode — INHERITS → enum.Enum (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator._ResourceWellLockButtonDecorator__update (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator._ResourceWellLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator._make (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator.clear (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter.format (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getAdditionalMessage (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getMainMessage (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter.format (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._waitForSyncItems (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter — DECLARES_METHOD → resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter.isAsync (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- resource_well.messenger.formatters.service_channel — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- resource_well.messenger.formatters.service_channel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- resource_well.messenger.formatters.service_channel — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:01Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 70 relationships.
