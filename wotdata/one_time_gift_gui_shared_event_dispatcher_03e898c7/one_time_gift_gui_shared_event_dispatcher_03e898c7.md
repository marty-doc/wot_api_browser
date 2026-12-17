# one_time_gift.gui.shared.event_dispatcher runtime API

- Module: one_time_gift.gui.shared.event_dispatcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:18Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### one_time_gift.gui.shared.event_dispatcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "AsyncReturn", 
    "BranchListType", 
    "EventNotificationCommand", 
    "IGuiLoader", 
    "INotificationWindowController", 
    "IOneTimeGiftController", 
    "NotificationEvent", 
    "R", 
    "WindowNotificationCommand", 
    "_logger", 
    "_switchOrLoadOneTimeGiftView", 
    "absolute_import", 
    "canEnterOneTimeGift", 
    "closeOneTimeGiftWindow", 
    "dependency", 
    "getOneTimeGiftView", 
    "logging", 
    "processWDRCompensation", 
    "showBranchSelectionWindow", 
    "showCollectorsCompensationWindow", 
    "showConfirmSelectionDialog", 
    "showFullAdditionalRewardWindow", 
    "showFullBranchRewardWindow", 
    "showIntroWindow", 
    "showNewbieAdditionalRewardWindow", 
    "showNewbieBranchRewardWindow", 
    "showWDRBranchRewardWindow", 
    "showWDRBranchSelectionWindow", 
    "showWDRCompensationWindow", 
    "tryEnterOneTimeGift", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### one_time_gift.gui.shared.event_dispatcher.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### one_time_gift.gui.shared.event_dispatcher.BranchListType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "NEWBIE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EventNotificationCommand__event", 
    "execute", 
    "fini", 
    "getEvent", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

### one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.getEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController"
}

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController"
}

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fireReleased"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController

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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.canReceiveBaseOTGRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.canReceiveWDRRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.enterOTGStateMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getAvailabilityError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getBranchById

- Kind: method
- Signature: (self, branchId, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getBranchesSortedForNation

- Kind: method
- Signature: (self, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getHoStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getNotificationReminderTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getNotificationTriggerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getRemindBattlesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getWDRShopCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.introShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isAdditionalRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isBattlesReminderPending

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isBranchListPurchased

- Kind: method
- Signature: (self, branchListType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isCollectorsCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isFullListBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isLoginPopupHandled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isNewbieBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isPlayerNewbie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isSimplifiedOtg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isWDRBranchCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isWDRBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.onEntryPointClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.onShowInfoClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.onViewError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController", 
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

### one_time_gift.gui.shared.event_dispatcher.NotificationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_args", 
    "_kwargs", 
    "_method", 
    "isEventSet"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.shared.event_dispatcher.NotificationEvent.isEventSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.NotificationEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

### one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher._logger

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

### one_time_gift.gui.shared.event_dispatcher._switchOrLoadOneTimeGiftView

- Kind: function
- Signature: (viewType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "viewType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/event_dispatcher.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.shared.event_dispatcher.canEnterOneTimeGift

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

### one_time_gift.gui.shared.event_dispatcher.closeOneTimeGiftWindow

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
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/event_dispatcher.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.getOneTimeGiftView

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
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/event_dispatcher.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.processWDRCompensation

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

### one_time_gift.gui.shared.event_dispatcher.showBranchSelectionWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "branchListType", 
      "allVehiclesPurchased", 
      "onConfirmCallback", 
      "onCloseCallback", 
      "onErrorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "", 
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/event_dispatcher.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.showCollectorsCompensationWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "onCloseCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/event_dispatcher.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.showConfirmSelectionDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

### one_time_gift.gui.shared.event_dispatcher.showFullAdditionalRewardWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "onCloseCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/event_dispatcher.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.showFullBranchRewardWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "onCloseCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/event_dispatcher.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.showIntroWindow

- Kind: function
- Signature: (onConfirmCallback=, onCloseCallback=, onErrorCallback=, showAnimation=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "onConfirmCallback", 
      "onCloseCallback", 
      "onErrorCallback", 
      "showAnimation"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "False"
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/event_dispatcher.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.showNewbieAdditionalRewardWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "onCloseCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/event_dispatcher.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.showNewbieBranchRewardWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "onCloseCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/event_dispatcher.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.showWDRBranchRewardWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "onCloseCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/event_dispatcher.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.showWDRBranchSelectionWindow

- Kind: function
- Signature: (onConfirmCallback=, onCloseCallback=, onErrorCallback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "onConfirmCallback", 
      "onCloseCallback", 
      "onErrorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/event_dispatcher.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.showWDRCompensationWindow

- Kind: function
- Signature: (rewards=, onCloseCallback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "onCloseCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/event_dispatcher.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.tryEnterOneTimeGift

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

### one_time_gift.gui.shared.event_dispatcher.wg_async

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.event_dispatcher.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- one_time_gift.gui.shared.event_dispatcher.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher.BranchListType — INHERITS → enum.Enum (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.execute (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.fini (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.getEvent (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.getWindow (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.init (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand — INHERITS → gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IGuiLoader.init (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.append (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.clear (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.hasLock (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.hasWindow (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.isExecuting (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.lock (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.postponeActive (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.unlock (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.postponedCount (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher.NotificationEvent — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.NotificationEvent.isEventSet (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.NotificationEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.execute (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.fini (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.init (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand — INHERITS → gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- one_time_gift.gui.shared.event_dispatcher — IMPORTS → helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.shared.event_dispatcher — IMPORTS → logging (Runtime module namespace reference)
- one_time_gift.gui.shared.event_dispatcher — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:18Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 78 relationships.
