# gui.server_events.cond_formatters.challenges.postbattle runtime API

- Module: gui.server_events.cond_formatters.challenges.postbattle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:59Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### gui.server_events.cond_formatters.challenges.postbattle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "ACHIEVEMENT_TEXT_RES", 
    "ATTACK_REASON", 
    "CHALLENGES_BATTLE_RESULT_ICONS", 
    "CONDITION_TEXT_RES", 
    "ChallengeAchievementsFormatter", 
    "ChallengeBattleResultsFormatter", 
    "ChallengeDefaultFormatter", 
    "ChallengePostBattleConditionsFormatter", 
    "ChallengeVehicleDamageFormatter", 
    "ChallengeVehicleKillsFormatter", 
    "ChallengeVehicleListFormatter", 
    "ConditionIcon", 
    "DB_ID_TO_RECORD", 
    "DEFAULT_CONDITION_TEXT_RES", 
    "DEFAULT_CONDITION_TITLE_TEXT_RES", 
    "MissionsBattleConditionsFormatter", 
    "SimpleMissionsFormatter", 
    "TOP_RANGE_LOWEST", 
    "TemplateParam", 
    "TextResKey", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "division", 
    "first", 
    "getRelationValue", 
    "logging", 
    "packDescriptionField", 
    "packTitleField", 
    "replaceHyphenToUnderscore", 
    "time_utils", 
    "typing"
  ]
}

### gui.server_events.cond_formatters.challenges.postbattle.ATTACK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "ADAPTATION_HEALTH_RESTORE", 
    "ARTILLERY_EQ", 
    "ARTILLERY_PROTECTION", 
    "ARTILLERY_SECTOR", 
    "BASE_DEFENDER_BONUS", 
    "BATTLESHIP", 
    "BERSERKER", 
    "BLIZZARD_ABILITY", 
    "BOMBERS", 
    "BOMBER_EQ", 
    "BRANDER_RAM", 
    "BUNKER_DESTROYED", 
    "CGF_WORLD", 
    "CLING_BRANDER", 
    "CLING_BRANDER_RAM", 
    "CORRODING_SHOT", 
    "DAMAGE_ZONE", 
    "DART", 
    "DEATH_ZONE", 
    "DESTROYER", 
    "DROWNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FORT_ARTILLERY_EQ", 
    "GAS_ATTACK", 
    "HE_ROCKET", 
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "MANUAL", 
    "MINEFIELD_EQ", 
    "MINEFIELD_ZONE", 
    "MISSILE_DAMAGE", 
    "NONE", 
    "OVERHEAT_EXECUTE", 
    "OVERTURN", 
    "RAGE", 
    "RAM", 
    "RECOVERY", 
    "REDIRECTED_DAMAGE", 
    "SHOT", 
    "SLAVE_BOT_DAMAGED", 
    "SMOKE", 
    "SNOWSTORM", 
    "SONAR_ABILITY", 
    "SPAWNED_BOT_EXPLOSION", 
    "STATIC_DEATH_ZONE", 
    "THUNDER_STRIKE", 
    "ULTIMATE", 
    "VEHICLE_EXPLOSION", 
    "WORLD_COLLISION", 
    "getIndex", 
    "getValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.cond_formatters.challenges.postbattle.ATTACK_REASON.getIndex

- Kind: method
- Signature: (cls, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ATTACK_REASON", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "attackReason"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ATTACK_REASON.getValue

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ATTACK_REASON", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "index"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeAchievementsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey", 
    "_getTitle"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter"
  ]
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeAchievementsFormatter._getDescription

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeAchievementsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeAchievementsFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeAchievementsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeAchievementsFormatter._getTitle

- Kind: method
- Signature: (cls, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeAchievementsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey", 
    "_getTitle", 
    "_processAggregatedKeys"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter"
  ]
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter._getDescription

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter._getTitle

- Kind: method
- Signature: (cls, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter._processAggregatedKeys

- Kind: method
- Signature: (keys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "keys"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey", 
    "_getTitle"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter"
  ]
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter._getDescription

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter._getTitle

- Kind: method
- Signature: (cls, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengePostBattleConditionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter"
  ]
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleDamageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getIconKey", 
    "_getLabelRes", 
    "_getTitle"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleListFormatter"
  ]
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleDamageFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleDamageFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleDamageFormatter._getLabelRes

- Kind: method
- Signature: (cls, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleDamageFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleDamageFormatter._getTitle

- Kind: method
- Signature: (cls, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleDamageFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleKillsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getIconKey", 
    "_getLabelRes", 
    "_getTitle"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleListFormatter"
  ]
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleKillsFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleKillsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleKillsFormatter._getLabelRes

- Kind: method
- Signature: (cls, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleKillsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleKillsFormatter._getTitle

- Kind: method
- Signature: (cls, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleKillsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleListFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getDescription", 
    "_getLabelRes"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter"
  ]
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleListFormatter._getDescription

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleListFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleListFormatter._getLabelRes

- Kind: method
- Signature: (cls, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleListFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/postbattle.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.ConditionIcon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "COMPLEX", 
    "DAMAGE_BLOCK", 
    "DEFAULT", 
    "DISCOVER", 
    "HIT", 
    "HURT_VEHICLES", 
    "KILL_VEHICLES", 
    "MODULE_CRIT", 
    "RAM", 
    "TOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "format", 
    "getConditionFormatter"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

### gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter._getFormattedField

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter._packCondition

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter._packConditions

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter.format

- Kind: method
- Signature: (self, conditions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "conditions", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter.getConditionFormatter

- Kind: method
- Signature: (self, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.SimpleMissionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_format", 
    "_packGui"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionFormatter"
  ]
}

### gui.server_events.cond_formatters.challenges.postbattle.SimpleMissionsFormatter._format

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.SimpleMissionsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "condition", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.SimpleMissionsFormatter._packGui

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.challenges.postbattle.SimpleMissionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/formatters.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.TOP_RANGE_LOWEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.cond_formatters.challenges.postbattle.TemplateParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CLASS_COUNT", 
    "DISTANCE", 
    "GOAL", 
    "TIME_LIMIT", 
    "VEHICLE_CLASS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.server_events.cond_formatters.challenges.postbattle.TextResKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "CLASSES", 
    "CLASSES_DIVERSITY", 
    "COMPARE_WITH_MAX_HEALTH", 
    "EVENT_COUNT", 
    "LIMITED_TIME", 
    "MAX_DISTANCE", 
    "MIN_DISTANCE", 
    "RAMMING", 
    "TITLE", 
    "TOTAL", 
    "WHILE_ENEMY_INVISIBLE", 
    "WHILE_FULL_HEALTH", 
    "WHILE_INVISIBLE", 
    "WITHIN_VIEW_RANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.server_events.cond_formatters.challenges.postbattle._logger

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

### gui.server_events.cond_formatters.challenges.postbattle.first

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

### gui.server_events.cond_formatters.challenges.postbattle.getRelationValue

- Kind: function
- Signature: (condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/helpers.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.packDescriptionField

- Kind: function
- Signature: (textRes, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "textRes"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/helpers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.packTitleField

- Kind: function
- Signature: (textRes, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "textRes"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/cond_formatters/challenges/helpers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.server_events.cond_formatters.challenges.postbattle.replaceHyphenToUnderscore

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 408, 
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

- gui.server_events.cond_formatters.challenges.postbattle.ATTACK_REASON — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ATTACK_REASON.getIndex (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ATTACK_REASON — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ATTACK_REASON.getValue (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeAchievementsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeAchievementsFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeAchievementsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeAchievementsFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeAchievementsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeAchievementsFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeAchievementsFormatter — INHERITS → gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter._processAggregatedKeys (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeBattleResultsFormatter — INHERITS → gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter — INHERITS → gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengePostBattleConditionsFormatter — INHERITS → gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleDamageFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleDamageFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleDamageFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleDamageFormatter._getLabelRes (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleDamageFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleDamageFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleDamageFormatter — INHERITS → gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleListFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleKillsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleKillsFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleKillsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleKillsFormatter._getLabelRes (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleKillsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleKillsFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleKillsFormatter — INHERITS → gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleListFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleListFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleListFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleListFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleListFormatter._getLabelRes (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.ChallengeVehicleListFormatter — INHERITS → gui.server_events.cond_formatters.challenges.postbattle.ChallengeDefaultFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle.ConditionIcon — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle.ConditionIcon — INHERITS → enum.Enum (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter.getConditionFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.MissionsBattleConditionsFormatter — INHERITS → gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle.SimpleMissionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.SimpleMissionsFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.SimpleMissionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.challenges.postbattle.SimpleMissionsFormatter._packGui (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.postbattle.SimpleMissionsFormatter — INHERITS → gui.server_events.cond_formatters.formatters.MissionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle.TemplateParam — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle.TemplateParam — INHERITS → enum.Enum (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle.TextResKey — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle.TextResKey — INHERITS → enum.Enum (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.postbattle — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.server_events.cond_formatters.challenges.postbattle — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.server_events.cond_formatters.challenges.postbattle — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.server_events.cond_formatters.challenges.postbattle — IMPORTS → logging (Runtime module namespace reference)
- gui.server_events.cond_formatters.challenges.postbattle — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:59Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 48 relationships.
