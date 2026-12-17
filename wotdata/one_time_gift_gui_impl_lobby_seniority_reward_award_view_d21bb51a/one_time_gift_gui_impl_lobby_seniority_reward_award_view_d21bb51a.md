# one_time_gift.gui.impl.lobby.seniority_reward_award_view runtime API

- Module: one_time_gift.gui.impl.lobby.seniority_reward_award_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:12Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### one_time_gift.gui.impl.lobby.seniority_reward_award_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IOneTimeGiftController", 
    "NotificationsLockedView", 
    "OTGSeniorityRewardAwardView", 
    "SeniorityRewardAwardView", 
    "absolute_import", 
    "dependency", 
    "packFreeBranchBonus"
  ]
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController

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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.canReceiveBaseOTGRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.canReceiveWDRRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.enterOTGStateMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getAvailabilityError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getBranchById

- Kind: method
- Signature: (self, branchId, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getBranchesSortedForNation

- Kind: method
- Signature: (self, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getHoStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getNotificationReminderTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getNotificationTriggerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getRemindBattlesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getWDRShopCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.introShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isAdditionalRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isBattlesReminderPending

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isBranchListPurchased

- Kind: method
- Signature: (self, branchListType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isCollectorsCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isFullListBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isLoginPopupHandled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isNewbieBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isPlayerNewbie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isSimplifiedOtg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isWDRBranchCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isWDRBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.onEntryPointClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.onShowInfoClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.onViewError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.NotificationsLockedView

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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.NotificationsLockedView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.NotificationsLockedView", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.NotificationsLockedView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.NotificationsLockedView", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_OTGSeniorityRewardAwardView__otgCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getExtraBonuses", 
    "_getIsOtgRewardsAvailable", 
    "_needBlockShopTransition", 
    "_onLoading", 
    "_onSettingsChange"
  ], 
  "bases": [
    "one_time_gift.gui.shared.lock_overlays.NotificationsLockedView", 
    "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
  ]
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_reward_award_view.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView._getExtraBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_reward_award_view.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView._getIsOtgRewardsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_reward_award_view.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView._needBlockShopTransition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView"
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView._onLoading

- Kind: method
- Signature: (self, data, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_reward_award_view.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView._onSettingsChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_reward_award_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_SeniorityRewardAwardView__getBackportTooltipData", 
    "_SeniorityRewardAwardView__itemsCache", 
    "_SeniorityRewardAwardView__lobbyContext", 
    "_SeniorityRewardAwardView__onOpenBtnClick", 
    "_SeniorityRewardAwardView__onSettingsChange", 
    "_SeniorityRewardAwardView__onShopBtnClick", 
    "_SeniorityRewardAwardView__seniorityAwardsCtrl", 
    "_SeniorityRewardAwardView__setBonuses", 
    "_SeniorityRewardAwardView__setSpecialCurrency", 
    "_SeniorityRewardAwardView__updateBonuses", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getExtraBonuses", 
    "_getShopOnOpenState", 
    "_needBlockShopTransition", 
    "_onLoaded", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__getBackportTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onOpenBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onSettingsChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onShopBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__setBonuses

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__setSpecialCurrency

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__updateBonuses

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._getExtraBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._getShopOnOpenState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._needBlockShopTransition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView"
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "category"
    ], 
    "code_flags": 16463, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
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

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/seniority_reward_award_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView"
}

### one_time_gift.gui.impl.lobby.seniority_reward_award_view.packFreeBranchBonus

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
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/awards/packers.py", 
    "first_line": 114, 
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

- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.IOneTimeGiftController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.NotificationsLockedView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.NotificationsLockedView._finalize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.NotificationsLockedView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.NotificationsLockedView._onLoading (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.NotificationsLockedView — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView._getExtraBonuses (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView._getIsOtgRewardsAvailable (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView._onLoading (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView._onSettingsChange (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView._needBlockShopTransition (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView — INHERITS → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.OTGSeniorityRewardAwardView — INHERITS → one_time_gift.gui.shared.lock_overlays.NotificationsLockedView (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__getBackportTooltipData (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onOpenBtnClick (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onSettingsChange (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__onShopBtnClick (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__setBonuses (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__setSpecialCurrency (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._SeniorityRewardAwardView__updateBonuses (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._finalize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._getExtraBonuses (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._getShopOnOpenState (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._onLoaded (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._onLoading (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView.createToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView.createToolTipContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView.getTooltipData (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView._needBlockShopTransition (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view.SeniorityRewardAwardView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.seniority_reward_award_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:12Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 65 relationships.
