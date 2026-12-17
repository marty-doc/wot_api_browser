# gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip runtime API

- Module: gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:31Z
- Symbols: 126
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ChallengeMissionUIDataPacker", 
    "ChallengesBannerTooltip", 
    "ChallengesBannerTooltipModel", 
    "IChallengesController", 
    "IEventsCache", 
    "R", 
    "TIME_BEFORE_END_OF_EXPIRATION", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker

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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker._getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker._packBonuses

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker._packPostBattleConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ChallengesBannerTooltip__challenges", 
    "_ChallengesBannerTooltip__eventsCache", 
    "_ChallengesBannerTooltip__fillInfo", 
    "_ChallengesBannerTooltip__getTimer", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._ChallengesBannerTooltip__fillInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/challenges_banner_tooltip.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._ChallengesBannerTooltip__getTimer

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/challenges_banner_tooltip.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/challenges_banner_tooltip.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/challenges_banner_tooltip.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getChallengeName", 
    "getCompletedMissions", 
    "getMissionType", 
    "getRemainingAttempts", 
    "getTime", 
    "getTotalMissions", 
    "mission", 
    "setChallengeName", 
    "setCompletedMissions", 
    "setRemainingAttempts", 
    "setTime", 
    "setTotalMissions"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/challenges_banner_tooltip_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getChallengeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/challenges_banner_tooltip_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getCompletedMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/challenges_banner_tooltip_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getMissionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/challenges_banner_tooltip_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getRemainingAttempts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/challenges_banner_tooltip_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/challenges_banner_tooltip_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getTotalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/challenges_banner_tooltip_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.mission

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setChallengeName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/challenges_banner_tooltip_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setCompletedMissions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/challenges_banner_tooltip_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setRemainingAttempts

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/challenges_banner_tooltip_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/challenges_banner_tooltip_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setTotalMissions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/challenges_banner_tooltip_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController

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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.activateChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.activeChallengeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.availableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.challengesAvailableForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getChallenge

- Kind: method
- Signature: (self, challengeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getChallengeProgress

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getNearestChallengeFinishTime

- Kind: method
- Signature: (self, challenges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getSoonEndingChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getSoonEndingChallengesForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getSortedChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getTimeToNearestChallengeEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getTimeToUpdateAvailableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.isChallengeCompleted

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.isEnoughMoneyForRestart

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.iterChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.restartChallenge

- Kind: method
- Signature: (self, challengeID, isFree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.surrenderChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.systemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.TIME_BEFORE_END_OF_EXPIRATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl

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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings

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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings", 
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

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker._packBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker._packPostBattleConds (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker.pack (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker — INHERITS → gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getChallengeName (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getCompletedMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getMissionType (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getRemainingAttempts (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getTotalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setChallengeName (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setCompletedMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setRemainingAttempts (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setTotalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.mission (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._ChallengesBannerTooltip__fillInfo (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._ChallengesBannerTooltip__getTimer (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.systemConfig (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:31Z | runtime_introspection | Read-only REPL inventory: 126 symbols and 127 relationships.
