# gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip runtime API

- Module: gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:17Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ISeniorityAwardsController", 
    "R", 
    "SeniorityAwardsTooltip", 
    "SeniorityAwardsTooltipModel", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "completedQuests", 
      "regexp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SeniorityAwardsTooltip__seniorityAwardsCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltip._onLoading

- Kind: method
- Signature: (self, category, maxCategory, years)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltip", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "category", 
      "maxCategory", 
      "years"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/tooltip/seniority_awards_tooltip.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltip"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getCategories", 
    "getCategoriesType", 
    "getCategory", 
    "getMaxCategory", 
    "getYears", 
    "setCategories", 
    "setCategory", 
    "setMaxCategory", 
    "setYears"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_tooltip_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.getCategories

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_tooltip_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.getCategoriesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_tooltip_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.getCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.getMaxCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.getYears

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.setCategories

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_tooltip_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.setCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.setMaxCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_tooltip_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.setYears

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_tooltip_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings"
}

### gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ISeniorityAwardsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.getCategories (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.getCategoriesType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.getCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.getMaxCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.getYears (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.setCategories (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.setCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.setMaxCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel.setYears (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltip — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltip — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.SeniorityAwardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.tooltip.seniority_awards_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:17Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 75 relationships.
