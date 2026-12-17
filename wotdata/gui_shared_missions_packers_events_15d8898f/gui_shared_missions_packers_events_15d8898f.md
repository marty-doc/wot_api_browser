# gui.shared.missions.packers.events runtime API

- Module: gui.shared.missions.packers.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:29Z
- Symbols: 181
- Resources: 0

## Runtime symbols

### gui.shared.missions.packers.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "BattleQuestUIDataPacker", 
    "BonusConditionPacker", 
    "CONDITION_GROUP_AND", 
    "ChallengeMissionModel", 
    "ChallengeMissionUIDataPacker", 
    "ChallengePostBattleConditionPacker", 
    "ChallengesAwardManager", 
    "CurtailingAwardsComposer", 
    "DAILY_QUEST_AWARDS_COUNT", 
    "DECORATION_SIZES", 
    "DEFAULT_AWARDS_COUNT", 
    "DailyEpicQuestUIDataPacker", 
    "DailyQuestModel", 
    "DailyQuestUIDataPacker", 
    "EventStatus", 
    "EventUIDataPacker", 
    "IEventsCache", 
    "PostBattleConditionPacker", 
    "PreformattedConditionModel", 
    "PrivateMissionUIDataPacker", 
    "QuestModel", 
    "SoftException", 
    "TokenUIDataPacker", 
    "WeeklyQuestModel", 
    "WeeklyQuestUIDataPacker", 
    "_logger", 
    "absolute_import", 
    "additionalRewardsBonusPacker", 
    "constants", 
    "dependency", 
    "findFirstConditionModel", 
    "getChallengesBonusPacker", 
    "getDailyEpicQuestToken", 
    "getDefaultBonusPacker", 
    "getDefaultPreformattedConditionModel", 
    "getEventUIDataPacker", 
    "getMissionInfoData", 
    "isDailyEpicReward", 
    "isDailyQuest", 
    "isPremium", 
    "isWeeklyQuest", 
    "logging", 
    "packBonusModelAndTooltipData", 
    "packMissionsBonusModelAndTooltipData", 
    "packQuestBonusModel", 
    "packQuestBonusModelAndTooltipData", 
    "preformatEventBonuses", 
    "typing"
  ]
}

### gui.shared.missions.packers.events.AWARDS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.missions.packers.events.BattleQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusPacker", 
    "_packBonusConds", 
    "_packBonuses", 
    "_packDefaultConds", 
    "_packModel", 
    "_packPostBattleConds", 
    "getTooltipData", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.EventUIDataPacker"
  ]
}

### gui.shared.missions.packers.events.BattleQuestUIDataPacker._getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.BattleQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.BattleQuestUIDataPacker._packBonusConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.BattleQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.BattleQuestUIDataPacker._packBonuses

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.BattleQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.BattleQuestUIDataPacker._packDefaultConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.BattleQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.BattleQuestUIDataPacker._packModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.BattleQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.BattleQuestUIDataPacker._packPostBattleConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.BattleQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.BattleQuestUIDataPacker.getTooltipData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.BattleQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.BattleQuestUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.BattleQuestUIDataPacker", 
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
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.BonusConditionPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_convertConditionIntoPreFormattedCondition", 
    "_pack", 
    "packWithPostBattleCondCheck"
  ], 
  "bases": [
    "gui.shared.missions.packers.conditions.UIConditionPacker"
  ]
}

### gui.shared.missions.packers.events.BonusConditionPacker._convertConditionIntoPreFormattedCondition

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.BonusConditionPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/conditions.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.BonusConditionPacker._pack

- Kind: method
- Signature: (self, event, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.BonusConditionPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/conditions.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.BonusConditionPacker.packWithPostBattleCondCheck

- Kind: method
- Signature: (self, event, model, isPostBattleConditionPresent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.BonusConditionPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "event", 
      "model", 
      "isPostBattleConditionPresent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/conditions.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.CONDITION_GROUP_AND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.events.ChallengeMissionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "setBonuses"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.quest_model.QuestModel"
  ]
}

### gui.shared.missions.packers.events.ChallengeMissionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengeMissionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/challenge_mission_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.ChallengeMissionModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengeMissionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/challenge_mission_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.ChallengeMissionModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengeMissionModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/challenge_mission_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.ChallengeMissionModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengeMissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/challenge_mission_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.ChallengeMissionUIDataPacker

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

### gui.shared.missions.packers.events.ChallengeMissionUIDataPacker._getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengeMissionUIDataPacker", 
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

### gui.shared.missions.packers.events.ChallengeMissionUIDataPacker._packBonuses

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengeMissionUIDataPacker", 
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

### gui.shared.missions.packers.events.ChallengeMissionUIDataPacker._packPostBattleConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengeMissionUIDataPacker", 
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

### gui.shared.missions.packers.events.ChallengeMissionUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengeMissionUIDataPacker", 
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

### gui.shared.missions.packers.events.ChallengePostBattleConditionPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.missions.packers.conditions.PostBattleConditionPacker"
  ]
}

### gui.shared.missions.packers.events.ChallengesAwardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AwardsManager__bonusesLayout", 
    "composeBonuses", 
    "composeVisibleBonuses", 
    "finalize", 
    "hideInvisible", 
    "init", 
    "sortBonuses", 
    "sortMergeBonuses", 
    "sortVisibleBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.missions.packers.events.ChallengesAwardManager.composeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengesAwardManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "rewards", 
      "ctx", 
      "reverse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.ChallengesAwardManager.composeVisibleBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengesAwardManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "rewards", 
      "ctx", 
      "reverse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.ChallengesAwardManager.finalize

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengesAwardManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.ChallengesAwardManager.hideInvisible

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengesAwardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.ChallengesAwardManager.init

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengesAwardManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.ChallengesAwardManager.sortBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengesAwardManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonuses", 
      "reverse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.ChallengesAwardManager.sortMergeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengesAwardManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonuses", 
      "reverse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.ChallengesAwardManager.sortVisibleBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.ChallengesAwardManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonuses", 
      "reverse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.CurtailingAwardsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getShortBonusesData", 
    "_isMergeAllow", 
    "_packBonus", 
    "_packBonuses", 
    "_packMergedBonuses", 
    "getShortBonusesData"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.QuestsBonusComposer"
  ]
}

### gui.shared.missions.packers.events.CurtailingAwardsComposer._getShortBonusesData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "preformattedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.CurtailingAwardsComposer._isMergeAllow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.CurtailingAwardsComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.CurtailingAwardsComposer._packBonuses

- Kind: method
- Signature: (self, preformattedBonuses, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "preformattedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.CurtailingAwardsComposer._packMergedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mergedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.CurtailingAwardsComposer.getShortBonusesData

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.DAILY_QUEST_AWARDS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.missions.packers.events.DECORATION_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BONUS", 
    "CARDS", 
    "DAILY", 
    "DETAILS", 
    "DISCOUNT", 
    "MARATHON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.missions.packers.events.DEFAULT_AWARDS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.missions.packers.events.DailyEpicQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_packBonusConds", 
    "_packModel", 
    "eventsCache"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.TokenUIDataPacker"
  ]
}

### gui.shared.missions.packers.events.DailyEpicQuestUIDataPacker._packBonusConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.DailyEpicQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.DailyEpicQuestUIDataPacker._packModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.DailyEpicQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.DailyQuestModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.quest_model.QuestModel"
  ]
}

### gui.shared.missions.packers.events.DailyQuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.DailyQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/daily_quest_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.DailyQuestModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.DailyQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/daily_quest_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.DailyQuestModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.DailyQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/daily_quest_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.DailyQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_resolveQuestIcon", 
    "eventsCache", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

### gui.shared.missions.packers.events.DailyQuestUIDataPacker._resolveQuestIcon

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.DailyQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.DailyQuestUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.DailyQuestUIDataPacker", 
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
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.EventStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "DONE", 
    "LOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.missions.packers.events.EventUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getStatus", 
    "_packEvent", 
    "_packModel", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.missions.packers.events.EventUIDataPacker._getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.EventUIDataPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.EventUIDataPacker._packEvent

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.EventUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.EventUIDataPacker._packModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.EventUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.EventUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.EventUIDataPacker", 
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
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.IEventsCache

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

### gui.shared.missions.packers.events.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.events.IEventsCache"
}

### gui.shared.missions.packers.events.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.events.IEventsCache"
}

### gui.shared.missions.packers.events.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.events.IEventsCache"
}

### gui.shared.missions.packers.events.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.events.IEventsCache"
}

### gui.shared.missions.packers.events.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.IEventsCache", 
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

### gui.shared.missions.packers.events.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.events.IEventsCache"
}

### gui.shared.missions.packers.events.PostBattleConditionPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_convertConditionIntoPreFormattedCondition", 
    "_pack", 
    "getPlayBattleCondition", 
    "packDefaultCondition"
  ], 
  "bases": [
    "gui.shared.missions.packers.conditions.UIConditionPacker"
  ]
}

### gui.shared.missions.packers.events.PostBattleConditionPacker._convertConditionIntoPreFormattedCondition

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PostBattleConditionPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/conditions.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PostBattleConditionPacker._pack

- Kind: method
- Signature: (self, event, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PostBattleConditionPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/conditions.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PostBattleConditionPacker.getPlayBattleCondition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PostBattleConditionPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "packer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/conditions.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PostBattleConditionPacker.packDefaultCondition

- Kind: method
- Signature: (cls, event, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PostBattleConditionPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "event", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/conditions.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getCurrent", 
    "getDescrData", 
    "getEarned", 
    "getIconKey", 
    "getProgressType", 
    "getSortKey", 
    "getTitleData", 
    "getTotal", 
    "setCurrent", 
    "setDescrData", 
    "setEarned", 
    "setIconKey", 
    "setProgressType", 
    "setSortKey", 
    "setTitleData", 
    "setTotal"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel"
  ]
}

### gui.shared.missions.packers.events.PreformattedConditionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.getCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.getDescrData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.getEarned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.getIconKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.getProgressType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.getSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.getTitleData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.getTotal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.setCurrent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.setDescrData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.setEarned

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.setIconKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.setProgressType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.setSortKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.setTitleData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PreformattedConditionModel.setTotal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.PrivateMissionUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.missions.packers.events.EventUIDataPacker"
  ]
}

### gui.shared.missions.packers.events.QuestModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "bonusCondition", 
    "getBonusConditionType", 
    "getBonuses", 
    "getBonusesType", 
    "getPostBattleConditionType", 
    "getPreBattleConditionType", 
    "postBattleCondition", 
    "preBattleCondition", 
    "setBonuses"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.event_model.EventModel"
  ]
}

### gui.shared.missions.packers.events.QuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.QuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/quest_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.QuestModel.bonusCondition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.events.QuestModel"
}

### gui.shared.missions.packers.events.QuestModel.getBonusConditionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.QuestModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/quest_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.QuestModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.QuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/quest_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.QuestModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.QuestModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/quest_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.QuestModel.getPostBattleConditionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.QuestModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/quest_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.QuestModel.getPreBattleConditionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.QuestModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/quest_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.QuestModel.postBattleCondition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.events.QuestModel"
}

### gui.shared.missions.packers.events.QuestModel.preBattleCondition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.events.QuestModel"
}

### gui.shared.missions.packers.events.QuestModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.QuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/quest_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.shared.missions.packers.events.TokenUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.EventUIDataPacker"
  ]
}

### gui.shared.missions.packers.events.TokenUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.TokenUIDataPacker", 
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
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.WeeklyQuestModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.quest_model.QuestModel"
  ]
}

### gui.shared.missions.packers.events.WeeklyQuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.WeeklyQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/weekly_quest_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.WeeklyQuestModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.WeeklyQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/weekly_quest_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.WeeklyQuestModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.WeeklyQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/weekly_quest_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.WeeklyQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "eventsCache", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

### gui.shared.missions.packers.events.WeeklyQuestUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.events.WeeklyQuestUIDataPacker", 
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
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.shared.missions.packers.events.additionalRewardsBonusPacker

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "quest", 
      "packer", 
      "sortKey"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.findFirstConditionModel

- Kind: function
- Signature: (root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "root"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.getChallengesBonusPacker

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
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.getDailyEpicQuestToken

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.getDefaultBonusPacker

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
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.getDefaultPreformattedConditionModel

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
    "filename": "scripts/client/gui/shared/missions/packers/conditions.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.getEventUIDataPacker

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.getMissionInfoData

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/missions_helper.py", 
    "first_line": 2061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.isDailyEpicReward

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.isDailyQuest

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.isPremium

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.isWeeklyQuest

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "bonuses", 
      "bonusModelsList", 
      "tooltipData", 
      "packer", 
      "showAttachmentsSets"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/view_helpers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.packMissionsBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "bonuses", 
      "packer", 
      "model", 
      "tooltipData", 
      "sortKey"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.packQuestBonusModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "quest", 
      "packer", 
      "array", 
      "sortKey"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.packQuestBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "packer", 
      "array", 
      "quest", 
      "tooltipData", 
      "questBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.missions.packers.events.preformatEventBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "bonusFormatter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer>"
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 241, 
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

- gui.shared.missions.packers.events.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.missions.packers.events.BattleQuestUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.BattleQuestUIDataPacker._getBonusPacker (Runtime class dictionary)
- gui.shared.missions.packers.events.BattleQuestUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.BattleQuestUIDataPacker._packBonusConds (Runtime class dictionary)
- gui.shared.missions.packers.events.BattleQuestUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.BattleQuestUIDataPacker._packBonuses (Runtime class dictionary)
- gui.shared.missions.packers.events.BattleQuestUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.BattleQuestUIDataPacker._packDefaultConds (Runtime class dictionary)
- gui.shared.missions.packers.events.BattleQuestUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.BattleQuestUIDataPacker._packModel (Runtime class dictionary)
- gui.shared.missions.packers.events.BattleQuestUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.BattleQuestUIDataPacker._packPostBattleConds (Runtime class dictionary)
- gui.shared.missions.packers.events.BattleQuestUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.BattleQuestUIDataPacker.getTooltipData (Runtime class dictionary)
- gui.shared.missions.packers.events.BattleQuestUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.BattleQuestUIDataPacker.pack (Runtime class dictionary)
- gui.shared.missions.packers.events.BattleQuestUIDataPacker — INHERITS → gui.shared.missions.packers.events.EventUIDataPacker (Runtime class __bases__)
- gui.shared.missions.packers.events.BonusConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.events.BonusConditionPacker._convertConditionIntoPreFormattedCondition (Runtime class dictionary)
- gui.shared.missions.packers.events.BonusConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.events.BonusConditionPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.events.BonusConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.events.BonusConditionPacker.packWithPostBattleCondCheck (Runtime class dictionary)
- gui.shared.missions.packers.events.BonusConditionPacker — INHERITS → gui.shared.missions.packers.conditions.UIConditionPacker (Runtime class __bases__)
- gui.shared.missions.packers.events.ChallengeMissionModel — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengeMissionModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengeMissionModel — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengeMissionModel.getBonuses (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengeMissionModel — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengeMissionModel.getBonusesType (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengeMissionModel — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengeMissionModel.setBonuses (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengeMissionModel — INHERITS → gui.impl.gen.view_models.common.missions.quest_model.QuestModel (Runtime class __bases__)
- gui.shared.missions.packers.events.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengeMissionUIDataPacker._getBonusPacker (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengeMissionUIDataPacker._packBonuses (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengeMissionUIDataPacker._packPostBattleConds (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengeMissionUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengeMissionUIDataPacker.pack (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengeMissionUIDataPacker — INHERITS → gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- gui.shared.missions.packers.events.ChallengePostBattleConditionPacker — INHERITS → gui.shared.missions.packers.conditions.PostBattleConditionPacker (Runtime class __bases__)
- gui.shared.missions.packers.events.ChallengesAwardManager — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengesAwardManager.composeBonuses (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengesAwardManager — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengesAwardManager.composeVisibleBonuses (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengesAwardManager — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengesAwardManager.finalize (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengesAwardManager — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengesAwardManager.hideInvisible (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengesAwardManager — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengesAwardManager.init (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengesAwardManager — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengesAwardManager.sortBonuses (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengesAwardManager — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengesAwardManager.sortMergeBonuses (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengesAwardManager — DECLARES_METHOD → gui.shared.missions.packers.events.ChallengesAwardManager.sortVisibleBonuses (Runtime class dictionary)
- gui.shared.missions.packers.events.ChallengesAwardManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.events.CurtailingAwardsComposer — DECLARES_METHOD → gui.shared.missions.packers.events.CurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- gui.shared.missions.packers.events.CurtailingAwardsComposer — DECLARES_METHOD → gui.shared.missions.packers.events.CurtailingAwardsComposer._isMergeAllow (Runtime class dictionary)
- gui.shared.missions.packers.events.CurtailingAwardsComposer — DECLARES_METHOD → gui.shared.missions.packers.events.CurtailingAwardsComposer._packBonus (Runtime class dictionary)
- gui.shared.missions.packers.events.CurtailingAwardsComposer — DECLARES_METHOD → gui.shared.missions.packers.events.CurtailingAwardsComposer._packBonuses (Runtime class dictionary)
- gui.shared.missions.packers.events.CurtailingAwardsComposer — DECLARES_METHOD → gui.shared.missions.packers.events.CurtailingAwardsComposer._packMergedBonuses (Runtime class dictionary)
- gui.shared.missions.packers.events.CurtailingAwardsComposer — DECLARES_METHOD → gui.shared.missions.packers.events.CurtailingAwardsComposer.getShortBonusesData (Runtime class dictionary)
- gui.shared.missions.packers.events.CurtailingAwardsComposer — INHERITS → gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- gui.shared.missions.packers.events.DECORATION_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.missions.packers.events.DailyEpicQuestUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.DailyEpicQuestUIDataPacker._packBonusConds (Runtime class dictionary)
- gui.shared.missions.packers.events.DailyEpicQuestUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.DailyEpicQuestUIDataPacker._packModel (Runtime class dictionary)
- gui.shared.missions.packers.events.DailyEpicQuestUIDataPacker — INHERITS → gui.shared.missions.packers.events.TokenUIDataPacker (Runtime class __bases__)
- gui.shared.missions.packers.events.DailyQuestModel — DECLARES_METHOD → gui.shared.missions.packers.events.DailyQuestModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.events.DailyQuestModel — DECLARES_METHOD → gui.shared.missions.packers.events.DailyQuestModel.getIcon (Runtime class dictionary)
- gui.shared.missions.packers.events.DailyQuestModel — DECLARES_METHOD → gui.shared.missions.packers.events.DailyQuestModel.setIcon (Runtime class dictionary)
- gui.shared.missions.packers.events.DailyQuestModel — INHERITS → gui.impl.gen.view_models.common.missions.quest_model.QuestModel (Runtime class __bases__)
- gui.shared.missions.packers.events.DailyQuestUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.DailyQuestUIDataPacker._resolveQuestIcon (Runtime class dictionary)
- gui.shared.missions.packers.events.DailyQuestUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.DailyQuestUIDataPacker.pack (Runtime class dictionary)
- gui.shared.missions.packers.events.DailyQuestUIDataPacker — INHERITS → gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- gui.shared.missions.packers.events.EventStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.missions.packers.events.EventUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.EventUIDataPacker._getStatus (Runtime class dictionary)
- gui.shared.missions.packers.events.EventUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.EventUIDataPacker._packEvent (Runtime class dictionary)
- gui.shared.missions.packers.events.EventUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.EventUIDataPacker._packModel (Runtime class dictionary)
- gui.shared.missions.packers.events.EventUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.EventUIDataPacker.pack (Runtime class dictionary)
- gui.shared.missions.packers.events.EventUIDataPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.clear (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.fini (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.init (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.start (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.stop (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.events.IEventsCache.update (Runtime class dictionary)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_PROPERTY → gui.shared.missions.packers.events.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_PROPERTY → gui.shared.missions.packers.events.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_PROPERTY → gui.shared.missions.packers.events.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_PROPERTY → gui.shared.missions.packers.events.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.missions.packers.events.IEventsCache — DECLARES_PROPERTY → gui.shared.missions.packers.events.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.missions.packers.events.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.events.PostBattleConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.events.PostBattleConditionPacker._convertConditionIntoPreFormattedCondition (Runtime class dictionary)
- gui.shared.missions.packers.events.PostBattleConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.events.PostBattleConditionPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.events.PostBattleConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.events.PostBattleConditionPacker.getPlayBattleCondition (Runtime class dictionary)
- gui.shared.missions.packers.events.PostBattleConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.events.PostBattleConditionPacker.packDefaultCondition (Runtime class dictionary)
- gui.shared.missions.packers.events.PostBattleConditionPacker — INHERITS → gui.shared.missions.packers.conditions.UIConditionPacker (Runtime class __bases__)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.getCurrent (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.getDescrData (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.getEarned (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.getIconKey (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.getProgressType (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.getSortKey (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.getTitleData (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.getTotal (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.setCurrent (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.setDescrData (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.setEarned (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.setIconKey (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.setProgressType (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.setSortKey (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.setTitleData (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.events.PreformattedConditionModel.setTotal (Runtime class dictionary)
- gui.shared.missions.packers.events.PreformattedConditionModel — INHERITS → gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel (Runtime class __bases__)
- gui.shared.missions.packers.events.PrivateMissionUIDataPacker — INHERITS → gui.shared.missions.packers.events.EventUIDataPacker (Runtime class __bases__)
- gui.shared.missions.packers.events.QuestModel — DECLARES_METHOD → gui.shared.missions.packers.events.QuestModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.events.QuestModel — DECLARES_METHOD → gui.shared.missions.packers.events.QuestModel.getBonusConditionType (Runtime class dictionary)
- gui.shared.missions.packers.events.QuestModel — DECLARES_METHOD → gui.shared.missions.packers.events.QuestModel.getBonuses (Runtime class dictionary)
- gui.shared.missions.packers.events.QuestModel — DECLARES_METHOD → gui.shared.missions.packers.events.QuestModel.getBonusesType (Runtime class dictionary)
- gui.shared.missions.packers.events.QuestModel — DECLARES_METHOD → gui.shared.missions.packers.events.QuestModel.getPostBattleConditionType (Runtime class dictionary)
- gui.shared.missions.packers.events.QuestModel — DECLARES_METHOD → gui.shared.missions.packers.events.QuestModel.getPreBattleConditionType (Runtime class dictionary)
- gui.shared.missions.packers.events.QuestModel — DECLARES_METHOD → gui.shared.missions.packers.events.QuestModel.setBonuses (Runtime class dictionary)
- gui.shared.missions.packers.events.QuestModel — DECLARES_PROPERTY → gui.shared.missions.packers.events.QuestModel.bonusCondition (Runtime property descriptor)
- gui.shared.missions.packers.events.QuestModel — DECLARES_PROPERTY → gui.shared.missions.packers.events.QuestModel.postBattleCondition (Runtime property descriptor)
- gui.shared.missions.packers.events.QuestModel — DECLARES_PROPERTY → gui.shared.missions.packers.events.QuestModel.preBattleCondition (Runtime property descriptor)
- gui.shared.missions.packers.events.QuestModel — INHERITS → gui.impl.gen.view_models.common.missions.event_model.EventModel (Runtime class __bases__)
- gui.shared.missions.packers.events.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.shared.missions.packers.events.TokenUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.TokenUIDataPacker.pack (Runtime class dictionary)
- gui.shared.missions.packers.events.TokenUIDataPacker — INHERITS → gui.shared.missions.packers.events.EventUIDataPacker (Runtime class __bases__)
- gui.shared.missions.packers.events.WeeklyQuestModel — DECLARES_METHOD → gui.shared.missions.packers.events.WeeklyQuestModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.events.WeeklyQuestModel — DECLARES_METHOD → gui.shared.missions.packers.events.WeeklyQuestModel.getIcon (Runtime class dictionary)
- gui.shared.missions.packers.events.WeeklyQuestModel — DECLARES_METHOD → gui.shared.missions.packers.events.WeeklyQuestModel.setIcon (Runtime class dictionary)
- gui.shared.missions.packers.events.WeeklyQuestModel — INHERITS → gui.impl.gen.view_models.common.missions.quest_model.QuestModel (Runtime class __bases__)
- gui.shared.missions.packers.events.WeeklyQuestUIDataPacker — DECLARES_METHOD → gui.shared.missions.packers.events.WeeklyQuestUIDataPacker.pack (Runtime class dictionary)
- gui.shared.missions.packers.events.WeeklyQuestUIDataPacker — INHERITS → gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- gui.shared.missions.packers.events — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.missions.packers.events — IMPORTS → constants (Runtime module namespace reference)
- gui.shared.missions.packers.events — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.missions.packers.events — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.missions.packers.events — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:29Z | runtime_introspection | Read-only REPL inventory: 181 symbols and 164 relationships.
