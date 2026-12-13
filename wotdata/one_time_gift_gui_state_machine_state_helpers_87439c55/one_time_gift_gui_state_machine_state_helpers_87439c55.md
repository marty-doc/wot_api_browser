# one_time_gift.gui.state_machine.state_helpers runtime API

- Module: one_time_gift.gui.state_machine.state_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:54Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### one_time_gift.gui.state_machine.state_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BranchListType", 
    "IOneTimeGiftController", 
    "absolute_import", 
    "areAdditionalRewardsAvailable", 
    "canReceiveRewards", 
    "dependency", 
    "getAvailabilityError", 
    "isCollectorsCompensationReceived", 
    "isFullListBranchReceived", 
    "isFullListPurchased", 
    "isNewbie", 
    "isNewbieBranchReceived", 
    "isNewbieListPurchased", 
    "typing"
  ]
}

### one_time_gift.gui.state_machine.state_helpers.BranchListType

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

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController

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

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.canReceiveBaseOTGRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.canReceiveWDRRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.enterOTGStateMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getAvailabilityError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getBranchById

- Kind: method
- Signature: (self, branchId, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getBranchesSortedForNation

- Kind: method
- Signature: (self, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getHoStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getNotificationReminderTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getNotificationTriggerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getRemindBattlesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getWDRShopCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.introShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isAdditionalRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isBattlesReminderPending

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isBranchListPurchased

- Kind: method
- Signature: (self, branchListType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isCollectorsCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isFullListBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isLoginPopupHandled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isNewbieBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isPlayerNewbie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isSimplifiedOtg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isWDRBranchCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isWDRBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.onEntryPointClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.onShowInfoClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.onViewError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

### one_time_gift.gui.state_machine.state_helpers.areAdditionalRewardsAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.state_machine.state_helpers.canReceiveRewards

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.state_machine.state_helpers.getAvailabilityError

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.state_machine.state_helpers.isCollectorsCompensationReceived

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.state_machine.state_helpers.isFullListBranchReceived

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.state_machine.state_helpers.isFullListPurchased

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.state_machine.state_helpers.isNewbie

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.state_machine.state_helpers.isNewbieBranchReceived

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.state_machine.state_helpers.isNewbieListPurchased

- Kind: function
- Signature: (*args, **kwargs)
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

- one_time_gift.gui.state_machine.state_helpers.BranchListType — INHERITS → enum.Enum (Runtime class __bases__)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.state_machine.state_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.state_machine.state_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:54Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 37 relationships.
