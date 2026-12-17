# gui.impl.lobby.challenges.views_helpers runtime API

- Module: gui.impl.lobby.challenges.views_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:09Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### gui.impl.lobby.challenges.views_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CHALLENGE_MIN_VEHICLE_LEVEL", 
    "ChallengeMissionUIDataPacker", 
    "ChallengeQuestModel", 
    "ChallengeState", 
    "IChallengesController", 
    "IItemsCache", 
    "REQ_CRITERIA", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "first", 
    "getChallengeState", 
    "getSuitableVehicles", 
    "parseChallengeQuestId", 
    "typing", 
    "updateChallengeModel"
  ]
}

### gui.impl.lobby.challenges.views_helpers.CHALLENGE_MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusPacker", 
    "_packBonuses", 
    "_packPostBattleConds", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

### gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker._getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker._packBonuses

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker._packPostBattleConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_initialize", 
    "getAllowedCompletions", 
    "getAttempts", 
    "getChallengeID", 
    "getChallengeName", 
    "getCompletedMissions", 
    "getCompletions", 
    "getCurrencyType", 
    "getExpireTime", 
    "getIsEnoughMoney", 
    "getIsNew", 
    "getMainRewardType", 
    "getMissions", 
    "getMissionsType", 
    "getPriority", 
    "getRemainingAttempts", 
    "getRemainingFreeRestarts", 
    "getRestartCost", 
    "getState", 
    "getTotalMissions", 
    "getType", 
    "setAllowedCompletions", 
    "setAttempts", 
    "setChallengeID", 
    "setChallengeName", 
    "setCompletedMissions", 
    "setCompletions", 
    "setCurrencyType", 
    "setExpireTime", 
    "setIsEnoughMoney", 
    "setIsNew", 
    "setMainRewardType", 
    "setMissions", 
    "setPriority", 
    "setRemainingAttempts", 
    "setRemainingFreeRestarts", 
    "setRestartCost", 
    "setState", 
    "setTotalMissions", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getAllowedCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getAttempts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getChallengeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getChallengeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getCompletedMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getCurrencyType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getExpireTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getIsEnoughMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getMainRewardType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getMissionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getRemainingAttempts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getRemainingFreeRestarts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getRestartCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getTotalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setAllowedCompletions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setAttempts

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setChallengeID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setChallengeName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setCompletedMissions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setCompletions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setCurrencyType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setExpireTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setIsEnoughMoney

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setMainRewardType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setMissions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setPriority

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setRemainingAttempts

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setRemainingFreeRestarts

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setRestartCost

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setTotalMissions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_quest_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.ChallengeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "FAILED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.activateChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.activeChallengeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.availableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.challengesAvailableForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getChallenge

- Kind: method
- Signature: (self, challengeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getChallengeProgress

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getNearestChallengeFinishTime

- Kind: method
- Signature: (self, challenges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenges"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getSoonEndingChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getSoonEndingChallengesForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getSortedChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getTimeToNearestChallengeEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getTimeToUpdateAvailableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.isChallengeCompleted

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.isEnoughMoneyForRestart

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.iterChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.restartChallenge

- Kind: method
- Signature: (self, challengeID, isFree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "challengeID", 
      "isFree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.surrenderChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IChallengesController.systemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

### gui.impl.lobby.challenges.views_helpers.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.challenges.views_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IItemsCache"
}

### gui.impl.lobby.challenges.views_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IItemsCache"
}

### gui.impl.lobby.challenges.views_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IItemsCache"
}

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.getChallengeState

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

### gui.impl.lobby.challenges.views_helpers.getSuitableVehicles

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

### gui.impl.lobby.challenges.views_helpers.parseChallengeQuestId

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/views_helpers.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.views_helpers.updateChallengeModel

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker._packBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker._packPostBattleConds (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker.pack (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker — INHERITS → gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel._initialize (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getAllowedCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getAttempts (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getChallengeID (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getChallengeName (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getCompletedMissions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getCurrencyType (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getExpireTime (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getIsEnoughMoney (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getMainRewardType (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getMissions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getMissionsType (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getPriority (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getRemainingAttempts (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getRemainingFreeRestarts (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getRestartCost (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getState (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getTotalMissions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getType (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setAllowedCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setAttempts (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setChallengeID (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setChallengeName (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setCompletedMissions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setCurrencyType (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setExpireTime (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setIsEnoughMoney (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setMainRewardType (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setMissions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setPriority (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setRemainingAttempts (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setRemainingFreeRestarts (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setRestartCost (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setState (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setTotalMissions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setType (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.challenges.views_helpers.ChallengeState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.getChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.challenges.views_helpers.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.challenges.views_helpers.IChallengesController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.challenges.views_helpers.IChallengesController.systemConfig (Runtime property descriptor)
- gui.impl.lobby.challenges.views_helpers.IChallengesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.challenges.views_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.challenges.views_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.challenges.views_helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.challenges.views_helpers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.challenges.views_helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.challenges.views_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.challenges.views_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.challenges.views_helpers — IMPORTS → constants (Runtime module namespace reference)
- gui.impl.lobby.challenges.views_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.challenges.views_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:09Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 86 relationships.
