# one_time_gift.gui.game_control runtime API

- Module: one_time_gift.gui.game_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:57Z
- Symbols: 102
- Resources: 0

## Runtime symbols

### one_time_gift.gui.game_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IOneTimeGiftController", 
    "OneTimeGiftController", 
    "absolute_import", 
    "one_time_gift_controller", 
    "registerGameControllers", 
    "registerOneTimeGiftController"
  ]
}

### one_time_gift.gui.game_control.IOneTimeGiftController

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

### one_time_gift.gui.game_control.IOneTimeGiftController.canReceiveBaseOTGRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

### one_time_gift.gui.game_control.IOneTimeGiftController.canReceiveWDRRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

### one_time_gift.gui.game_control.IOneTimeGiftController.enterOTGStateMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.getAvailabilityError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.getBranchById

- Kind: method
- Signature: (self, branchId, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.getBranchesSortedForNation

- Kind: method
- Signature: (self, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.getHoStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.getNotificationReminderTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.getNotificationTriggerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.getRemindBattlesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.getWDRShopCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.introShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

### one_time_gift.gui.game_control.IOneTimeGiftController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.isAdditionalRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.isBattlesReminderPending

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

### one_time_gift.gui.game_control.IOneTimeGiftController.isBranchListPurchased

- Kind: method
- Signature: (self, branchListType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.isCollectorsCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

### one_time_gift.gui.game_control.IOneTimeGiftController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

### one_time_gift.gui.game_control.IOneTimeGiftController.isFullListBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.isLoginPopupHandled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

### one_time_gift.gui.game_control.IOneTimeGiftController.isNewbieBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.isPlayerNewbie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.isSimplifiedOtg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.isWDRBranchCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.isWDRBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.onEntryPointClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.onShowInfoClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.IOneTimeGiftController.onViewError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController", 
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

### one_time_gift.gui.game_control.OneTimeGiftController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "_OneTimeGiftController__areBaseRewardsReceived", 
    "_OneTimeGiftController__areWDRRewardsReceived", 
    "_OneTimeGiftController__c11nService", 
    "_OneTimeGiftController__getAccountCreationTime", 
    "_OneTimeGiftController__getBranchSets", 
    "_OneTimeGiftController__getBranches", 
    "_OneTimeGiftController__getEntryPointTimerDelta", 
    "_OneTimeGiftController__getRewardNotificationDelta", 
    "_OneTimeGiftController__groupAndSortBranches", 
    "_OneTimeGiftController__hasOTGToken", 
    "_OneTimeGiftController__isCustomizationState", 
    "_OneTimeGiftController__itemsCache", 
    "_OneTimeGiftController__lobbyContext", 
    "_OneTimeGiftController__onC11nVisibilityChanged", 
    "_OneTimeGiftController__onChatMessageReceived", 
    "_OneTimeGiftController__onServerSettingsChanged", 
    "_OneTimeGiftController__onTokensUpdated", 
    "_OneTimeGiftController__readBranchesFromConfig", 
    "_OneTimeGiftController__resetTimer", 
    "_OneTimeGiftController__seniorityAwardsCtrl", 
    "_OneTimeGiftController__settingsCore", 
    "_OneTimeGiftController__startStateMachine", 
    "_OneTimeGiftController__timerUpdate", 
    "_OneTimeGiftController__updateOTGSettings", 
    "_OneTimeGiftController__validateBranchToReceive", 
    "_getCallbacks", 
    "_getEvents", 
    "canReceiveBaseOTGRewards", 
    "canReceiveWDRRewards", 
    "enterOTGStateMachine", 
    "fini", 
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
    "init", 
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
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "onEntryPointClicked", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "onShowInfoClicked", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerStateChanged", 
    "onViewError"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "one_time_gift.skeletons.gui.game_control.IOneTimeGiftController", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.events_handler.EventsHandler"
  ]
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__areBaseRewardsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__areWDRRewardsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getAccountCreationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getBranchSets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getBranches

- Kind: method
- Signature: (self, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getEntryPointTimerDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getRewardNotificationDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__groupAndSortBranches

- Kind: method
- Signature: (branches)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "branches"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__hasOTGToken

- Kind: method
- Signature: (mapping)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mapping"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__isCustomizationState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onC11nVisibilityChanged

- Kind: method
- Signature: (self, isInCustomization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInCustomization"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onChatMessageReceived

- Kind: method
- Signature: (self, *ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onTokensUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__readBranchesFromConfig

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__resetTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__startStateMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__updateOTGSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__validateBranchToReceive

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.canReceiveBaseOTGRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

### one_time_gift.gui.game_control.OneTimeGiftController.canReceiveWDRRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

### one_time_gift.gui.game_control.OneTimeGiftController.enterOTGStateMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.getAvailabilityError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.getBranchById

- Kind: method
- Signature: (self, branchId, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branchId", 
      "fromList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.getBranchesSortedForNation

- Kind: method
- Signature: (self, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.getHoStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.getNotificationReminderTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.getNotificationTriggerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.getRemindBattlesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.getWDRShopCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.introShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

### one_time_gift.gui.game_control.OneTimeGiftController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.isAdditionalRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.isBattlesReminderPending

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

### one_time_gift.gui.game_control.OneTimeGiftController.isBranchListPurchased

- Kind: method
- Signature: (self, branchListType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branchListType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.isCollectorsCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

### one_time_gift.gui.game_control.OneTimeGiftController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

### one_time_gift.gui.game_control.OneTimeGiftController.isFullListBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.isLoginPopupHandled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

### one_time_gift.gui.game_control.OneTimeGiftController.isNewbieBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.isPlayerNewbie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.isSimplifiedOtg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.isWDRBranchCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.isWDRBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.onEntryPointClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.onShowInfoClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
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
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.OneTimeGiftController.onViewError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.registerGameControllers

- Kind: function
- Signature: (controllersList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "controllersList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.registerOneTimeGiftController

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
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/__init__.py", 
    "first_line": 8, 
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

- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.game_control.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.game_control.IOneTimeGiftController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__areBaseRewardsReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__areWDRRewardsReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getAccountCreationTime (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getBranchSets (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getBranches (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getEntryPointTimerDelta (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getRewardNotificationDelta (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__groupAndSortBranches (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__hasOTGToken (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__isCustomizationState (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onC11nVisibilityChanged (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onChatMessageReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onServerSettingsChanged (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onTokensUpdated (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__readBranchesFromConfig (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__resetTimer (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__startStateMachine (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__timerUpdate (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__updateOTGSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__validateBranchToReceive (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._getCallbacks (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController._getEvents (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.fini (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.init (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.onAccountBecomeNonPlayer (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.onAccountBecomePlayer (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.onDisconnected (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.onLobbyInited (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.onPrbEntitySwitched (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.onUnitPlayerRemoved (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.onUnitPlayerStateChanged (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.OneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.OneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.OneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.OneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.OneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.OneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.OneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.game_control.OneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.OneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.game_control.OneTimeGiftController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- one_time_gift.gui.game_control.OneTimeGiftController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- one_time_gift.gui.game_control.OneTimeGiftController — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- one_time_gift.gui.game_control.OneTimeGiftController — INHERITS → one_time_gift.skeletons.gui.game_control.IOneTimeGiftController (Runtime class __bases__)
- one_time_gift.gui.game_control — IMPORTS → one_time_gift.gui.game_control.one_time_gift_controller (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:57Z | runtime_introspection | Read-only REPL inventory: 102 symbols and 103 relationships.
