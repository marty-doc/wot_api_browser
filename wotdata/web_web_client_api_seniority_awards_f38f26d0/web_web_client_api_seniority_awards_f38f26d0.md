# web.web_client_api.seniority_awards runtime API

- Module: web.web_client_api.seniority_awards
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:37Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### web.web_client_api.seniority_awards

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ISeniorityAwardsController", 
    "OpenSeniorityAwardsWebApi", 
    "SeniorityAwardsWebApi", 
    "W2CSchema", 
    "absolute_import", 
    "dependency", 
    "showSeniorityVehicleSelectionFlow", 
    "w2c", 
    "w2capi"
  ]
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController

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

### web.web_client_api.seniority_awards.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController", 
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

### web.web_client_api.seniority_awards.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController", 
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

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController", 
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

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController", 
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

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController", 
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

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController", 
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

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController", 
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

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController", 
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

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController", 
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

### web.web_client_api.seniority_awards.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController", 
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

### web.web_client_api.seniority_awards.ISeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.ISeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

### web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "showSeniorityVehicleSelectionWindow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi.showSeniorityVehicleSelectionWindow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.seniority_awards.SeniorityAwardsWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SeniorityAwardsWebApi__seniorityAwardsCtrl", 
    "getHandlers", 
    "isVehicleSelectionAvailable", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.seniority_awards.SeniorityAwardsWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.seniority_awards.SeniorityAwardsWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.seniority_awards.SeniorityAwardsWebApi.isVehicleSelectionAvailable

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.seniority_awards.SeniorityAwardsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.seniority_awards.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.seniority_awards.showSeniorityVehicleSelectionFlow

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

### web.web_client_api.seniority_awards.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.seniority_awards.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "key", 
      "finiHandlerName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 383, 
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

- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.web_client_api.seniority_awards.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.web_client_api.seniority_awards.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.web_client_api.seniority_awards.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.web_client_api.seniority_awards.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.web_client_api.seniority_awards.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.web_client_api.seniority_awards.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.web_client_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.web_client_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.web_client_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_METHOD → web.web_client_api.seniority_awards.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.config (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — DECLARES_PROPERTY → web.web_client_api.seniority_awards.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi — DECLARES_METHOD → web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi.showSeniorityVehicleSelectionWindow (Runtime class dictionary)
- web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.seniority_awards.SeniorityAwardsWebApi — DECLARES_METHOD → web.web_client_api.seniority_awards.SeniorityAwardsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.seniority_awards.SeniorityAwardsWebApi — DECLARES_METHOD → web.web_client_api.seniority_awards.SeniorityAwardsWebApi.isVehicleSelectionAvailable (Runtime class dictionary)
- web.web_client_api.seniority_awards.SeniorityAwardsWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.seniority_awards.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.seniority_awards — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:37Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 43 relationships.
