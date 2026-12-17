# one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip runtime API

- Module: one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:14Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IOneTimeGiftController", 
    "R", 
    "SeniorityAwardsBannerTooltip", 
    "WDRSeniorityAwardsBannerTooltip", 
    "WdrBannerTooltipModel", 
    "absolute_import", 
    "dependency", 
    "time_utils"
  ]
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController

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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.canReceiveBaseOTGRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.canReceiveWDRRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.enterOTGStateMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getAvailabilityError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getBranchById

- Kind: method
- Signature: (self, branchId, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getBranchesSortedForNation

- Kind: method
- Signature: (self, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getHoStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getNotificationReminderTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getNotificationTriggerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getRemindBattlesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getWDRShopCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.introShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isAdditionalRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isBattlesReminderPending

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isBranchListPurchased

- Kind: method
- Signature: (self, branchListType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isCollectorsCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isFullListBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isLoginPopupHandled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isNewbieBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isPlayerNewbie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isSimplifiedOtg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isWDRBranchCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isWDRBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.onEntryPointClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.onShowInfoClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.onViewError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController", 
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

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SeniorityAwardsBannerTooltip__seniorityCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getModel", 
    "_getView", 
    "_onLoading", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/seniority_awards_banner_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._getModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/seniority_awards_banner_tooltip.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/seniority_awards_banner_tooltip.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/seniority_awards_banner_tooltip.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/seniority_awards_banner_tooltip.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip"
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_WDRSeniorityAwardsBannerTooltip__getBranchTimeLeft", 
    "_WDRSeniorityAwardsBannerTooltip__oneTimeGiftController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getModel", 
    "_getView", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip"
  ]
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip._WDRSeniorityAwardsBannerTooltip__getBranchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/tooltips/wdr_seniority_awards_banner_tooltip.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/tooltips/wdr_seniority_awards_banner_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip._getModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/tooltips/wdr_seniority_awards_banner_tooltip.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip._getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/tooltips/wdr_seniority_awards_banner_tooltip.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip._update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/tooltips/wdr_seniority_awards_banner_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip"
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsActive", 
    "getIsBranchClaimEnabled", 
    "getIsBranchClaimed", 
    "getTimeLeft", 
    "setIsActive", 
    "setIsBranchClaimEnabled", 
    "setIsBranchClaimed", 
    "setTimeLeft"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/gen/view_models/views/lobby/wdr_banner_tooltip_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.getIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/gen/view_models/views/lobby/wdr_banner_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.getIsBranchClaimEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/gen/view_models/views/lobby/wdr_banner_tooltip_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.getIsBranchClaimed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/gen/view_models/views/lobby/wdr_banner_tooltip_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/gen/view_models/views/lobby/wdr_banner_tooltip_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.setIsActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/gen/view_models/views/lobby/wdr_banner_tooltip_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.setIsBranchClaimEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/gen/view_models/views/lobby/wdr_banner_tooltip_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.setIsBranchClaimed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/gen/view_models/views/lobby/wdr_banner_tooltip_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.setTimeLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/gen/view_models/views/lobby/wdr_banner_tooltip_model.py", 
    "first_line": 42, 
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

- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.IOneTimeGiftController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._getModel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._getView (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._onLoading (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._update (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip._WDRSeniorityAwardsBannerTooltip__getBranchTimeLeft (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip._getModel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip._getView (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip._update (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WDRSeniorityAwardsBannerTooltip — INHERITS → gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel._initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.getIsActive (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.getIsBranchClaimEnabled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.getIsBranchClaimed (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.getTimeLeft (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.setIsActive (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.setIsBranchClaimEnabled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.setIsBranchClaimed (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel.setTimeLeft (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip.WdrBannerTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.tooltips.wdr_seniority_awards_banner_tooltip — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:14Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 60 relationships.
