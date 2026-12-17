# resource_well.notification.listeners runtime API

- Module: resource_well.notification.listeners
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:02Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### resource_well.notification.listeners

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "IResourceWellController", 
    "NotificationPriorityLevel", 
    "Optional", 
    "PurchaseMode", 
    "R", 
    "ResourceWellListener", 
    "ResourceWellStartDecorator", 
    "SM_TYPE", 
    "SystemMessages", 
    "_NotificationListener", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "isFinishNotificationShown", 
    "isStartNotificationShown", 
    "logging", 
    "setFinishNotificationShown", 
    "setStartNotificationShown", 
    "text_styles"
  ]
}

### resource_well.notification.listeners.IResourceWellController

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

### resource_well.notification.listeners.IResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

### resource_well.notification.listeners.IResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.IResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.IResourceWellController", 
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

### resource_well.notification.listeners.NotificationPriorityLevel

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

### resource_well.notification.listeners.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.NotificationPriorityLevel", 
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

### resource_well.notification.listeners.PurchaseMode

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

### resource_well.notification.listeners.ResourceWellListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ResourceWellListener__RESOURCE_WELL_MESSAGES", 
    "_ResourceWellListener__START_ENTITY_ID", 
    "_ResourceWellListener__checkPause", 
    "_ResourceWellListener__getSingleVehicleText", 
    "_ResourceWellListener__getTwoVehiclesText", 
    "_ResourceWellListener__onEventStateUpdated", 
    "_ResourceWellListener__pushEnabled", 
    "_ResourceWellListener__pushFinished", 
    "_ResourceWellListener__pushPaused", 
    "_ResourceWellListener__pushStarted", 
    "_ResourceWellListener__resourceWell", 
    "_ResourceWellListener__tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__checkPause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__getSingleVehicleText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__getTwoVehiclesText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__onEventStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.ResourceWellListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.ResourceWellListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.ResourceWellStartDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ResourceWellStartDecorator__makeEntity", 
    "_ResourceWellStartDecorator__makeSettings", 
    "getType"
  ], 
  "bases": [
    "resource_well.notification.decorators.ResourceWellLockButtonDecorator"
  ]
}

### resource_well.notification.listeners.ResourceWellStartDecorator._ResourceWellStartDecorator__makeEntity

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.ResourceWellStartDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/decorators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.ResourceWellStartDecorator._ResourceWellStartDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.ResourceWellStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/decorators.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.ResourceWellStartDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners.ResourceWellStartDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/decorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners._NotificationListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.notification.listeners._NotificationListener.request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners._NotificationListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners._NotificationListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners._NotificationListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners._NotificationListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.listeners._NotificationListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners._logger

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

### resource_well.notification.listeners.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.isFinishNotificationShown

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
    "filename": "resource_well/scripts/client/resource_well/gui/feature/resource_well_helpers.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.isStartNotificationShown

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
    "filename": "resource_well/scripts/client/resource_well/gui/feature/resource_well_helpers.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.setFinishNotificationShown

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
    "filename": "resource_well/scripts/client/resource_well/gui/feature/resource_well_helpers.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.listeners.setStartNotificationShown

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
    "filename": "resource_well/scripts/client/resource_well/gui/feature/resource_well_helpers.py", 
    "first_line": 159, 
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

- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_METHOD → resource_well.notification.listeners.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController — DECLARES_PROPERTY → resource_well.notification.listeners.IResourceWellController.config (Runtime property descriptor)
- resource_well.notification.listeners.IResourceWellController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.notification.listeners.NotificationPriorityLevel — DECLARES_METHOD → resource_well.notification.listeners.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- resource_well.notification.listeners.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.notification.listeners.PurchaseMode — INHERITS → enum.Enum (Runtime class __bases__)
- resource_well.notification.listeners.ResourceWellListener — DECLARES_METHOD → resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__checkPause (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener — DECLARES_METHOD → resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__getSingleVehicleText (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener — DECLARES_METHOD → resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__getTwoVehiclesText (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener — DECLARES_METHOD → resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__onEventStateUpdated (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener — DECLARES_METHOD → resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushEnabled (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener — DECLARES_METHOD → resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushFinished (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener — DECLARES_METHOD → resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushPaused (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener — DECLARES_METHOD → resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushStarted (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener — DECLARES_METHOD → resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__tryNotify (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener — DECLARES_METHOD → resource_well.notification.listeners.ResourceWellListener.start (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener — DECLARES_METHOD → resource_well.notification.listeners.ResourceWellListener.stop (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- resource_well.notification.listeners.ResourceWellStartDecorator — DECLARES_METHOD → resource_well.notification.listeners.ResourceWellStartDecorator._ResourceWellStartDecorator__makeEntity (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellStartDecorator — DECLARES_METHOD → resource_well.notification.listeners.ResourceWellStartDecorator._ResourceWellStartDecorator__makeSettings (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellStartDecorator — DECLARES_METHOD → resource_well.notification.listeners.ResourceWellStartDecorator.getType (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellStartDecorator — INHERITS → resource_well.notification.decorators.ResourceWellLockButtonDecorator (Runtime class __bases__)
- resource_well.notification.listeners._NotificationListener — DECLARES_METHOD → resource_well.notification.listeners._NotificationListener.request (Runtime class dictionary)
- resource_well.notification.listeners._NotificationListener — DECLARES_METHOD → resource_well.notification.listeners._NotificationListener.start (Runtime class dictionary)
- resource_well.notification.listeners._NotificationListener — DECLARES_METHOD → resource_well.notification.listeners._NotificationListener.stop (Runtime class dictionary)
- resource_well.notification.listeners._NotificationListener — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.notification.listeners — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- resource_well.notification.listeners — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- resource_well.notification.listeners — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- resource_well.notification.listeners — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- resource_well.notification.listeners — IMPORTS → helpers.dependency (Runtime module namespace reference)
- resource_well.notification.listeners — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:02Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 58 relationships.
