# web.client_web_api.seniority_awards runtime API

- Module: web.client_web_api.seniority_awards
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:24Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### web.client_web_api.seniority_awards

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "C2WHandler", 
    "ISeniorityAwardsController", 
    "SeniorityAwardsEventHandler", 
    "absolute_import", 
    "c2w", 
    "dependency"
  ]
}

### web.client_web_api.seniority_awards.C2WHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.client_web_api.seniority_awards.C2WHandler._C2WHandler__cachePrevious

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.C2WHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eTime", 
      "eType", 
      "eData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.seniority_awards.C2WHandler._C2WHandler__hashedEvent

- Kind: method
- Signature: (webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "webEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.seniority_awards.C2WHandler._C2WHandler__isDuplicate

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.C2WHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eTime", 
      "eType", 
      "eData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.seniority_awards.C2WHandler._sendWebEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.C2WHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.seniority_awards.C2WHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.seniority_awards.C2WHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.seniority_awards.C2WHandler.preventIdentical

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.C2WHandler"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController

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

### web.client_web_api.seniority_awards.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController", 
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

### web.client_web_api.seniority_awards.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController", 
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

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController", 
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

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController", 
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

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController", 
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

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController", 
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

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController", 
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

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController", 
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

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController", 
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

### web.client_web_api.seniority_awards.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController", 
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

### web.client_web_api.seniority_awards.ISeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.ISeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

### web.client_web_api.seniority_awards.SeniorityAwardsEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SeniorityAwardsEventHandler__seniorityAwardsCtrl", 
    "_SeniorityAwardsEventHandler__seniorityAwardsVehicleSelectionUpdated", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.seniority_awards.SeniorityAwardsEventHandler._SeniorityAwardsEventHandler__seniorityAwardsVehicleSelectionUpdated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.SeniorityAwardsEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.client_web_api.seniority_awards.SeniorityAwardsEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.SeniorityAwardsEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/seniority_awards/__init__.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.seniority_awards.SeniorityAwardsEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.seniority_awards.SeniorityAwardsEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/seniority_awards/__init__.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.seniority_awards.c2w

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "preventIdentical"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 77, 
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

- web.client_web_api.seniority_awards.C2WHandler — DECLARES_METHOD → web.client_web_api.seniority_awards.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.seniority_awards.C2WHandler — DECLARES_METHOD → web.client_web_api.seniority_awards.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.seniority_awards.C2WHandler — DECLARES_METHOD → web.client_web_api.seniority_awards.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.seniority_awards.C2WHandler — DECLARES_METHOD → web.client_web_api.seniority_awards.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.seniority_awards.C2WHandler — DECLARES_METHOD → web.client_web_api.seniority_awards.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.seniority_awards.C2WHandler — DECLARES_METHOD → web.client_web_api.seniority_awards.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.seniority_awards.C2WHandler — DECLARES_PROPERTY → web.client_web_api.seniority_awards.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.seniority_awards.C2WHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.client_web_api.seniority_awards.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.client_web_api.seniority_awards.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.client_web_api.seniority_awards.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.client_web_api.seniority_awards.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.client_web_api.seniority_awards.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.client_web_api.seniority_awards.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.client_web_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.client_web_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.client_web_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.client_web_api.seniority_awards.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.config (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.client_web_api.seniority_awards.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.client_web_api.seniority_awards.SeniorityAwardsEventHandler — DECLARES_METHOD → web.client_web_api.seniority_awards.SeniorityAwardsEventHandler._SeniorityAwardsEventHandler__seniorityAwardsVehicleSelectionUpdated (Runtime class dictionary)
- web.client_web_api.seniority_awards.SeniorityAwardsEventHandler — DECLARES_METHOD → web.client_web_api.seniority_awards.SeniorityAwardsEventHandler.fini (Runtime class dictionary)
- web.client_web_api.seniority_awards.SeniorityAwardsEventHandler — DECLARES_METHOD → web.client_web_api.seniority_awards.SeniorityAwardsEventHandler.init (Runtime class dictionary)
- web.client_web_api.seniority_awards.SeniorityAwardsEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.seniority_awards — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:24Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 49 relationships.
