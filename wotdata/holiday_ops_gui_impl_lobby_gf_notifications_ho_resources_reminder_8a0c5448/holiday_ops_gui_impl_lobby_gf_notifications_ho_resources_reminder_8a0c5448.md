# holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder runtime API

- Module: holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:54:55Z
- Symbols: 68
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "FriendsState", 
    "HONotification", 
    "HOObjects", 
    "HOResourcesReminder", 
    "HOWidgetTopMenu", 
    "HoResourcesReminderModel", 
    "HolidayOpsNavigation", 
    "IFriendServiceController", 
    "ViewStatus", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "events_constants", 
    "g_eventBus", 
    "isAcceptableState", 
    "reminderReverseMapper", 
    "reminderType", 
    "unicode"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getBackNavigationDescription"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin", 
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HONotification__friendController", 
    "_HONotification__hangarSwitchController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canShowStyle", 
    "_finalize", 
    "_gfNotificationController", 
    "_hoController", 
    "_navigateToNy", 
    "_onLoading", 
    "_showStylePreview", 
    "_update", 
    "currentHangarAcceptable"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._canShowStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_notification.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_notification.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._navigateToNy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "objectName", 
      "executeBeforeSwitch"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_notification.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_notification.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._showStylePreview

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "style"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_notification.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_notification.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification.currentHangarAcceptable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_HOResourcesReminder__enterFriendHangar", 
    "_HOResourcesReminder__friendsService", 
    "_HOResourcesReminder__onClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_navigateToNy", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._HOResourcesReminder__enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._HOResourcesReminder__onClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_resources_reminder.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_resources_reminder.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._navigateToNy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "objectName", 
      "executeBeforeSwitch"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_resources_reminder.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_resources_reminder.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOWidgetTopMenu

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getFriendName", 
    "getIsButtonDisabled", 
    "getIsExtra", 
    "getResourcesCount", 
    "getViewType", 
    "onClick", 
    "setFriendName", 
    "setIsButtonDisabled", 
    "setIsExtra", 
    "setResourcesCount", 
    "setViewType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_resources_reminder_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getFriendName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_resources_reminder_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getIsButtonDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_resources_reminder_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getIsExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_resources_reminder_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getResourcesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_resources_reminder_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getViewType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_resources_reminder_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setFriendName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_resources_reminder_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setIsButtonDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_resources_reminder_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setIsExtra

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_resources_reminder_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setResourcesCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_resources_reminder_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setViewType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_resources_reminder_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_navigationState", 
    "clear", 
    "closeMainViewInProcess", 
    "getCurrentMenuName", 
    "getCurrentObject", 
    "getNavigationState", 
    "onVSEObjectChanged", 
    "setCurrentMenuName", 
    "setObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.closeMainViewInProcess

- Kind: method
- Signature: (cls, isClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "isClose"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.getCurrentMenuName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.getCurrentObject

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.getNavigationState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.setCurrentMenuName

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.setObject

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.adisp_async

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.adisp_process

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.isAcceptableState

- Kind: function
- Signature: (prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/notifications_utils.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.reminderType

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState — INHERITS → holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.FriendsState — INHERITS → holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._canShowStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._navigateToNy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._showStylePreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification.currentHangarAcceptable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HONotification — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOObjects — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._HOResourcesReminder__enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._HOResourcesReminder__onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._canNavigate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._navigateToNy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOResourcesReminder — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HOWidgetTopMenu — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getIsExtra (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getResourcesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.getViewType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setIsExtra (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setResourcesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel.setViewType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HoResourcesReminderModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.HolidayOpsNavigation — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.reminderType — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder — IMPORTS → gui.shared.events (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_resources_reminder — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:54:55Z | runtime_introspection | Read-only REPL inventory: 68 symbols and 68 relationships.
