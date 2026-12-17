# one_time_gift.notification.listeners runtime API

- Module: one_time_gift.notification.listeners
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:32Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### one_time_gift.notification.listeners

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseReminderListener", 
    "IItemsCache", 
    "IOneTimeGiftController", 
    "NOTIFICATION_TYPE", 
    "NotificationData", 
    "NotificationPriorityLevel", 
    "OTG_REWARD_AVAILABLE_NOTIFICATION", 
    "RewardAvailableDecorator", 
    "RewardAvailableListener", 
    "SENIORITY_AWARDS_RECEIVED_TOKEN", 
    "absolute_import", 
    "areNotificationsLockedByOTG", 
    "dependency", 
    "getCache", 
    "time_utils", 
    "uuid"
  ]
}

### one_time_gift.notification.listeners.BaseReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_cmpNotifications", 
    "_createDecorator", 
    "_createNotificationData", 
    "_getNotificationId", 
    "_getNotificationType", 
    "_notify", 
    "_notifyOrRemove", 
    "_removeNotification"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### one_time_gift.notification.listeners.BaseReminderListener._cmpNotifications

- Kind: method
- Signature: (self, new, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "new", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.BaseReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.BaseReminderListener._createNotificationData

- Kind: method
- Signature: (self, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### one_time_gift.notification.listeners.BaseReminderListener._getNotificationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.BaseReminderListener._getNotificationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.BaseReminderListener._notify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStateChanged"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### one_time_gift.notification.listeners.BaseReminderListener._notifyOrRemove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isAdding", 
      "isStateChanged"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### one_time_gift.notification.listeners.BaseReminderListener._removeNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IItemsCache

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

### one_time_gift.notification.listeners.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.IItemsCache"
}

### one_time_gift.notification.listeners.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IItemsCache", 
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

### one_time_gift.notification.listeners.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IItemsCache", 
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

### one_time_gift.notification.listeners.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.IItemsCache"
}

### one_time_gift.notification.listeners.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IItemsCache", 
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

### one_time_gift.notification.listeners.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IItemsCache", 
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

### one_time_gift.notification.listeners.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.IItemsCache"
}

### one_time_gift.notification.listeners.IOneTimeGiftController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "canReceiveBaseOTGRewards", 
    "canReceiveWDRRewards", 
    "enterOTGStateMachine", 
    "getAvailabilityError", 
    "getBranchById", 
    "getBranchesSortedForNation", 
    "getConfig", 
    "getEndTime", 
    "getHoStartTime", 
    "getNotificationReminderTimerStart", 
    "getNotificationTriggerStart", 
    "getRemindBattlesAmount", 
    "getStartTime", 
    "getWDRShopCoins", 
    "introShown", 
    "isActive", 
    "isAdditionalRewardReceived", 
    "isBattlesReminderPending", 
    "isBranchListPurchased", 
    "isCollectorsCompensationReceived", 
    "isEnabled", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isFullListBranchReceived", 
    "isLoginPopupHandled", 
    "isNewbieBranchReceived", 
    "isPlayerNewbie", 
    "isSimplifiedOtg", 
    "isWDRBranchCompensationReceived", 
    "isWDRBranchReceived", 
    "onBattleResultsCountIncrease", 
    "onEntryPointClicked", 
    "onEntryPointUpdated", 
    "onPlayerOTGStatusChanged", 
    "onRewardNotificationUpdate", 
    "onSettingsChanged", 
    "onShowInfoClicked", 
    "onViewError"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### one_time_gift.notification.listeners.IOneTimeGiftController.canReceiveBaseOTGRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

### one_time_gift.notification.listeners.IOneTimeGiftController.canReceiveWDRRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

### one_time_gift.notification.listeners.IOneTimeGiftController.enterOTGStateMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.getAvailabilityError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.getBranchById

- Kind: method
- Signature: (self, branchId, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branchId", 
      "fromList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.getBranchesSortedForNation

- Kind: method
- Signature: (self, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.getHoStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.getNotificationReminderTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.getNotificationTriggerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.getRemindBattlesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.getWDRShopCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.introShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

### one_time_gift.notification.listeners.IOneTimeGiftController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.isAdditionalRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.isBattlesReminderPending

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

### one_time_gift.notification.listeners.IOneTimeGiftController.isBranchListPurchased

- Kind: method
- Signature: (self, branchListType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branchListType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.isCollectorsCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

### one_time_gift.notification.listeners.IOneTimeGiftController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

### one_time_gift.notification.listeners.IOneTimeGiftController.isFullListBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.isLoginPopupHandled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

### one_time_gift.notification.listeners.IOneTimeGiftController.isNewbieBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.isPlayerNewbie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.isSimplifiedOtg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.isWDRBranchCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.isWDRBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.onEntryPointClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.onShowInfoClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.IOneTimeGiftController.onViewError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.NOTIFICATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "LOOTBOX_SYSTEM_START", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.notification.listeners.NotificationData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

NotificationData(entityID, savedData, priorityLevel, entity)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entity", 
    "entityID", 
    "priorityLevel", 
    "savedData"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### one_time_gift.notification.listeners.NotificationData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.NotificationData", 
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

### one_time_gift.notification.listeners.NotificationData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new NotificationData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.NotificationData", 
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

### one_time_gift.notification.listeners.NotificationData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new NotificationData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.NotificationData", 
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

### one_time_gift.notification.listeners.NotificationData.entity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.NotificationData"
}

### one_time_gift.notification.listeners.NotificationData.entityID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.NotificationData"
}

### one_time_gift.notification.listeners.NotificationData.priorityLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.NotificationData"
}

### one_time_gift.notification.listeners.NotificationData.savedData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.NotificationData"
}

### one_time_gift.notification.listeners.NotificationPriorityLevel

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

### one_time_gift.notification.listeners.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.NotificationPriorityLevel", 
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

### one_time_gift.notification.listeners.OTG_REWARD_AVAILABLE_NOTIFICATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift.notification.listeners.RewardAvailableDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LIFETIME_IN_MS", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### one_time_gift.notification.listeners.RewardAvailableDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.RewardAvailableDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/decorators.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.RewardAvailableDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/decorators.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.RewardAvailableDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableDecorator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/decorators.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.RewardAvailableListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_RewardAvailableListener__ENTITY_ID", 
    "_RewardAvailableListener__hasNotification", 
    "_RewardAvailableListener__isLoginPopup", 
    "_RewardAvailableListener__isLoginPopupBlocked", 
    "_RewardAvailableListener__isPopUpNotification", 
    "_RewardAvailableListener__isSeniorityAwardsStageCompleted", 
    "_RewardAvailableListener__itemsCache", 
    "_RewardAvailableListener__notifyAsPopup", 
    "_RewardAvailableListener__oneTimeGiftController", 
    "_RewardAvailableListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__hasNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isLoginPopup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isLoginPopupBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isPopUpNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isSeniorityAwardsStageCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__notifyAsPopup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__tryNotify

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.notification.listeners.RewardAvailableListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.RewardAvailableListener._createNotificationData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "priority"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "low"
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### one_time_gift.notification.listeners.RewardAvailableListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.RewardAvailableListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.listeners.SENIORITY_AWARDS_RECEIVED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### one_time_gift.notification.listeners.areNotificationsLockedByOTG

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

### one_time_gift.notification.listeners.getCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/cache.py", 
    "first_line": 5, 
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

- one_time_gift.notification.listeners.BaseReminderListener — DECLARES_METHOD → one_time_gift.notification.listeners.BaseReminderListener._cmpNotifications (Runtime class dictionary)
- one_time_gift.notification.listeners.BaseReminderListener — DECLARES_METHOD → one_time_gift.notification.listeners.BaseReminderListener._createDecorator (Runtime class dictionary)
- one_time_gift.notification.listeners.BaseReminderListener — DECLARES_METHOD → one_time_gift.notification.listeners.BaseReminderListener._createNotificationData (Runtime class dictionary)
- one_time_gift.notification.listeners.BaseReminderListener — DECLARES_METHOD → one_time_gift.notification.listeners.BaseReminderListener._getNotificationId (Runtime class dictionary)
- one_time_gift.notification.listeners.BaseReminderListener — DECLARES_METHOD → one_time_gift.notification.listeners.BaseReminderListener._getNotificationType (Runtime class dictionary)
- one_time_gift.notification.listeners.BaseReminderListener — DECLARES_METHOD → one_time_gift.notification.listeners.BaseReminderListener._notify (Runtime class dictionary)
- one_time_gift.notification.listeners.BaseReminderListener — DECLARES_METHOD → one_time_gift.notification.listeners.BaseReminderListener._notifyOrRemove (Runtime class dictionary)
- one_time_gift.notification.listeners.BaseReminderListener — DECLARES_METHOD → one_time_gift.notification.listeners.BaseReminderListener._removeNotification (Runtime class dictionary)
- one_time_gift.notification.listeners.BaseReminderListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- one_time_gift.notification.listeners.IItemsCache — DECLARES_METHOD → one_time_gift.notification.listeners.IItemsCache.fini (Runtime class dictionary)
- one_time_gift.notification.listeners.IItemsCache — DECLARES_METHOD → one_time_gift.notification.listeners.IItemsCache.init (Runtime class dictionary)
- one_time_gift.notification.listeners.IItemsCache — DECLARES_METHOD → one_time_gift.notification.listeners.IItemsCache.onDisconnected (Runtime class dictionary)
- one_time_gift.notification.listeners.IItemsCache — DECLARES_METHOD → one_time_gift.notification.listeners.IItemsCache.update (Runtime class dictionary)
- one_time_gift.notification.listeners.IItemsCache — DECLARES_PROPERTY → one_time_gift.notification.listeners.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- one_time_gift.notification.listeners.IItemsCache — DECLARES_PROPERTY → one_time_gift.notification.listeners.IItemsCache.items (Runtime property descriptor)
- one_time_gift.notification.listeners.IItemsCache — DECLARES_PROPERTY → one_time_gift.notification.listeners.IItemsCache.waitForSync (Runtime property descriptor)
- one_time_gift.notification.listeners.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.notification.listeners.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.notification.listeners.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.notification.listeners.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.notification.listeners.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.notification.listeners.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.notification.listeners.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.notification.listeners.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.notification.listeners.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.notification.listeners.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.notification.listeners.IOneTimeGiftController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.notification.listeners.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.notification.listeners.NotificationData — DECLARES_METHOD → one_time_gift.notification.listeners.NotificationData._asdict (Runtime class dictionary)
- one_time_gift.notification.listeners.NotificationData — DECLARES_METHOD → one_time_gift.notification.listeners.NotificationData._make (Runtime class dictionary)
- one_time_gift.notification.listeners.NotificationData — DECLARES_METHOD → one_time_gift.notification.listeners.NotificationData._replace (Runtime class dictionary)
- one_time_gift.notification.listeners.NotificationData — DECLARES_PROPERTY → one_time_gift.notification.listeners.NotificationData.entity (Runtime property descriptor)
- one_time_gift.notification.listeners.NotificationData — DECLARES_PROPERTY → one_time_gift.notification.listeners.NotificationData.entityID (Runtime property descriptor)
- one_time_gift.notification.listeners.NotificationData — DECLARES_PROPERTY → one_time_gift.notification.listeners.NotificationData.priorityLevel (Runtime property descriptor)
- one_time_gift.notification.listeners.NotificationData — DECLARES_PROPERTY → one_time_gift.notification.listeners.NotificationData.savedData (Runtime property descriptor)
- one_time_gift.notification.listeners.NotificationData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- one_time_gift.notification.listeners.NotificationPriorityLevel — DECLARES_METHOD → one_time_gift.notification.listeners.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- one_time_gift.notification.listeners.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.notification.listeners.RewardAvailableDecorator — DECLARES_METHOD → one_time_gift.notification.listeners.RewardAvailableDecorator.getGroup (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableDecorator — DECLARES_METHOD → one_time_gift.notification.listeners.RewardAvailableDecorator.getSavedData (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableDecorator — DECLARES_METHOD → one_time_gift.notification.listeners.RewardAvailableDecorator.getType (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableDecorator — DECLARES_METHOD → one_time_gift.notification.listeners.RewardAvailableDecorator.isPinned (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- one_time_gift.notification.listeners.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__hasNotification (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isLoginPopup (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isLoginPopupBlocked (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isPopUpNotification (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isSeniorityAwardsStageCompleted (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__notifyAsPopup (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__tryNotify (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.listeners.RewardAvailableListener._createDecorator (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.listeners.RewardAvailableListener._createNotificationData (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.listeners.RewardAvailableListener.start (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.listeners.RewardAvailableListener.stop (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- one_time_gift.notification.listeners — IMPORTS → helpers.dependency (Runtime module namespace reference)
- one_time_gift.notification.listeners — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- one_time_gift.notification.listeners — IMPORTS → uuid (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:32Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 82 relationships.
