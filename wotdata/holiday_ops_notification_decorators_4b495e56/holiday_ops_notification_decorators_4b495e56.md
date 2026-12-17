# holiday_ops.notification.decorators runtime API

- Module: holiday_ops.notification.decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:39Z
- Symbols: 122
- Resources: 0

## Runtime symbols

### holiday_ops.notification.decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "HOFriendResourceCollectingAvailableDecorator", 
    "HOFriendResourceReminderDecorator", 
    "HOMarketplaceAvailableDecorator", 
    "HOMessageButtonDecorator", 
    "HONoFriendsReminderDecorator", 
    "HOResourceReminderDecorator", 
    "HOSackOwnerReminderDecorator", 
    "HolidayOpsGFNotificationTemplates", 
    "IGlobalListener", 
    "IHolidayOpsController", 
    "MessageDecorator", 
    "NOTIFICATION_BUTTON_STATE", 
    "NOTIFICATION_TYPE", 
    "NotificationGroup", 
    "NotificationGuiSettings", 
    "NotificationPriorityLevel", 
    "R", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getCache", 
    "makeTooltip", 
    "uuid"
  ]
}

### holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

### holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.HOFriendResourceReminderDecorator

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

### holiday_ops.notification.decorators.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeEntity

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOFriendResourceReminderDecorator", 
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

### holiday_ops.notification.decorators.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOFriendResourceReminderDecorator", 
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

### holiday_ops.notification.decorators.HOFriendResourceReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOFriendResourceReminderDecorator", 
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

### holiday_ops.notification.decorators.HOFriendResourceReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOFriendResourceReminderDecorator", 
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

### holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator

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

### holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator", 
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

### holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator", 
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

### holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator", 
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

### holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator", 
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

### holiday_ops.notification.decorators.HOMessageButtonDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_HOMessageButtonDecorator__doUpdateButtons", 
    "_HOMessageButtonDecorator__updateButtonsOnQueueChanged", 
    "_getButtonState", 
    "_hoController", 
    "_isButtonEnabled", 
    "_make", 
    "_updateButtons", 
    "_updateEntityButtons", 
    "clear", 
    "onDequeued", 
    "onEnqueued", 
    "onUnitFlagsChanged"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator._HOMessageButtonDecorator__doUpdateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator._HOMessageButtonDecorator__updateButtonsOnQueueChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator._getButtonState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator._isButtonEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator._updateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator._updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/decorators.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.HONoFriendsReminderDecorator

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

### holiday_ops.notification.decorators.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeEntity

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HONoFriendsReminderDecorator", 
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

### holiday_ops.notification.decorators.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HONoFriendsReminderDecorator", 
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

### holiday_ops.notification.decorators.HONoFriendsReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HONoFriendsReminderDecorator", 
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

### holiday_ops.notification.decorators.HONoFriendsReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HONoFriendsReminderDecorator", 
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

### holiday_ops.notification.decorators.HOResourceReminderDecorator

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

### holiday_ops.notification.decorators.HOResourceReminderDecorator._HOResourceReminderDecorator__makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOResourceReminderDecorator", 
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

### holiday_ops.notification.decorators.HOResourceReminderDecorator._HOResourceReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOResourceReminderDecorator", 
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

### holiday_ops.notification.decorators.HOResourceReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOResourceReminderDecorator", 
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

### holiday_ops.notification.decorators.HOResourceReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOResourceReminderDecorator", 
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

### holiday_ops.notification.decorators.HOSackOwnerReminderDecorator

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

### holiday_ops.notification.decorators.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOSackOwnerReminderDecorator", 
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

### holiday_ops.notification.decorators.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOSackOwnerReminderDecorator", 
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

### holiday_ops.notification.decorators.HOSackOwnerReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOSackOwnerReminderDecorator", 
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

### holiday_ops.notification.decorators.HOSackOwnerReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOSackOwnerReminderDecorator", 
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

### holiday_ops.notification.decorators.HolidayOpsGFNotificationTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "HO_ATTACHED_3D_REWARDS", 
    "HO_CHALLENGE_REWARDS", 
    "HO_MASTERY_REWARDS", 
    "HO_NEW_REWARD_KIT", 
    "HO_PIGGY_BANK_MULTIPLE_REWARDS", 
    "HO_PIGGY_BANK_ONE_REWARD", 
    "HO_QUEST_REWARDS", 
    "HO_RECEIVING_AWARDS", 
    "HO_RESOURCES_REMINDER", 
    "HO_SACKS_RARE_LOOT", 
    "HO_SACK_OWNER_MISSION_COMPLETED", 
    "HO_SACK_OWNER_REMINDER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.notification.decorators.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### holiday_ops.notification.decorators.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.IHolidayOpsController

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

### holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController", 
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

### holiday_ops.notification.decorators.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.MessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_make", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### holiday_ops.notification.decorators.MessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator", 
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
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.MessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.MessageDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.MessageDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.MessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.MessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.NOTIFICATION_BUTTON_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT", 
    "ENABLED", 
    "HIDDEN", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.decorators.NOTIFICATION_TYPE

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

### holiday_ops.notification.decorators.NotificationGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "INFO", 
    "INVITE", 
    "OFFER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.decorators.NotificationGuiSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_NotificationGuiSettings__customEvent", 
    "_NotificationGuiSettings__validate", 
    "auxData", 
    "decorator", 
    "getCustomEvent", 
    "groupID", 
    "isAlert", 
    "isNotify", 
    "lifeTime", 
    "messageSubtype", 
    "messageType", 
    "onlyNCList", 
    "onlyPopUp", 
    "priorityLevel", 
    "setCustomEvent", 
    "showAt"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.NotificationGuiSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.NotificationGuiSettings.getCustomEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.NotificationGuiSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.NotificationGuiSettings.setCustomEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.NotificationGuiSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eType", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.notification.decorators.NotificationPriorityLevel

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

### holiday_ops.notification.decorators.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.NotificationPriorityLevel", 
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

### holiday_ops.notification.decorators.getCache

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

### holiday_ops.notification.decorators.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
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

- holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOFriendResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.decorators.HOFriendResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.decorators.HOFriendResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOFriendResourceReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.HOFriendResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOFriendResourceReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HOFriendResourceReminderDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator._HOMessageButtonDecorator__doUpdateButtons (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator._HOMessageButtonDecorator__updateButtonsOnQueueChanged (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator._getButtonState (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator._isButtonEnabled (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator._make (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator._updateButtons (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator._updateEntityButtons (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator.clear (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator.onDequeued (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator.onEnqueued (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator.onUnitFlagsChanged (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HONoFriendsReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.decorators.HONoFriendsReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.decorators.HONoFriendsReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HONoFriendsReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.HONoFriendsReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HONoFriendsReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HONoFriendsReminderDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOResourceReminderDecorator._HOResourceReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.decorators.HOResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOResourceReminderDecorator._HOResourceReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.decorators.HOResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOResourceReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.HOResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOResourceReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HOResourceReminderDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOSackOwnerReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.decorators.HOSackOwnerReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.decorators.HOSackOwnerReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOSackOwnerReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.HOSackOwnerReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOSackOwnerReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HOSackOwnerReminderDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HolidayOpsGFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener — DECLARES_METHOD → holiday_ops.notification.decorators.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- holiday_ops.notification.decorators.IGlobalListener — DECLARES_METHOD → holiday_ops.notification.decorators.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- holiday_ops.notification.decorators.IGlobalListener — DECLARES_METHOD → holiday_ops.notification.decorators.IGlobalListener.startGlobalListening (Runtime class dictionary)
- holiday_ops.notification.decorators.IGlobalListener — DECLARES_METHOD → holiday_ops.notification.decorators.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- holiday_ops.notification.decorators.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.decorators.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.decorators.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.decorators.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.decorators.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.decorators.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.decorators.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.decorators.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.notification.decorators.MessageDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.MessageDecorator._make (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.MessageDecorator.update (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.NOTIFICATION_BUTTON_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.decorators.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.decorators.NotificationGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.decorators.NotificationGuiSettings — DECLARES_METHOD → holiday_ops.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate (Runtime class dictionary)
- holiday_ops.notification.decorators.NotificationGuiSettings — DECLARES_METHOD → holiday_ops.notification.decorators.NotificationGuiSettings.getCustomEvent (Runtime class dictionary)
- holiday_ops.notification.decorators.NotificationGuiSettings — DECLARES_METHOD → holiday_ops.notification.decorators.NotificationGuiSettings.setCustomEvent (Runtime class dictionary)
- holiday_ops.notification.decorators.NotificationGuiSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.decorators.NotificationPriorityLevel — DECLARES_METHOD → holiday_ops.notification.decorators.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.notification.decorators.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.decorators — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.notification.decorators — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.notification.decorators — IMPORTS → uuid (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:39Z | runtime_introspection | Read-only REPL inventory: 122 symbols and 127 relationships.
