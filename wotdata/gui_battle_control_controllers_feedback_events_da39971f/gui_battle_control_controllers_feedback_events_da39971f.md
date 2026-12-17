# gui.battle_control.controllers.feedback_events runtime API

- Module: gui.battle_control.controllers.feedback_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:17Z
- Symbols: 127
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.feedback_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ATTACK_REASON", 
    "ATTACK_REASONS", 
    "BATTLE_LOG_SHELL_TYPES", 
    "BattleSummaryFeedbackEvent", 
    "DamageZoneType", 
    "NONE_SHELL_TYPE", 
    "PlayerFeedbackEvent", 
    "PostmortemSummaryEvent", 
    "ROLE_TYPE", 
    "ROLE_TYPE_TO_LABEL", 
    "_BATTLE_EVENT_TO_PLAYER_FEEDBACK_EVENT", 
    "_BET", 
    "_CritsExtra", 
    "_DamageExtra", 
    "_FET", 
    "_FeedbackEvent", 
    "_MultiStunExtra", 
    "_PLAYER_FEEDBACK_EXTRA_DATA_CONVERTERS", 
    "_VisibilityExtra", 
    "_getShellType", 
    "_logger", 
    "_unpackCrits", 
    "_unpackDamage", 
    "_unpackInteger", 
    "_unpackMultiStun", 
    "_unpackVisibility", 
    "absolute_import", 
    "logging"
  ]
}

### gui.battle_control.controllers.feedback_events.ATTACK_REASON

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

### gui.battle_control.controllers.feedback_events.ATTACK_REASON.getIndex

- Kind: method
- Signature: (cls, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.ATTACK_REASON", 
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

### gui.battle_control.controllers.feedback_events.ATTACK_REASON.getValue

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.ATTACK_REASON", 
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

### gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HE_LEGACY_NO_STUN", 
    "HE_LEGACY_STUN", 
    "HE_MODERN", 
    "HOLLOW_CHARGE", 
    "SMOKE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getIndex", 
    "getShellType", 
    "getType"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES.getIndex

- Kind: method
- Signature: (cls, shellDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "shellDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES.getShellType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "shellDescr", 
      "withGold"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES.getType

- Kind: method
- Signature: (cls, shellDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "shellDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleSummaryFeedbackEvent__blockedDamage", 
    "_BattleSummaryFeedbackEvent__damage", 
    "_BattleSummaryFeedbackEvent__radioAssistDamage", 
    "_BattleSummaryFeedbackEvent__stunAssist", 
    "_BattleSummaryFeedbackEvent__trackAssistDamage", 
    "fromDict", 
    "getTotalAssistDamage", 
    "getTotalBlockedDamage", 
    "getTotalDamage", 
    "getTotalStunDamage"
  ], 
  "bases": [
    "gui.battle_control.controllers.feedback_events._FeedbackEvent"
  ]
}

### gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.fromDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "summaryData", 
      "additionalData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalAssistDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalBlockedDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalStunDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.DamageZoneType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  FIRE_DAMAGE_ZONE

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FIRE_DAMAGE_ZONE", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### gui.battle_control.controllers.feedback_events.DamageZoneType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.feedback_events.DamageZoneType"
}

### gui.battle_control.controllers.feedback_events.NONE_SHELL_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PlayerFeedbackEvent__attackReasonID", 
    "_PlayerFeedbackEvent__battleEventType", 
    "_PlayerFeedbackEvent__count", 
    "_PlayerFeedbackEvent__extra", 
    "_PlayerFeedbackEvent__isBurst", 
    "_PlayerFeedbackEvent__role", 
    "_PlayerFeedbackEvent__targetID", 
    "fromDict", 
    "getBattleEventType", 
    "getCount", 
    "getExtra", 
    "getRole", 
    "getTargetID"
  ], 
  "bases": [
    "gui.battle_control.controllers.feedback_events._FeedbackEvent"
  ]
}

### gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.fromDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "battleEventData", 
      "additionalData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getBattleEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_PostmortemSummaryEvent__deathReasonID", 
    "_PostmortemSummaryEvent__killerID", 
    "fromDict", 
    "getDeathReasonID", 
    "getKillerID"
  ], 
  "bases": [
    "gui.battle_control.controllers.feedback_events._FeedbackEvent"
  ]
}

### gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent.fromDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "summaryData", 
      "additionalData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent.getDeathReasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent.getKillerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events.ROLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ATSPG_ASSAULT", 
    "ATSPG_SNIPER", 
    "ATSPG_SUPPORT", 
    "ATSPG_UNIVERSAL", 
    "HT_ASSAULT", 
    "HT_BREAK", 
    "HT_SUPPORT", 
    "HT_UNIVERSAL", 
    "LT_SCOUT", 
    "LT_SUPPORT", 
    "LT_UNIVERSAL", 
    "MT_ASSAULT", 
    "MT_SNIPER", 
    "MT_SUPPORT", 
    "MT_UNIVERSAL", 
    "NOT_DEFINED", 
    "SPG"
  ], 
  "bases": []
}

### gui.battle_control.controllers.feedback_events._BET

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ALL", 
    "BASE_CAPTURE_BLOCKED", 
    "BASE_CAPTURE_DROPPED", 
    "BASE_CAPTURE_POINTS", 
    "CRIT", 
    "CRITS_EVENTS", 
    "DAMAGE", 
    "DAMAGE_EVENTS", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DETECTED", 
    "DISCLOSED_ATTACK_REASON_IDS", 
    "ENEMY_SECTOR_CAPTURED", 
    "EQUIPMENT_EVENTS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_IF_TARGET_INVISIBLE", 
    "INSPIRE_ASSIST", 
    "KILL", 
    "LS_GAMEPLAY_ACTION", 
    "MULTI_STUN", 
    "POINTS_EVENTS", 
    "RADIO_ASSIST", 
    "RECEIVED_CRIT", 
    "RECEIVED_DAMAGE", 
    "SMOKE_ASSIST", 
    "SPOTTED", 
    "STUN_ASSIST", 
    "STUN_EVENTS", 
    "TANKING", 
    "TARGET_EVENTS", 
    "TARGET_POINTS_EVENTS", 
    "TARGET_VISIBILITY", 
    "TRACK_ASSIST", 
    "VEHICLE_HEALTH_ADDED", 
    "VISIBILITY_EVENTS", 
    "packCrits", 
    "packDamage", 
    "packVisibility", 
    "unpackAttackReason", 
    "unpackCrits", 
    "unpackDamage", 
    "unpackEntityDamage", 
    "unpackVisibility"
  ], 
  "bases": []
}

### gui.battle_control.controllers.feedback_events._BET.packCrits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "critsCount", 
      "attackReasonID", 
      "shellTypeID", 
      "shellIsGold", 
      "secondaryAttackReasonID", 
      "isAutoShoot", 
      "attackReasonExtID", 
      "attackerMechanicShotMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "127", 
      "False", 
      "16", 
      "False", 
      "-1", 
      "0"
    ], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._BET.packDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "damage", 
      "attackReasonID", 
      "isBurst", 
      "shellTypeID", 
      "shellIsGold", 
      "secondaryAttackReasonID", 
      "isRoleAction", 
      "isAutoShoot", 
      "attackReasonExtID", 
      "attackerMechanicShotMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "127", 
      "False", 
      "16", 
      "False", 
      "False", 
      "-1", 
      "0"
    ], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._BET.packVisibility

- Kind: method
- Signature: (isVisible, isDirect, isRoleAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "isVisible", 
      "isDirect", 
      "isRoleAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._BET.unpackAttackReason

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._BET.unpackCrits

- Kind: method
- Signature: (packedCrits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedCrits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._BET.unpackDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._BET.unpackEntityDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._BET.unpackVisibility

- Kind: method
- Signature: (packedVisibility)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedVisibility"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_CritsExtra__attackReasonExtID", 
    "_CritsExtra__attackReasonID", 
    "_CritsExtra__attackerMechanicShotMode", 
    "_CritsExtra__critsCount", 
    "_CritsExtra__isAutoShoot", 
    "_CritsExtra__isShellGold", 
    "_CritsExtra__secondaryAttackReasonID", 
    "_CritsExtra__shellType", 
    "getAttackerMechanicShotMode", 
    "getCritsCount", 
    "getShellType", 
    "isArtilleryEq", 
    "isAttackReason", 
    "isAutoShoot", 
    "isBattleshipStrike", 
    "isBerserker", 
    "isBomberEq", 
    "isBombers", 
    "isClingBrander", 
    "isClingBranderRam", 
    "isCorrodingShot", 
    "isDamagingSmoke", 
    "isDeathZone", 
    "isDestroyerStrike", 
    "isFire", 
    "isFireCircle", 
    "isFireDamageZone", 
    "isFortArtilleryEq", 
    "isMinefield", 
    "isMinefieldZone", 
    "isProtectionZone", 
    "isRam", 
    "isSecondaryAttackReason", 
    "isShellGold", 
    "isShot", 
    "isStaticDeathZone", 
    "isThunderStrike", 
    "isWorldCollision"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.feedback_events._CritsExtra.getAttackerMechanicShotMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.getCritsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.getShellType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isArtilleryEq

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isAttackReason

- Kind: method
- Signature: (self, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attackReason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isAutoShoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isBattleshipStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isBerserker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isBomberEq

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isBombers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isClingBrander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isClingBranderRam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isCorrodingShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isDamagingSmoke

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isDeathZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isDestroyerStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isFireCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isFireDamageZone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isFortArtilleryEq

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isMinefield

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isMinefieldZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isProtectionZone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isRam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isSecondaryAttackReason

- Kind: method
- Signature: (self, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attackReason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isShellGold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isStaticDeathZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isThunderStrike

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._CritsExtra.isWorldCollision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_DamageExtra__attackReasonExtID", 
    "_DamageExtra__attackReasonID", 
    "_DamageExtra__attackerMechanicShotMode", 
    "_DamageExtra__damage", 
    "_DamageExtra__isAutoShoot", 
    "_DamageExtra__isBurst", 
    "_DamageExtra__isRoleAction", 
    "_DamageExtra__isShellGold", 
    "_DamageExtra__secondaryAttackReasonID", 
    "_DamageExtra__shellType", 
    "getAttackReasonID", 
    "getAttackerMechanicShotMode", 
    "getDamage", 
    "getSecondaryAttackReasonID", 
    "getShellType", 
    "isArtilleryEq", 
    "isAttackReason", 
    "isAutoShoot", 
    "isBattleshipStrike", 
    "isBerserker", 
    "isBomberEq", 
    "isBombers", 
    "isBurst", 
    "isClingBrander", 
    "isClingBranderRam", 
    "isCorrodingShot", 
    "isDamagingSmoke", 
    "isDeathZone", 
    "isDestroyerStrike", 
    "isFire", 
    "isFireCircle", 
    "isFireDamageZone", 
    "isFortArtilleryEq", 
    "isHERocket", 
    "isMineField", 
    "isMinefield", 
    "isMinefieldZone", 
    "isNone", 
    "isProtectionZone", 
    "isRam", 
    "isRoleAction", 
    "isSecondaryAttackReason", 
    "isShellGold", 
    "isShot", 
    "isSpawnedBotExplosion", 
    "isSpawnedBotRam", 
    "isStaticDeathZone", 
    "isThunderStrike", 
    "isWorldCollision"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.feedback_events._DamageExtra.getAttackReasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.getAttackerMechanicShotMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.getDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.getSecondaryAttackReasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.getShellType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isArtilleryEq

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isAttackReason

- Kind: method
- Signature: (self, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attackReason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isAutoShoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isBattleshipStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isBerserker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isBomberEq

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isBombers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isClingBrander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isClingBranderRam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isCorrodingShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isDamagingSmoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isDeathZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isDestroyerStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isFireCircle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isFireDamageZone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isFortArtilleryEq

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isHERocket

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isMineField

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isMinefield

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isMinefieldZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isNone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isProtectionZone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isRam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isRoleAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isSecondaryAttackReason

- Kind: method
- Signature: (self, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attackReason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isShellGold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isSpawnedBotExplosion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isSpawnedBotRam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isStaticDeathZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isThunderStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._DamageExtra.isWorldCollision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._FET

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.feedback_events._FeedbackEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_FeedbackEvent__eventType", 
    "fromDict", 
    "getType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.feedback_events._FeedbackEvent.fromDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._FeedbackEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "summaryData", 
      "additionalData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._FeedbackEvent.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._FeedbackEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._MultiStunExtra

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_MultiStunExtra__isRoleAction", 
    "_MultiStunExtra__targetsAmount", 
    "getTargetsAmount", 
    "isRoleAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.feedback_events._MultiStunExtra.getTargetsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._MultiStunExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._MultiStunExtra.isRoleAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._MultiStunExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._VisibilityExtra

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_VisibilityExtra__isDirect", 
    "_VisibilityExtra__isRoleAction", 
    "_VisibilityExtra__isVisible", 
    "isDirect", 
    "isRoleAction", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.feedback_events._VisibilityExtra.isDirect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._VisibilityExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._VisibilityExtra.isRoleAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._VisibilityExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._VisibilityExtra.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_events._VisibilityExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._getShellType

- Kind: function
- Signature: (shellTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "shellTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._logger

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

### gui.battle_control.controllers.feedback_events._unpackCrits

- Kind: function
- Signature: (packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._unpackDamage

- Kind: function
- Signature: (packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._unpackInteger

- Kind: function
- Signature: (packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._unpackMultiStun

- Kind: function
- Signature: (packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_events._unpackVisibility

- Kind: function
- Signature: (packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_events.py", 
    "first_line": 29, 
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

- gui.battle_control.controllers.feedback_events.ATTACK_REASON — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.ATTACK_REASON.getIndex (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.ATTACK_REASON — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.ATTACK_REASON.getValue (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES.getIndex (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES.getShellType (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES.getType (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.fromDict (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalAssistDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalBlockedDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalStunDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent — INHERITS → gui.battle_control.controllers.feedback_events._FeedbackEvent (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events.DamageZoneType — DECLARES_PROPERTY → gui.battle_control.controllers.feedback_events.DamageZoneType.name (Runtime property descriptor)
- gui.battle_control.controllers.feedback_events.DamageZoneType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.fromDict (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getBattleEventType (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getCount (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getExtra (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getRole (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getTargetID (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent — INHERITS → gui.battle_control.controllers.feedback_events._FeedbackEvent (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent.fromDict (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent.getDeathReasonID (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent.getKillerID (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent — INHERITS → gui.battle_control.controllers.feedback_events._FeedbackEvent (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events._BET — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._BET.packCrits (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._BET — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._BET.packDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._BET — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._BET.packVisibility (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._BET — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._BET.unpackAttackReason (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._BET — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._BET.unpackCrits (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._BET — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._BET.unpackDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._BET — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._BET.unpackEntityDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._BET — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._BET.unpackVisibility (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.getAttackerMechanicShotMode (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.getCritsCount (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.getShellType (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isArtilleryEq (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isAttackReason (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isAutoShoot (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isBattleshipStrike (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isBerserker (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isBomberEq (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isBombers (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isClingBrander (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isClingBranderRam (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isCorrodingShot (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isDamagingSmoke (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isDestroyerStrike (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isFire (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isFireCircle (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isFireDamageZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isFortArtilleryEq (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isMinefield (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isMinefieldZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isProtectionZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isRam (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isSecondaryAttackReason (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isShellGold (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isShot (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isStaticDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isThunderStrike (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._CritsExtra.isWorldCollision (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.getAttackReasonID (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.getAttackerMechanicShotMode (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.getDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.getSecondaryAttackReasonID (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.getShellType (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isArtilleryEq (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isAttackReason (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isAutoShoot (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isBattleshipStrike (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isBerserker (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isBomberEq (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isBombers (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isBurst (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isClingBrander (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isClingBranderRam (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isCorrodingShot (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isDamagingSmoke (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isDestroyerStrike (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isFire (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isFireCircle (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isFireDamageZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isFortArtilleryEq (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isHERocket (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isMineField (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isMinefield (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isMinefieldZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isNone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isProtectionZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isRam (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isRoleAction (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isSecondaryAttackReason (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isShellGold (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isShot (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isSpawnedBotExplosion (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isSpawnedBotRam (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isStaticDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isThunderStrike (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._DamageExtra.isWorldCollision (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events._FET — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events._FeedbackEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._FeedbackEvent.fromDict (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._FeedbackEvent — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._FeedbackEvent.getType (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._FeedbackEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events._MultiStunExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._MultiStunExtra.getTargetsAmount (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._MultiStunExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._MultiStunExtra.isRoleAction (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._MultiStunExtra — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events._VisibilityExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._VisibilityExtra.isDirect (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._VisibilityExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._VisibilityExtra.isRoleAction (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._VisibilityExtra — DECLARES_METHOD → gui.battle_control.controllers.feedback_events._VisibilityExtra.isVisible (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._VisibilityExtra — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.feedback_events — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:17Z | runtime_introspection | Read-only REPL inventory: 127 symbols and 118 relationships.
