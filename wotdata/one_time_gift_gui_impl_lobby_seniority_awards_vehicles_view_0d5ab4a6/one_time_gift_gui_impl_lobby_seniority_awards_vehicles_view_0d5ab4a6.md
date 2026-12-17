# one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view runtime API

- Module: one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:11Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IOneTimeGiftController", 
    "NotificationsLockedView", 
    "OTGSeniorityRewardVehiclesView", 
    "SeniorityRewardVehiclesView", 
    "absolute_import", 
    "dependency"
  ]
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController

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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.canReceiveBaseOTGRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.canReceiveWDRRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.enterOTGStateMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getAvailabilityError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getBranchById

- Kind: method
- Signature: (self, branchId, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getBranchesSortedForNation

- Kind: method
- Signature: (self, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getHoStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getNotificationReminderTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getNotificationTriggerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getRemindBattlesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getWDRShopCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.introShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isAdditionalRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isBattlesReminderPending

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isBranchListPurchased

- Kind: method
- Signature: (self, branchListType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isCollectorsCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isFullListBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isLoginPopupHandled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isNewbieBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isPlayerNewbie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isSimplifiedOtg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isWDRBranchCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isWDRBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.onEntryPointClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.onShowInfoClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.onViewError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.NotificationsLockedView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_finalize", 
    "_onLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.NotificationsLockedView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.NotificationsLockedView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/lock_overlays.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.NotificationsLockedView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.NotificationsLockedView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/lock_overlays.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.OTGSeniorityRewardVehiclesView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_OTGSeniorityRewardVehiclesView__otgCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getIsOtgRewardsAvailable", 
    "_onSettingsChange"
  ], 
  "bases": [
    "one_time_gift.gui.shared.lock_overlays.NotificationsLockedView", 
    "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView"
  ]
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.OTGSeniorityRewardVehiclesView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.OTGSeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_awards_vehicles_view.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.OTGSeniorityRewardVehiclesView._getIsOtgRewardsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.OTGSeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_awards_vehicles_view.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.OTGSeniorityRewardVehiclesView._onSettingsChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.OTGSeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_awards_vehicles_view.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_SeniorityRewardVehiclesView__eventsCache", 
    "_SeniorityRewardVehiclesView__getBackportTooltipData", 
    "_SeniorityRewardVehiclesView__getShopOnOpenState", 
    "_SeniorityRewardVehiclesView__handleOnClose", 
    "_SeniorityRewardVehiclesView__handleOnMoreRewards", 
    "_SeniorityRewardVehiclesView__handleOnSelectVehicleReward", 
    "_SeniorityRewardVehiclesView__handleShowHangar", 
    "_SeniorityRewardVehiclesView__hideWaiting", 
    "_SeniorityRewardVehiclesView__itemsCache", 
    "_SeniorityRewardVehiclesView__lobbyContext", 
    "_SeniorityRewardVehiclesView__needBlockShopTransition", 
    "_SeniorityRewardVehiclesView__onQuestsReceived", 
    "_SeniorityRewardVehiclesView__onSettingsChange", 
    "_SeniorityRewardVehiclesView__onShopBtnClick", 
    "_SeniorityRewardVehiclesView__onVehicleForSelectionChanged", 
    "_SeniorityRewardVehiclesView__onVehicleSelectionChanged", 
    "_SeniorityRewardVehiclesView__selectVehicleReward", 
    "_SeniorityRewardVehiclesView__seniorityAwardsCtrl", 
    "_SeniorityRewardVehiclesView__setAvailableVehicles", 
    "_SeniorityRewardVehiclesView__setCurrency", 
    "_SeniorityRewardVehiclesView__setRewards", 
    "_SeniorityRewardVehiclesView__showWaiting", 
    "_SeniorityRewardVehiclesView__updateModelAfterSelection", 
    "_SeniorityRewardVehiclesView__updateVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getIsInitialFlow", 
    "_getIsOtgRewardsAvailable", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__getBackportTooltipData

- Kind: method
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__getShopOnOpenState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleOnClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleOnMoreRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleOnSelectVehicleReward

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleShowHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__hideWaiting

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__needBlockShopTransition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView"
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onQuestsReceived

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onSettingsChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onShopBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onVehicleForSelectionChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onVehicleSelectionChanged

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__selectVehicleReward

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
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

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__setAvailableVehicles

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__setCurrency

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__setRewards

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__showWaiting

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__updateModelAfterSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__updateVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._getIsInitialFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._getIsOtgRewardsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicles", 
      "category", 
      "isInitialFlow"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.IOneTimeGiftController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.NotificationsLockedView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.NotificationsLockedView._finalize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.NotificationsLockedView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.NotificationsLockedView._onLoading (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.NotificationsLockedView — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.OTGSeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.OTGSeniorityRewardVehiclesView._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.OTGSeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.OTGSeniorityRewardVehiclesView._getIsOtgRewardsAvailable (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.OTGSeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.OTGSeniorityRewardVehiclesView._onSettingsChange (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.OTGSeniorityRewardVehiclesView — INHERITS → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.OTGSeniorityRewardVehiclesView — INHERITS → one_time_gift.gui.shared.lock_overlays.NotificationsLockedView (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__getBackportTooltipData (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__getShopOnOpenState (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleOnClose (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleOnMoreRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleOnSelectVehicleReward (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleShowHangar (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__hideWaiting (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onQuestsReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onSettingsChange (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onShopBtnClick (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onVehicleForSelectionChanged (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onVehicleSelectionChanged (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__selectVehicleReward (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__setAvailableVehicles (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__setCurrency (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__setRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__showWaiting (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__updateModelAfterSelection (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__updateVehicles (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._finalize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._getIsInitialFlow (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._getIsOtgRewardsAvailable (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._onLoading (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.createToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.createToolTipContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.getTooltipData (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__needBlockShopTransition (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view.SeniorityRewardVehiclesView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:11Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 73 relationships.
