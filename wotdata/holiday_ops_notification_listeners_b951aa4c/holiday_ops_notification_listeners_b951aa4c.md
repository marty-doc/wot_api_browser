# holiday_ops.notification.listeners runtime API

- Module: holiday_ops.notification.listeners
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:40Z
- Symbols: 308
- Resources: 0

## Runtime symbols

### holiday_ops.notification.listeners

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "BaseReminderListener", 
    "BestFriendFields", 
    "BestFriendStatus", 
    "EVENT_BUS_SCOPE", 
    "EVENT_STATE", 
    "HOFriendResourceReminderDecorator", 
    "HOFriendResourceReminderListener", 
    "HOMarketplaceAvailableDecorator", 
    "HOMarketplaceAvailableListener", 
    "HONoFriendResourceReminderListener", 
    "HONoFriendsReminderDecorator", 
    "HOResourceReminderDecorator", 
    "HOResourceReminderListener", 
    "HOSackOwnerReminderDecorator", 
    "HOSackOwnerReminderListener", 
    "HOWidgetTopMenu", 
    "HolidayOps", 
    "HolidayOpsObserver", 
    "IEventsCache", 
    "IFriendServiceController", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "LootBoxConfigListener", 
    "MARKETPLACE_UNLOCK", 
    "NOTIFICATION_TYPE", 
    "NewYearLootBoxes", 
    "NotificationPriorityLevel", 
    "R", 
    "SackOwnerEvent", 
    "SystemMessages", 
    "_NotificationListener", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_eventBus", 
    "getAvgResourcesByCollecting", 
    "getHOResourceCollectingConfig", 
    "getHolidayOpsSetting", 
    "getLobbyStateMachine", 
    "isCollectingAvailable", 
    "isExtraCollectingAvailable", 
    "isSackOwnerPageVisited", 
    "reminderType", 
    "setHolidayOpsSetting", 
    "time_utils"
  ]
}

### holiday_ops.notification.listeners.BaseReminderListener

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

### holiday_ops.notification.listeners.BaseReminderListener._cmpNotifications

- Kind: method
- Signature: (self, new, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener", 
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

### holiday_ops.notification.listeners.BaseReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener", 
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

### holiday_ops.notification.listeners.BaseReminderListener._createNotificationData

- Kind: method
- Signature: (self, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener", 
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

### holiday_ops.notification.listeners.BaseReminderListener._getNotificationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener", 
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

### holiday_ops.notification.listeners.BaseReminderListener._getNotificationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener", 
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

### holiday_ops.notification.listeners.BaseReminderListener._notify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener", 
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

### holiday_ops.notification.listeners.BaseReminderListener._notifyOrRemove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener", 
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

### holiday_ops.notification.listeners.BaseReminderListener._removeNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener", 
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

### holiday_ops.notification.listeners.BestFriendFields

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "friendID", 
    "friendName", 
    "isExtra", 
    "resourceCount", 
    "state", 
    "viewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.notification.listeners.BestFriendStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "allCollected", 
    "error", 
    "friend", 
    "noFriends"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.notification.listeners.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.listeners.EVENT_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "ENABLED", 
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "SUSPENDED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.listeners.HOFriendResourceReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOFriendResourceReminderDecorator__makeEntity", 
    "_HOFriendResourceReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

### holiday_ops.notification.listeners.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeEntity

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOFriendResourceReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOFriendResourceReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOFriendResourceReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "MSG_ID", 
    "_HOFriendResourceReminderListener__friendController", 
    "_HOFriendResourceReminderListener__friendStateChanged", 
    "_HOFriendResourceReminderListener__hoController", 
    "_HOFriendResourceReminderListener__settingsCore", 
    "_HOFriendResourceReminderListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "createCtx", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### holiday_ops.notification.listeners.HOFriendResourceReminderListener._HOFriendResourceReminderListener__friendStateChanged

- Kind: method
- Signature: (self, isDefaultState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDefaultState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOFriendResourceReminderListener._HOFriendResourceReminderListener__tryNotify

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderListener", 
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

### holiday_ops.notification.listeners.HOFriendResourceReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOFriendResourceReminderListener._createNotificationData

- Kind: method
- Signature: (self, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### holiday_ops.notification.listeners.HOFriendResourceReminderListener.createCtx

- Kind: method
- Signature: (res)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "res"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOFriendResourceReminderListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOFriendResourceReminderListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOMarketplaceAvailableDecorator__makeEntity", 
    "_HOMarketplaceAvailableDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

### holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOMarketplaceAvailableListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MSG_ID", 
    "_HOMarketplaceAvailableListener__hoController", 
    "_HOMarketplaceAvailableListener__isMarketplaceAvailable", 
    "_HOMarketplaceAvailableListener__onTokensUpdated", 
    "_HOMarketplaceAvailableListener__tryNotify", 
    "_createDecorator", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### holiday_ops.notification.listeners.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__isMarketplaceAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__onTokensUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__tryNotify

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOMarketplaceAvailableListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOMarketplaceAvailableListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOMarketplaceAvailableListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "MSG_ID", 
    "_HONoFriendResourceReminderListener__friendController", 
    "_HONoFriendResourceReminderListener__hoController", 
    "_HONoFriendResourceReminderListener__onSwitchView", 
    "_HONoFriendResourceReminderListener__settingsCore", 
    "_HONoFriendResourceReminderListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "createCtx", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__onSwitchView

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendResourceReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__tryNotify

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendResourceReminderListener", 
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

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendResourceReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener._createNotificationData

- Kind: method
- Signature: (self, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendResourceReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener.createCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendResourceReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendResourceReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendResourceReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HONoFriendsReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HONoFriendsReminderDecorator__makeEntity", 
    "_HONoFriendsReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

### holiday_ops.notification.listeners.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeEntity

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendsReminderDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendsReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HONoFriendsReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendsReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HONoFriendsReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendsReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOResourceReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOResourceReminderDecorator__makeEntity", 
    "_HOResourceReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

### holiday_ops.notification.listeners.HOResourceReminderDecorator._HOResourceReminderDecorator__makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOResourceReminderDecorator._HOResourceReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOResourceReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOResourceReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOResourceReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "MSG_ID", 
    "_HOResourceReminderListener__friendController", 
    "_HOResourceReminderListener__hoController", 
    "_HOResourceReminderListener__settingsCore", 
    "_HOResourceReminderListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "createCtx", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### holiday_ops.notification.listeners.HOResourceReminderListener._HOResourceReminderListener__tryNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDefaultState"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOResourceReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOResourceReminderListener._createNotificationData

- Kind: method
- Signature: (self, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### holiday_ops.notification.listeners.HOResourceReminderListener.createCtx

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderListener", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOResourceReminderListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOResourceReminderListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOSackOwnerReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOSackOwnerReminderDecorator__makeEntity", 
    "_HOSackOwnerReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

### holiday_ops.notification.listeners.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOSackOwnerReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOSackOwnerReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOSackOwnerReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MSG_ID", 
    "_HOSackOwnerReminderListener__eventsCache", 
    "_HOSackOwnerReminderListener__hoController", 
    "_HOSackOwnerReminderListener__isSackOwnerAvailable", 
    "_HOSackOwnerReminderListener__tryNotify", 
    "_createDecorator", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### holiday_ops.notification.listeners.HOSackOwnerReminderListener._HOSackOwnerReminderListener__isSackOwnerAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOSackOwnerReminderListener._HOSackOwnerReminderListener__tryNotify

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOSackOwnerReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOSackOwnerReminderListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOSackOwnerReminderListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HOWidgetTopMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL_FRIEND_HANGAR", 
    "ALL_PLAYER_HANGAR", 
    "CHALLENGE", 
    "FRIENDS", 
    "FRIEND_CHALLENGE", 
    "FRIEND_GLADE", 
    "GIFT_MACHINE", 
    "GLADE", 
    "MARKETPLACE", 
    "REWARDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.listeners.HolidayOps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.listeners.HolidayOpsObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### holiday_ops.notification.listeners.HolidayOpsObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HolidayOpsObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/observers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HolidayOpsObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HolidayOpsObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/observers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HolidayOpsObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HolidayOpsObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/observers.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.HolidayOpsObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.HolidayOpsObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/observers.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.listeners.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

### holiday_ops.notification.listeners.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

### holiday_ops.notification.listeners.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

### holiday_ops.notification.listeners.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

### holiday_ops.notification.listeners.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

### holiday_ops.notification.listeners.IFriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.notification.listeners.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

### holiday_ops.notification.listeners.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.notification.listeners.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

### holiday_ops.notification.listeners.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

### holiday_ops.notification.listeners.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

### holiday_ops.notification.listeners.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

### holiday_ops.notification.listeners.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

### holiday_ops.notification.listeners.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

### holiday_ops.notification.listeners.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.notification.listeners.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialResourceID", 
      "receivedResourceID", 
      "initialValue", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

### holiday_ops.notification.listeners.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

### holiday_ops.notification.listeners.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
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

### holiday_ops.notification.listeners.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

### holiday_ops.notification.listeners.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

### holiday_ops.notification.listeners.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

### holiday_ops.notification.listeners.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

### holiday_ops.notification.listeners.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

### holiday_ops.notification.listeners.IItemsCache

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

### holiday_ops.notification.listeners.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IItemsCache"
}

### holiday_ops.notification.listeners.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IItemsCache", 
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

### holiday_ops.notification.listeners.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IItemsCache", 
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

### holiday_ops.notification.listeners.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IItemsCache"
}

### holiday_ops.notification.listeners.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IItemsCache", 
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

### holiday_ops.notification.listeners.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.IItemsCache", 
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

### holiday_ops.notification.listeners.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IItemsCache"
}

### holiday_ops.notification.listeners.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.listeners.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

### holiday_ops.notification.listeners.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

### holiday_ops.notification.listeners.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.listeners.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

### holiday_ops.notification.listeners.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

### holiday_ops.notification.listeners.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

### holiday_ops.notification.listeners.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

### holiday_ops.notification.listeners.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

### holiday_ops.notification.listeners.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.LootBoxConfigListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LootBoxConfigListener__itemsCache", 
    "_LootBoxConfigListener__lobbyContext", 
    "_LootBoxConfigListener__onServerSettingsChange", 
    "_LootBoxConfigListener__processSettings", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### holiday_ops.notification.listeners.LootBoxConfigListener._LootBoxConfigListener__onServerSettingsChange

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.LootBoxConfigListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.LootBoxConfigListener._LootBoxConfigListener__processSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.LootBoxConfigListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isNeedNotification"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.LootBoxConfigListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.LootBoxConfigListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.LootBoxConfigListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.LootBoxConfigListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/listeners.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.MARKETPLACE_UNLOCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.notification.listeners.NOTIFICATION_TYPE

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

### holiday_ops.notification.listeners.NewYearLootBoxes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "PREMIUM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.notification.listeners.NotificationPriorityLevel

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

### holiday_ops.notification.listeners.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners.NotificationPriorityLevel", 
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

### holiday_ops.notification.listeners.SackOwnerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "END_PURCHASE", 
    "SACK_OWNER_PAGE_VISITED", 
    "START_PURCHASE", 
    "TO_HANGAR"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### holiday_ops.notification.listeners._NotificationListener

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

### holiday_ops.notification.listeners._NotificationListener.request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners._NotificationListener", 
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

### holiday_ops.notification.listeners._NotificationListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners._NotificationListener", 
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

### holiday_ops.notification.listeners._NotificationListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.listeners._NotificationListener", 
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

### holiday_ops.notification.listeners.adisp_process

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

### holiday_ops.notification.listeners.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### holiday_ops.notification.listeners.getAvgResourcesByCollecting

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

### holiday_ops.notification.listeners.getHOResourceCollectingConfig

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

### holiday_ops.notification.listeners.getHolidayOpsSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/holiday_ops_helper.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.getLobbyStateMachine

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

### holiday_ops.notification.listeners.isCollectingAvailable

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

### holiday_ops.notification.listeners.isExtraCollectingAvailable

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

### holiday_ops.notification.listeners.isSackOwnerPageVisited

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
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.listeners.reminderType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FINDFRIENDS", 
    "FRIENDS", 
    "PERSONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.notification.listeners.setHolidayOpsSetting

- Kind: function
- Signature: (settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingName", 
      "settingValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/holiday_ops_helper.py", 
    "first_line": 290, 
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

- holiday_ops.notification.listeners.BaseReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.BaseReminderListener._cmpNotifications (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.BaseReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.BaseReminderListener._createNotificationData (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.BaseReminderListener._getNotificationId (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.BaseReminderListener._getNotificationType (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.BaseReminderListener._notify (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.BaseReminderListener._notifyOrRemove (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.BaseReminderListener._removeNotification (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- holiday_ops.notification.listeners.BestFriendFields — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.notification.listeners.BestFriendStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.notification.listeners.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.EVENT_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.HOFriendResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOFriendResourceReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOFriendResourceReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOFriendResourceReminderListener._HOFriendResourceReminderListener__friendStateChanged (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOFriendResourceReminderListener._HOFriendResourceReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOFriendResourceReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOFriendResourceReminderListener._createNotificationData (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOFriendResourceReminderListener.createCtx (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOFriendResourceReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOFriendResourceReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.listeners.HOMarketplaceAvailableListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__isMarketplaceAvailable (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__onTokensUpdated (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOMarketplaceAvailableListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOMarketplaceAvailableListener.start (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOMarketplaceAvailableListener.stop (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__onSwitchView (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HONoFriendResourceReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HONoFriendResourceReminderListener._createNotificationData (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HONoFriendResourceReminderListener.createCtx (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HONoFriendResourceReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HONoFriendResourceReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.listeners.HONoFriendsReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendsReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendsReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HONoFriendsReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendsReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HONoFriendsReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendsReminderDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.listeners.HOResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOResourceReminderDecorator._HOResourceReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOResourceReminderDecorator._HOResourceReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOResourceReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOResourceReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.listeners.HOResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOResourceReminderListener._HOResourceReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOResourceReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOResourceReminderListener._createNotificationData (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOResourceReminderListener.createCtx (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOResourceReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOResourceReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.listeners.HOSackOwnerReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOSackOwnerReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderDecorator — DECLARES_METHOD → holiday_ops.notification.listeners.HOSackOwnerReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.listeners.HOSackOwnerReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOSackOwnerReminderListener._HOSackOwnerReminderListener__isSackOwnerAvailable (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOSackOwnerReminderListener._HOSackOwnerReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOSackOwnerReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOSackOwnerReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderListener — DECLARES_METHOD → holiday_ops.notification.listeners.HOSackOwnerReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.listeners.HOWidgetTopMenu — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.HolidayOpsObserver — DECLARES_METHOD → holiday_ops.notification.listeners.HolidayOpsObserver.clear (Runtime class dictionary)
- holiday_ops.notification.listeners.HolidayOpsObserver — DECLARES_METHOD → holiday_ops.notification.listeners.HolidayOpsObserver.isObservingState (Runtime class dictionary)
- holiday_ops.notification.listeners.HolidayOpsObserver — DECLARES_METHOD → holiday_ops.notification.listeners.HolidayOpsObserver.onEnterState (Runtime class dictionary)
- holiday_ops.notification.listeners.HolidayOpsObserver — DECLARES_METHOD → holiday_ops.notification.listeners.HolidayOpsObserver.onExitState (Runtime class dictionary)
- holiday_ops.notification.listeners.HolidayOpsObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.notification.listeners.HolidayOps — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.init (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.start (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IEventsCache.update (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_PROPERTY → holiday_ops.notification.listeners.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_PROPERTY → holiday_ops.notification.listeners.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_PROPERTY → holiday_ops.notification.listeners.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_PROPERTY → holiday_ops.notification.listeners.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.notification.listeners.IEventsCache — DECLARES_PROPERTY → holiday_ops.notification.listeners.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.notification.listeners.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.listeners.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.listeners.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.listeners.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.listeners.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.listeners.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.listeners.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.listeners.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.listeners.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.listeners.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.listeners.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.listeners.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.listeners.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.listeners.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.notification.listeners.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.notification.listeners.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.notification.listeners.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.notification.listeners.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.notification.listeners.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.notification.listeners.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.notification.listeners.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.notification.listeners.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.notification.listeners.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.listeners.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.listeners.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.listeners.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.listeners.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.listeners.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.listeners.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.listeners.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.notification.listeners.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.listeners.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.notification.listeners.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.notification.listeners.IItemsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.notification.listeners.IItemsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IItemsCache.init (Runtime class dictionary)
- holiday_ops.notification.listeners.IItemsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.notification.listeners.IItemsCache — DECLARES_METHOD → holiday_ops.notification.listeners.IItemsCache.update (Runtime class dictionary)
- holiday_ops.notification.listeners.IItemsCache — DECLARES_PROPERTY → holiday_ops.notification.listeners.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.notification.listeners.IItemsCache — DECLARES_PROPERTY → holiday_ops.notification.listeners.IItemsCache.items (Runtime property descriptor)
- holiday_ops.notification.listeners.IItemsCache — DECLARES_PROPERTY → holiday_ops.notification.listeners.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.notification.listeners.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_METHOD → holiday_ops.notification.listeners.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_PROPERTY → holiday_ops.notification.listeners.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.notification.listeners.ILobbyContext — DECLARES_PROPERTY → holiday_ops.notification.listeners.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.notification.listeners.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_METHOD → holiday_ops.notification.listeners.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_PROPERTY → holiday_ops.notification.listeners.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_PROPERTY → holiday_ops.notification.listeners.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_PROPERTY → holiday_ops.notification.listeners.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_PROPERTY → holiday_ops.notification.listeners.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.notification.listeners.ISettingsCore — DECLARES_PROPERTY → holiday_ops.notification.listeners.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.notification.listeners.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.LootBoxConfigListener — DECLARES_METHOD → holiday_ops.notification.listeners.LootBoxConfigListener._LootBoxConfigListener__onServerSettingsChange (Runtime class dictionary)
- holiday_ops.notification.listeners.LootBoxConfigListener — DECLARES_METHOD → holiday_ops.notification.listeners.LootBoxConfigListener._LootBoxConfigListener__processSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.LootBoxConfigListener — DECLARES_METHOD → holiday_ops.notification.listeners.LootBoxConfigListener.start (Runtime class dictionary)
- holiday_ops.notification.listeners.LootBoxConfigListener — DECLARES_METHOD → holiday_ops.notification.listeners.LootBoxConfigListener.stop (Runtime class dictionary)
- holiday_ops.notification.listeners.LootBoxConfigListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- holiday_ops.notification.listeners.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.NewYearLootBoxes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.notification.listeners.NotificationPriorityLevel — DECLARES_METHOD → holiday_ops.notification.listeners.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.notification.listeners.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.SackOwnerEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- holiday_ops.notification.listeners._NotificationListener — DECLARES_METHOD → holiday_ops.notification.listeners._NotificationListener.request (Runtime class dictionary)
- holiday_ops.notification.listeners._NotificationListener — DECLARES_METHOD → holiday_ops.notification.listeners._NotificationListener.start (Runtime class dictionary)
- holiday_ops.notification.listeners._NotificationListener — DECLARES_METHOD → holiday_ops.notification.listeners._NotificationListener.stop (Runtime class dictionary)
- holiday_ops.notification.listeners._NotificationListener — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.reminderType — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.notification.listeners — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- holiday_ops.notification.listeners — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.notification.listeners — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.notification.listeners — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.notification.listeners — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:40Z | runtime_introspection | Read-only REPL inventory: 308 symbols and 301 relationships.
