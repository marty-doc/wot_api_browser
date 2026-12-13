# one_time_gift.gui.shared.wdr_reward_helper runtime API

- Module: one_time_gift.gui.shared.wdr_reward_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:53Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### one_time_gift.gui.shared.wdr_reward_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BranchListType", 
    "IOneTimeGiftController", 
    "WDRRewardHelper", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "logging", 
    "otg_event_dispatcher", 
    "otg_processors", 
    "pushOTGErrorNotificationFromCode"
  ]
}

### one_time_gift.gui.shared.wdr_reward_helper.BranchListType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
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

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.canReceiveBaseOTGRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.canReceiveWDRRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.enterOTGStateMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getAvailabilityError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getBranchById

- Kind: method
- Signature: (self, branchId, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getBranchesSortedForNation

- Kind: method
- Signature: (self, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getHoStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getNotificationReminderTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getNotificationTriggerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getRemindBattlesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getWDRShopCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.introShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isAdditionalRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isBattlesReminderPending

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isBranchListPurchased

- Kind: method
- Signature: (self, branchListType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isCollectorsCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isFullListBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isLoginPopupHandled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isNewbieBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isPlayerNewbie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isSimplifiedOtg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isWDRBranchCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isWDRBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.onEntryPointClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.onShowInfoClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.onViewError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_WDRRewardHelper__exitWDRFlow", 
    "_WDRRewardHelper__onWDRBranchReceived", 
    "_WDRRewardHelper__onWDRBranchRequestError", 
    "_WDRRewardHelper__onWDRBranchSelectionClosed", 
    "_WDRRewardHelper__onWDRCompensationRequestError", 
    "_WDRRewardHelper__onWDRCompensationScreenClosed", 
    "_WDRRewardHelper__otgCtrl", 
    "_WDRRewardHelper__processWDRBranchSelection", 
    "_WDRRewardHelper__processWDRCompensation", 
    "_WDRRewardHelper__requestWDRCompensation", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__exitWDRFlow

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRBranchReceived

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRBranchRequestError

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRBranchSelectionClosed

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRCompensationRequestError

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRCompensationScreenClosed

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__processWDRBranchSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__processWDRCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__requestWDRCompensation

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper.process

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

### one_time_gift.gui.shared.wdr_reward_helper._logger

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

### one_time_gift.gui.shared.wdr_reward_helper.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.shared.wdr_reward_helper.pushOTGErrorNotificationFromCode

- Kind: function
- Signature: (errStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- one_time_gift.gui.shared.wdr_reward_helper.BranchListType — INHERITS → enum.Enum (Runtime class __bases__)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__exitWDRFlow (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRBranchRequestError (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRBranchSelectionClosed (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRCompensationRequestError (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRCompensationScreenClosed (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__processWDRBranchSelection (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__processWDRCompensation (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__requestWDRCompensation (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper.process (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.shared.wdr_reward_helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- one_time_gift.gui.shared.wdr_reward_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.shared.wdr_reward_helper — IMPORTS → logging (Runtime module namespace reference)
- one_time_gift.gui.shared.wdr_reward_helper — IMPORTS → one_time_gift.gui.shared.event_dispatcher (Runtime module namespace reference)
- one_time_gift.gui.shared.wdr_reward_helper — IMPORTS → one_time_gift.gui.shared.processors (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:53Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 51 relationships.
