# gui.server_events.conditions runtime API

- Module: gui.server_events.conditions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:07Z
- Symbols: 471
- Resources: 0

## Runtime symbols

### gui.server_events.conditions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 115, 
  "attribute_names": [
    "ABCMeta", 
    "ATTACK_REASON", 
    "ATTACK_REASONS", 
    "AccountDossierValue", 
    "Achievements", 
    "AndGroup", 
    "BattleBonusType", 
    "BattleCamouflage", 
    "BattleClanMembership", 
    "BattleMap", 
    "BattleResults", 
    "BattleSquad", 
    "BattlesCount", 
    "CLASS_TYPE", 
    "CONST_CONTAINER", 
    "ClanKills", 
    "CorrespondedCamouflage", 
    "CritCondition", 
    "CritsGroup", 
    "Cumulativable", 
    "CumulativeResult", 
    "CumulativeSum", 
    "Customization", 
    "DailyXPFactor", 
    "FirstBlood", 
    "GROUP_TYPE", 
    "GUI_NATIONS_ORDER_INDICES", 
    "GlobalRating", 
    "IEventsCache", 
    "IGR", 
    "IIGRController", 
    "IItemsCache", 
    "IWotPlusController", 
    "InClan", 
    "InstalledItemCondition", 
    "InstalledModulesOnVehicle", 
    "LOG_WARNING", 
    "MultiStunEvent", 
    "OrGroup", 
    "PremiumAccount", 
    "PremiumPlusAccount", 
    "PremiumVehicle", 
    "QUESTS", 
    "R", 
    "REQ_CRITERIA", 
    "RESEARCH_CRITERIA", 
    "SoftException", 
    "StaticMapsTrainingWin", 
    "Survive", 
    "Token", 
    "TokenQuestToken", 
    "UnitResults", 
    "VehicleBlockedByArmor", 
    "VehicleDamage", 
    "VehicleDamageCumulative", 
    "VehicleDescr", 
    "VehicleKills", 
    "VehicleKillsCumulative", 
    "VehicleStun", 
    "VehicleStunCumulative", 
    "VehiclesOwned", 
    "VehiclesUnlocked", 
    "Win", 
    "WotPlus", 
    "XPMultipliedVehicle", 
    "_ALL_RELATIONS", 
    "_AVAILABLE_BONUS_TYPES_LABELS", 
    "_AVAILABLE_GUI_TYPES_LABELS", 
    "_AvailabilityCheckable", 
    "_Condition", 
    "_ConditionsGroup", 
    "_CountOrTotalEventsCondition", 
    "_DossierValue", 
    "_ET", 
    "_Negatable", 
    "_RELATIONS", 
    "_RELATIONS_HANDLERS", 
    "_RELATIONS_SCHEME", 
    "_Requirement", 
    "_SORT_ORDER", 
    "_SORT_ORDER_INDICES", 
    "_TOKEN_REQUIREMENT_QUESTS", 
    "_Typeable", 
    "_Updatable", 
    "_VehicleRequirement", 
    "_VehsListCondition", 
    "_VehsListParser", 
    "_VehsListRequirement", 
    "_findRelation", 
    "_getArenaBonusType", 
    "_getArenaBonusTypeForUnit", 
    "_getCustomDescriptionValueFromConditionData", 
    "_getCustomTitleValueFromConditionData", 
    "_getNodeValue", 
    "_getRelationValueFromConditionData", 
    "_handleRelation", 
    "_logger", 
    "_prepareVehData", 
    "abstractmethod", 
    "abstractproperty", 
    "backport", 
    "collectModeNameKwargsByBonusType", 
    "constants", 
    "dependency", 
    "events_constants", 
    "formatters", 
    "getLocalizedData", 
    "getProgressFromQuestWithSingleAccumulative", 
    "getUniqueBonusTypes", 
    "i18n", 
    "logging", 
    "operator", 
    "typing", 
    "vehicles", 
    "weakref"
  ]
}

### gui.server_events.conditions.ABCMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

### gui.server_events.conditions.ABCMeta._dump_registry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.ABCMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "file"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/abc.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.ABCMeta.register

- Kind: method
- Signature: (cls, subclass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.ABCMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subclass"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/abc.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.ATTACK_REASON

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

### gui.server_events.conditions.ATTACK_REASON.getIndex

- Kind: method
- Signature: (cls, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.ATTACK_REASON", 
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

### gui.server_events.conditions.ATTACK_REASON.getValue

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.ATTACK_REASON", 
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

### gui.server_events.conditions.AccountDossierValue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable"
  ], 
  "bases": [
    "gui.server_events.conditions._DossierValue"
  ]
}

### gui.server_events.conditions.AccountDossierValue._isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.AccountDossierValue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Achievements

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getValue", 
    "isNegative", 
    "negate", 
    "update"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable", 
    "gui.server_events.conditions._Updatable"
  ]
}

### gui.server_events.conditions.Achievements.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Achievements", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Achievements.isNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Achievements", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Achievements.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Achievements", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Achievements.update

- Kind: method
- Signature: (self, other, groupType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Achievements", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "groupType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.AndGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable"
  ], 
  "bases": [
    "gui.server_events.conditions._ConditionsGroup"
  ]
}

### gui.server_events.conditions.AndGroup._isAvailable

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.AndGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.conditions.BattleBonusType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

### gui.server_events.conditions.BattleBonusType.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleBonusType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleBonusType.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleBonusType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleCamouflage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

### gui.server_events.conditions.BattleCamouflage.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleCamouflage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleCamouflage.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleCamouflage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleClanMembership

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getArenaBonusType", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

### gui.server_events.conditions.BattleClanMembership.getArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleClanMembership", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleClanMembership.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleClanMembership", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleClanMembership.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleClanMembership", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getMaps", 
    "isNegative", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

### gui.server_events.conditions.BattleMap.getMaps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleMap.isNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleMap.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleResults

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "TOP_RANGE_HIGHEST", 
    "TOP_RANGE_LOWEST", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "compareWithMaxHealth", 
    "getAggregatedKeys", 
    "getMaxRange", 
    "getTopRange", 
    "isAvg", 
    "isNegative", 
    "isTotal", 
    "keyName", 
    "localeKey", 
    "negate", 
    "relation", 
    "relationValue", 
    "update"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable", 
    "gui.server_events.conditions._Updatable"
  ]
}

### gui.server_events.conditions.BattleResults.compareWithMaxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.BattleResults"
}

### gui.server_events.conditions.BattleResults.getAggregatedKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleResults", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleResults.getMaxRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleResults", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleResults.getTopRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleResults", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleResults.isAvg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleResults", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleResults.isNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleResults", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleResults.isTotal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleResults", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleResults.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.BattleResults"
}

### gui.server_events.conditions.BattleResults.localeKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.BattleResults"
}

### gui.server_events.conditions.BattleResults.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleResults", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleResults.relation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.BattleResults"
}

### gui.server_events.conditions.BattleResults.relationValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.BattleResults"
}

### gui.server_events.conditions.BattleResults.update

- Kind: method
- Signature: (self, other, groupType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleResults", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "groupType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleSquad

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

### gui.server_events.conditions.BattleSquad.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleSquad", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattleSquad.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattleSquad", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattlesCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getBonusData", 
    "getKey", 
    "getTotalValue", 
    "getUserString", 
    "hasUpperLimit"
  ], 
  "bases": [
    "gui.server_events.conditions.Cumulativable"
  ]
}

### gui.server_events.conditions.BattlesCount.getBonusData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattlesCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattlesCount.getKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattlesCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattlesCount.getTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattlesCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattlesCount.getUserString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattlesCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.BattlesCount.hasUpperLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.BattlesCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CLASS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CONDITION", 
    "CONDITION_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.server_events.conditions.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.conditions.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.ClanKills

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getCamos2ids", 
    "isNegative", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

### gui.server_events.conditions.ClanKills.getCamos2ids

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.ClanKills", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.ClanKills.isNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.ClanKills", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.ClanKills.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.ClanKills", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CorrespondedCamouflage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

### gui.server_events.conditions.CorrespondedCamouflage.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CorrespondedCamouflage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CorrespondedCamouflage.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CorrespondedCamouflage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CritCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getCritName", 
    "getCritType", 
    "isNegative", 
    "negate", 
    "relation", 
    "relationValue"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

### gui.server_events.conditions.CritCondition.getCritName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CritCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CritCondition.getCritType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CritCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CritCondition.isNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CritCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CritCondition.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CritCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CritCondition.relation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.CritCondition"
}

### gui.server_events.conditions.CritCondition.relationValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.CritCondition"
}

### gui.server_events.conditions.CritsGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getCrits", 
    "isNegative", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

### gui.server_events.conditions.CritsGroup.getCrits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CritsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CritsGroup.isNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CritsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CritsGroup.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CritsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Cumulativable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_Cumulativable__getCurrentBattleProgDiff", 
    "_Cumulativable__getProgDiff", 
    "_Cumulativable__isProgressCompleted", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_parseProgress", 
    "getBonusData", 
    "getKey", 
    "getProgressPerGroup", 
    "getTotalValue", 
    "getUserString"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition"
  ]
}

### gui.server_events.conditions.Cumulativable._Cumulativable__getCurrentBattleProgDiff

- Kind: method
- Signature: (self, curProg, prevProg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Cumulativable", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "curProg", 
      "prevProg"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Cumulativable._Cumulativable__getProgDiff

- Kind: method
- Signature: (self, curProg, prevProg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Cumulativable", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "curProg", 
      "prevProg"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Cumulativable._Cumulativable__isProgressCompleted

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Cumulativable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Cumulativable._parseProgress

- Kind: method
- Signature: (self, curProgData, prevProgData, isCurrentProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Cumulativable", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "curProgData", 
      "prevProgData", 
      "isCurrentProgress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Cumulativable.getBonusData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Cumulativable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Cumulativable.getKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Cumulativable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Cumulativable.getProgressPerGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Cumulativable", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "curProgData", 
      "prevProgData", 
      "isCurrentProgress"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Cumulativable.getTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Cumulativable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Cumulativable.getUserString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Cumulativable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CumulativeResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_CumulativeResult__getLabelString", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getBonusData", 
    "getKey", 
    "getTotalValue", 
    "getUserString", 
    "keyName"
  ], 
  "bases": [
    "gui.server_events.conditions.Cumulativable"
  ]
}

### gui.server_events.conditions.CumulativeResult._CumulativeResult__getLabelString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CumulativeResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CumulativeResult.getBonusData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CumulativeResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CumulativeResult.getKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CumulativeResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CumulativeResult.getTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CumulativeResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CumulativeResult.getUserString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CumulativeResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CumulativeResult.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.CumulativeResult"
}

### gui.server_events.conditions.CumulativeSum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getBonusData", 
    "getKey", 
    "getTotalValue"
  ], 
  "bases": [
    "gui.server_events.conditions.Cumulativable"
  ]
}

### gui.server_events.conditions.CumulativeSum.getBonusData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CumulativeSum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 2017, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CumulativeSum.getKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CumulativeSum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 2020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.CumulativeSum.getTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.CumulativeSum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 2023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Customization

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

### gui.server_events.conditions.Customization.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Customization.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.DailyXPFactor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

### gui.server_events.conditions.DailyXPFactor._isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.DailyXPFactor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.DailyXPFactor.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.DailyXPFactor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.FirstBlood

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

### gui.server_events.conditions.FirstBlood.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.FirstBlood", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1987, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.FirstBlood.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.FirstBlood", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1984, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.GROUP_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AND", 
    "OR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.server_events.conditions.GlobalRating

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "negate", 
    "relation", 
    "relationValue"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

### gui.server_events.conditions.GlobalRating._isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.GlobalRating", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.GlobalRating.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.GlobalRating", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.GlobalRating.relation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.GlobalRating"
}

### gui.server_events.conditions.GlobalRating.relationValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.GlobalRating"
}

### gui.server_events.conditions.IEventsCache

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

### gui.server_events.conditions.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

### gui.server_events.conditions.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

### gui.server_events.conditions.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

### gui.server_events.conditions.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

### gui.server_events.conditions.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IEventsCache", 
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

### gui.server_events.conditions.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.IEventsCache"
}

### gui.server_events.conditions.IGR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "getIgrTypes", 
    "igrCtrl", 
    "negate", 
    "update"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement", 
    "gui.server_events.conditions._Updatable"
  ]
}

### gui.server_events.conditions.IGR._isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IGR", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IGR.getIgrTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IGR", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IGR.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IGR", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IGR.update

- Kind: method
- Signature: (self, other, groupType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IGR", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "groupType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IIGRController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.server_events.conditions.IIGRController.getRoomType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IIGRController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IIGRController.getXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IIGRController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IItemsCache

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

### gui.server_events.conditions.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.IItemsCache"
}

### gui.server_events.conditions.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IItemsCache", 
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

### gui.server_events.conditions.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IItemsCache", 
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

### gui.server_events.conditions.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.IItemsCache"
}

### gui.server_events.conditions.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IItemsCache", 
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

### gui.server_events.conditions.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IItemsCache", 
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

### gui.server_events.conditions.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.IItemsCache"
}

### gui.server_events.conditions.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.server_events.conditions.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.InClan

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "getClanIds", 
    "isNegative", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

### gui.server_events.conditions.InClan._isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.InClan", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 807, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.InClan.getClanIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.InClan", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.InClan.isNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.InClan", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.InClan.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.InClan", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.InstalledItemCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "getItemType", 
    "getItemsList", 
    "isNegative", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._VehicleRequirement"
  ]
}

### gui.server_events.conditions.InstalledItemCondition._isAvailable

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.InstalledItemCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1011, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.InstalledItemCondition.getItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.InstalledItemCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.InstalledItemCondition.getItemsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.InstalledItemCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.InstalledItemCondition.isNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.InstalledItemCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.InstalledItemCondition.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.InstalledItemCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.InstalledModulesOnVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MODULES_KEYS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "getModulesConditions", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._VehicleRequirement"
  ]
}

### gui.server_events.conditions.InstalledModulesOnVehicle._isAvailable

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.InstalledModulesOnVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.InstalledModulesOnVehicle.getModulesConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.InstalledModulesOnVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.InstalledModulesOnVehicle.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.InstalledModulesOnVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.conditions.MultiStunEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isNegative", 
    "negate", 
    "relation", 
    "relationValue", 
    "stunnedByShot"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

### gui.server_events.conditions.MultiStunEvent.isNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.MultiStunEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1956, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.MultiStunEvent.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.MultiStunEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1959, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.MultiStunEvent.relation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.MultiStunEvent"
}

### gui.server_events.conditions.MultiStunEvent.relationValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.MultiStunEvent"
}

### gui.server_events.conditions.MultiStunEvent.stunnedByShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions.MultiStunEvent"
}

### gui.server_events.conditions.OrGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable"
  ], 
  "bases": [
    "gui.server_events.conditions._ConditionsGroup"
  ]
}

### gui.server_events.conditions.OrGroup._isAvailable

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.OrGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.conditions.PremiumAccount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "isPremiumNeeded", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

### gui.server_events.conditions.PremiumAccount._isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.PremiumAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.PremiumAccount.isPremiumNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.PremiumAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.PremiumAccount.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.PremiumAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.PremiumPlusAccount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "isPremiumNeeded", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

### gui.server_events.conditions.PremiumPlusAccount._isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.PremiumPlusAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.PremiumPlusAccount.isPremiumNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.PremiumPlusAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.PremiumPlusAccount.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.PremiumPlusAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.PremiumVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "getFilterCriteria", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._VehicleRequirement"
  ]
}

### gui.server_events.conditions.PremiumVehicle._isAvailable

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.PremiumVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.PremiumVehicle.getFilterCriteria

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.PremiumVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.PremiumVehicle.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.PremiumVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.QUESTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1726, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPT

### gui.server_events.conditions.QUESTS.getActionDescription

- Kind: method
- Signature: (cls, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.QUESTS.getAddBottomVehType

- Kind: method
- Signature: (cls, alliance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "alliance"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.QUESTS.getBonusName

- Kind: method
- Signature: (cls, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.QUESTS.getDetailsDossier

- Kind: method
- Signature: (cls, battleTypeName, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.QUESTS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "battleTypeName", 
      "keyName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.QUESTS.getTokenTitle

- Kind: method
- Signature: (cls, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.REQ_CRITERIA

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

### gui.server_events.conditions.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA", 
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

### gui.server_events.conditions.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA", 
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

### gui.server_events.conditions.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA", 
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

### gui.server_events.conditions.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA", 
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

### gui.server_events.conditions.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA", 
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

### gui.server_events.conditions.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA", 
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

### gui.server_events.conditions.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.REQ_CRITERIA", 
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

### gui.server_events.conditions.RESEARCH_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "VEHICLE_TO_UNLOCK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.conditions.SoftException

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

### gui.server_events.conditions.StaticMapsTrainingWin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getCustomDescription"
  ], 
  "bases": [
    "gui.server_events.conditions.Win"
  ]
}

### gui.server_events.conditions.StaticMapsTrainingWin.getCustomDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.StaticMapsTrainingWin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Survive

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

### gui.server_events.conditions.Survive.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Survive", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Survive.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Survive", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Token

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "eventsCache", 
    "getConsumeCount", 
    "getID", 
    "getImage", 
    "getNeededCount", 
    "getReceivedCount", 
    "getStyleID", 
    "getUserName", 
    "getWebID", 
    "isConsumable", 
    "isDailyQuest", 
    "isDisplayable", 
    "isOnSale", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

### gui.server_events.conditions.Token._isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Token.getConsumeCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Token.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Token.getImage

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Token", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Token.getNeededCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Token.getReceivedCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Token.getStyleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Token.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Token.getWebID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Token.isConsumable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Token.isDailyQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Token.isDisplayable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Token.isOnSale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Token.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.TokenQuestToken

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable"
  ], 
  "bases": [
    "gui.server_events.conditions.Token"
  ]
}

### gui.server_events.conditions.TokenQuestToken._isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.TokenQuestToken", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.UnitResults

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getResults", 
    "getUnitKey", 
    "getUnitVehDamage", 
    "getUnitVehKills", 
    "isAllAlive", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

### gui.server_events.conditions.UnitResults.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.UnitResults", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.UnitResults.getUnitKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.UnitResults", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.UnitResults.getUnitVehDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.UnitResults", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.UnitResults.getUnitVehKills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.UnitResults", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.UnitResults.isAllAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.UnitResults", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.UnitResults.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.UnitResults", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleBlockedByArmor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getLabelKey", 
    "getVehiclesData"
  ], 
  "bases": [
    "gui.server_events.conditions._CountOrTotalEventsCondition"
  ]
}

### gui.server_events.conditions.VehicleBlockedByArmor.getLabelKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleBlockedByArmor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 2001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleBlockedByArmor.getVehiclesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleBlockedByArmor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleDamage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "SPECIAL_LABELS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getLabelKey", 
    "getVehiclesData"
  ], 
  "bases": [
    "gui.server_events.conditions._CountOrTotalEventsCondition"
  ]
}

### gui.server_events.conditions.VehicleDamage.getLabelKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleDamage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleDamage.getVehiclesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleDamage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleDamageCumulative

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getBonusData", 
    "getKey", 
    "getTotalValue", 
    "getUserString"
  ], 
  "bases": [
    "gui.server_events.conditions.VehicleDamage", 
    "gui.server_events.conditions.Cumulativable"
  ]
}

### gui.server_events.conditions.VehicleDamageCumulative.getBonusData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleDamageCumulative", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleDamageCumulative.getKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleDamageCumulative", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleDamageCumulative.getTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleDamageCumulative", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1892, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleDamageCumulative.getUserString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleDamageCumulative", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "_postProcessCriteria", 
    "clearItemsCache", 
    "getVehiclesList", 
    "negate", 
    "update"
  ], 
  "bases": [
    "gui.server_events.conditions._VehicleRequirement", 
    "gui.server_events.conditions._VehsListParser", 
    "gui.server_events.conditions._Updatable"
  ]
}

### gui.server_events.conditions.VehicleDescr._isAvailable

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleDescr._postProcessCriteria

- Kind: method
- Signature: (self, defaultCriteria, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "defaultCriteria", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleDescr.clearItemsCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleDescr.getVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleDescr.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleDescr.update

- Kind: method
- Signature: (self, other, groupType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "groupType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleKills

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "SPECIAL_LABELS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getLabelKey", 
    "getVehiclesData", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._VehsListCondition"
  ]
}

### gui.server_events.conditions.VehicleKills.getLabelKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleKills", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleKills.getVehiclesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleKills", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleKills.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleKills", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleKillsCumulative

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getBonusData", 
    "getKey", 
    "getTotalValue", 
    "getUserString"
  ], 
  "bases": [
    "gui.server_events.conditions.VehicleKills", 
    "gui.server_events.conditions.Cumulativable"
  ]
}

### gui.server_events.conditions.VehicleKillsCumulative.getBonusData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleKillsCumulative", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleKillsCumulative.getKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleKillsCumulative", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleKillsCumulative.getTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleKillsCumulative", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleKillsCumulative.getUserString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleKillsCumulative", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleStun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getLabelKey", 
    "getVehiclesData"
  ], 
  "bases": [
    "gui.server_events.conditions._CountOrTotalEventsCondition"
  ]
}

### gui.server_events.conditions.VehicleStun.getLabelKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleStun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleStun.getVehiclesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleStun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleStunCumulative

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getBonusData", 
    "getKey", 
    "getLabelKey", 
    "getTotalValue", 
    "getUserString"
  ], 
  "bases": [
    "gui.server_events.conditions.VehicleStun", 
    "gui.server_events.conditions.Cumulativable"
  ]
}

### gui.server_events.conditions.VehicleStunCumulative.getBonusData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleStunCumulative", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleStunCumulative.getKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleStunCumulative", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1941, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleStunCumulative.getLabelKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleStunCumulative", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleStunCumulative.getTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleStunCumulative", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehicleStunCumulative.getUserString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehicleStunCumulative", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1929, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehiclesOwned

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkVehicle"
  ], 
  "bases": [
    "gui.server_events.conditions._VehsListRequirement"
  ]
}

### gui.server_events.conditions.VehiclesOwned._checkVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehiclesOwned", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 936, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehiclesUnlocked

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkVehicle", 
    "_getDefaultCriteria"
  ], 
  "bases": [
    "gui.server_events.conditions._VehsListRequirement"
  ]
}

### gui.server_events.conditions.VehiclesUnlocked._checkVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehiclesUnlocked", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.VehiclesUnlocked._getDefaultCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.VehiclesUnlocked", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Win

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

### gui.server_events.conditions.Win.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Win", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.Win.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.Win", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.WotPlus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "isWotPlusNeeded", 
    "negate", 
    "wotPlusController"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

### gui.server_events.conditions.WotPlus._isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.WotPlus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.WotPlus.isWotPlusNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.WotPlus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.WotPlus.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.WotPlus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.XPMultipliedVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "getValue", 
    "isAvailableReason", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._VehicleRequirement"
  ]
}

### gui.server_events.conditions.XPMultipliedVehicle._isAvailable

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.XPMultipliedVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.XPMultipliedVehicle.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.XPMultipliedVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.XPMultipliedVehicle.isAvailableReason

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.XPMultipliedVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.XPMultipliedVehicle.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions.XPMultipliedVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._AvailabilityCheckable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "isAvailable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.conditions._AvailabilityCheckable._isAvailable

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._AvailabilityCheckable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.conditions._AvailabilityCheckable.isAvailable

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._AvailabilityCheckable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.conditions._Condition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "classType", 
    "clearItemsCache", 
    "getCustomDescription", 
    "getCustomTitle", 
    "getData", 
    "getName", 
    "getProgressID", 
    "getUniqueName", 
    "getValue", 
    "isHidden", 
    "progressID"
  ], 
  "bases": [
    "gui.server_events.conditions._Typeable"
  ]
}

### gui.server_events.conditions._Condition.classType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._Condition"
}

### gui.server_events.conditions._Condition.clearItemsCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._Condition.getCustomDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._Condition.getCustomTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._Condition.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._Condition.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._Condition.getProgressID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._Condition.getUniqueName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._Condition.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._Condition.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._Condition.progressID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._Condition"
}

### gui.server_events.conditions._ConditionsGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addNewCondition", 
    "_sortItems", 
    "add", 
    "classType", 
    "find", 
    "findAll", 
    "getName", 
    "getSortedItems", 
    "isAvailable", 
    "isEmpty", 
    "isHidden", 
    "negate", 
    "remove"
  ], 
  "bases": [
    "gui.server_events.conditions._AvailabilityCheckable", 
    "gui.server_events.conditions._Negatable", 
    "gui.server_events.conditions._Typeable"
  ]
}

### gui.server_events.conditions._ConditionsGroup._addNewCondition

- Kind: method
- Signature: (self, cond)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._ConditionsGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cond"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._ConditionsGroup._sortItems

- Kind: method
- Signature: (cls, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._ConditionsGroup", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._ConditionsGroup.add

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._ConditionsGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._ConditionsGroup.classType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._ConditionsGroup"
}

### gui.server_events.conditions._ConditionsGroup.find

- Kind: method
- Signature: (self, condName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._ConditionsGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._ConditionsGroup.findAll

- Kind: method
- Signature: (self, condName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._ConditionsGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._ConditionsGroup.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._ConditionsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._ConditionsGroup.getSortedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._ConditionsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._ConditionsGroup.isAvailable

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._ConditionsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.conditions._ConditionsGroup.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._ConditionsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._ConditionsGroup.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._ConditionsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._ConditionsGroup.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._ConditionsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._ConditionsGroup.remove

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._ConditionsGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._CountOrTotalEventsCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isEventCount"
  ], 
  "bases": [
    "gui.server_events.conditions._VehsListCondition"
  ]
}

### gui.server_events.conditions._CountOrTotalEventsCondition.isEventCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._CountOrTotalEventsCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._DossierValue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkDossier", 
    "average", 
    "negate", 
    "recordName", 
    "relation", 
    "relationValue"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

### gui.server_events.conditions._DossierValue._checkDossier

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._DossierValue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._DossierValue.average

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._DossierValue"
}

### gui.server_events.conditions._DossierValue.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._DossierValue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._DossierValue.recordName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._DossierValue"
}

### gui.server_events.conditions._DossierValue.relation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._DossierValue"
}

### gui.server_events.conditions._DossierValue.relationValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._DossierValue"
}

### gui.server_events.conditions._ET

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### gui.server_events.conditions._Negatable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "negate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.conditions._Negatable.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._Negatable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._RELATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EQ", 
    "GT", 
    "GTQ", 
    "LS", 
    "LSQ", 
    "NEQ", 
    "_OPPOSITE", 
    "getOppositeRelation"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.server_events.conditions._RELATIONS.getOppositeRelation

- Kind: method
- Signature: (cls, relation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._RELATIONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "relation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/formatters.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._RELATIONS_SCHEME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALTERNATIVE", 
    "DEFAULT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.server_events.conditions._Requirement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._AvailabilityCheckable", 
    "gui.server_events.conditions._Negatable"
  ]
}

### gui.server_events.conditions._TOKEN_REQUIREMENT_QUESTS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.set"
}

### gui.server_events.conditions._Typeable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "classType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.conditions._Typeable.classType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._Typeable"
}

### gui.server_events.conditions._Updatable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.conditions._Updatable.update

- Kind: method
- Signature: (self, other, groupType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._Updatable", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "groupType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehicleRequirement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

### gui.server_events.conditions._VehicleRequirement._isAvailable

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehicleRequirement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clearItemsCache", 
    "data", 
    "getAttackReason", 
    "getAttackReasonIdx", 
    "getBeyondVisionRadius", 
    "getClassesDiversity", 
    "getDamageDealt", 
    "getDirectHitsReceived", 
    "getDistance", 
    "getEnemyIsNotSpotted", 
    "getFireStarted", 
    "getLabelKey", 
    "getSpotEnemy", 
    "getTimeLimit", 
    "getVehiclesData", 
    "getVehiclesList", 
    "getWhileFullHealth", 
    "getWhileInvisible", 
    "getWhileMovingAtSpeed", 
    "getwhileEnemyInvisible", 
    "isNegative", 
    "negate", 
    "parseFilters", 
    "relation", 
    "relationValue"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._VehsListParser"
  ]
}

### gui.server_events.conditions._VehsListCondition.clearItemsCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

### gui.server_events.conditions._VehsListCondition.getAttackReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getAttackReasonIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 578, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getBeyondVisionRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getClassesDiversity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getDamageDealt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getDirectHitsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getEnemyIsNotSpotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getFireStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getLabelKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getSpotEnemy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getTimeLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getVehiclesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getWhileFullHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getWhileInvisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getWhileMovingAtSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.getwhileEnemyInvisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.isNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.parseFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListCondition.relation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

### gui.server_events.conditions._VehsListCondition.relationValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.conditions._VehsListCondition"
}

### gui.server_events.conditions._VehsListParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_clearItemsCache", 
    "_getDefaultCriteria", 
    "_getVehiclesCache", 
    "_getVehiclesList", 
    "_isAnyVehicleAcceptable", 
    "_parseFilters", 
    "_postProcessCriteria", 
    "getFilterCriteria", 
    "isAnyVehicleAcceptable", 
    "itemsCache", 
    "parseClasses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.conditions._VehsListParser._clearItemsCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListParser._getDefaultCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListParser._getVehiclesCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListParser._getVehiclesList

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListParser._isAnyVehicleAcceptable

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListParser._parseFilters

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListParser._postProcessCriteria

- Kind: method
- Signature: (self, defaultCriteria, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "defaultCriteria", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListParser.getFilterCriteria

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListParser.isAnyVehicleAcceptable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListParser.parseClasses

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListRequirement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkVehicle", 
    "_isAvailable"
  ], 
  "bases": [
    "gui.server_events.conditions._VehsListCondition", 
    "gui.server_events.conditions._AvailabilityCheckable", 
    "gui.server_events.conditions._Negatable"
  ]
}

### gui.server_events.conditions._VehsListRequirement._checkVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListRequirement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._VehsListRequirement._isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.conditions._VehsListRequirement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._findRelation

- Kind: function
- Signature: (condDataKeys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "condDataKeys"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._getArenaBonusType

- Kind: function
- Signature: (preBattleCond)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "preBattleCond"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._getArenaBonusTypeForUnit

- Kind: function
- Signature: (preBattleCond)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "preBattleCond"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._getCustomDescriptionValueFromConditionData

- Kind: function
- Signature: (conditionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "conditionData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._getCustomTitleValueFromConditionData

- Kind: function
- Signature: (conditionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "conditionData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._getNodeValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "node", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._getRelationValueFromConditionData

- Kind: function
- Signature: (conditionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "conditionData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._handleRelation

- Kind: function
- Signature: (relation, source, toCompare)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "relation", 
      "source", 
      "toCompare"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions._logger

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

### gui.server_events.conditions._prepareVehData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehsList", 
      "predicate"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.abstractmethod

- Kind: function
- Signature: (funcobj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "funcobj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/abc.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.abstractproperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.server_events.conditions.collectModeNameKwargsByBonusType

- Kind: function
- Signature: (bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.getLocalizedData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "dataDict", 
      "key", 
      "defVal"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.getProgressFromQuestWithSingleAccumulative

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
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 2027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.conditions.getUniqueBonusTypes

- Kind: function
- Signature: (bonusTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusTypes"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/formatters.py", 
    "first_line": 466, 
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

- gui.server_events.conditions.ABCMeta — DECLARES_METHOD → gui.server_events.conditions.ABCMeta._dump_registry (Runtime class dictionary)
- gui.server_events.conditions.ABCMeta — DECLARES_METHOD → gui.server_events.conditions.ABCMeta.register (Runtime class dictionary)
- gui.server_events.conditions.ABCMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- gui.server_events.conditions.ATTACK_REASON — DECLARES_METHOD → gui.server_events.conditions.ATTACK_REASON.getIndex (Runtime class dictionary)
- gui.server_events.conditions.ATTACK_REASON — DECLARES_METHOD → gui.server_events.conditions.ATTACK_REASON.getValue (Runtime class dictionary)
- gui.server_events.conditions.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions.AccountDossierValue — DECLARES_METHOD → gui.server_events.conditions.AccountDossierValue._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.AccountDossierValue — INHERITS → gui.server_events.conditions._DossierValue (Runtime class __bases__)
- gui.server_events.conditions.Achievements — DECLARES_METHOD → gui.server_events.conditions.Achievements.getValue (Runtime class dictionary)
- gui.server_events.conditions.Achievements — DECLARES_METHOD → gui.server_events.conditions.Achievements.isNegative (Runtime class dictionary)
- gui.server_events.conditions.Achievements — DECLARES_METHOD → gui.server_events.conditions.Achievements.negate (Runtime class dictionary)
- gui.server_events.conditions.Achievements — DECLARES_METHOD → gui.server_events.conditions.Achievements.update (Runtime class dictionary)
- gui.server_events.conditions.Achievements — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.Achievements — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.Achievements — INHERITS → gui.server_events.conditions._Updatable (Runtime class __bases__)
- gui.server_events.conditions.AndGroup — DECLARES_METHOD → gui.server_events.conditions.AndGroup._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.AndGroup — INHERITS → gui.server_events.conditions._ConditionsGroup (Runtime class __bases__)
- gui.server_events.conditions.BattleBonusType — DECLARES_METHOD → gui.server_events.conditions.BattleBonusType.getValue (Runtime class dictionary)
- gui.server_events.conditions.BattleBonusType — DECLARES_METHOD → gui.server_events.conditions.BattleBonusType.negate (Runtime class dictionary)
- gui.server_events.conditions.BattleBonusType — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.BattleBonusType — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.BattleCamouflage — DECLARES_METHOD → gui.server_events.conditions.BattleCamouflage.getValue (Runtime class dictionary)
- gui.server_events.conditions.BattleCamouflage — DECLARES_METHOD → gui.server_events.conditions.BattleCamouflage.negate (Runtime class dictionary)
- gui.server_events.conditions.BattleCamouflage — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.BattleCamouflage — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.BattleClanMembership — DECLARES_METHOD → gui.server_events.conditions.BattleClanMembership.getArenaBonusType (Runtime class dictionary)
- gui.server_events.conditions.BattleClanMembership — DECLARES_METHOD → gui.server_events.conditions.BattleClanMembership.getValue (Runtime class dictionary)
- gui.server_events.conditions.BattleClanMembership — DECLARES_METHOD → gui.server_events.conditions.BattleClanMembership.negate (Runtime class dictionary)
- gui.server_events.conditions.BattleClanMembership — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.BattleClanMembership — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.BattleMap — DECLARES_METHOD → gui.server_events.conditions.BattleMap.getMaps (Runtime class dictionary)
- gui.server_events.conditions.BattleMap — DECLARES_METHOD → gui.server_events.conditions.BattleMap.isNegative (Runtime class dictionary)
- gui.server_events.conditions.BattleMap — DECLARES_METHOD → gui.server_events.conditions.BattleMap.negate (Runtime class dictionary)
- gui.server_events.conditions.BattleMap — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.BattleMap — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.BattleResults — DECLARES_METHOD → gui.server_events.conditions.BattleResults.getAggregatedKeys (Runtime class dictionary)
- gui.server_events.conditions.BattleResults — DECLARES_METHOD → gui.server_events.conditions.BattleResults.getMaxRange (Runtime class dictionary)
- gui.server_events.conditions.BattleResults — DECLARES_METHOD → gui.server_events.conditions.BattleResults.getTopRange (Runtime class dictionary)
- gui.server_events.conditions.BattleResults — DECLARES_METHOD → gui.server_events.conditions.BattleResults.isAvg (Runtime class dictionary)
- gui.server_events.conditions.BattleResults — DECLARES_METHOD → gui.server_events.conditions.BattleResults.isNegative (Runtime class dictionary)
- gui.server_events.conditions.BattleResults — DECLARES_METHOD → gui.server_events.conditions.BattleResults.isTotal (Runtime class dictionary)
- gui.server_events.conditions.BattleResults — DECLARES_METHOD → gui.server_events.conditions.BattleResults.negate (Runtime class dictionary)
- gui.server_events.conditions.BattleResults — DECLARES_METHOD → gui.server_events.conditions.BattleResults.update (Runtime class dictionary)
- gui.server_events.conditions.BattleResults — DECLARES_PROPERTY → gui.server_events.conditions.BattleResults.compareWithMaxHealth (Runtime property descriptor)
- gui.server_events.conditions.BattleResults — DECLARES_PROPERTY → gui.server_events.conditions.BattleResults.keyName (Runtime property descriptor)
- gui.server_events.conditions.BattleResults — DECLARES_PROPERTY → gui.server_events.conditions.BattleResults.localeKey (Runtime property descriptor)
- gui.server_events.conditions.BattleResults — DECLARES_PROPERTY → gui.server_events.conditions.BattleResults.relation (Runtime property descriptor)
- gui.server_events.conditions.BattleResults — DECLARES_PROPERTY → gui.server_events.conditions.BattleResults.relationValue (Runtime property descriptor)
- gui.server_events.conditions.BattleResults — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.BattleResults — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.BattleResults — INHERITS → gui.server_events.conditions._Updatable (Runtime class __bases__)
- gui.server_events.conditions.BattleSquad — DECLARES_METHOD → gui.server_events.conditions.BattleSquad.getValue (Runtime class dictionary)
- gui.server_events.conditions.BattleSquad — DECLARES_METHOD → gui.server_events.conditions.BattleSquad.negate (Runtime class dictionary)
- gui.server_events.conditions.BattleSquad — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.BattleSquad — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.BattlesCount — DECLARES_METHOD → gui.server_events.conditions.BattlesCount.getBonusData (Runtime class dictionary)
- gui.server_events.conditions.BattlesCount — DECLARES_METHOD → gui.server_events.conditions.BattlesCount.getKey (Runtime class dictionary)
- gui.server_events.conditions.BattlesCount — DECLARES_METHOD → gui.server_events.conditions.BattlesCount.getTotalValue (Runtime class dictionary)
- gui.server_events.conditions.BattlesCount — DECLARES_METHOD → gui.server_events.conditions.BattlesCount.getUserString (Runtime class dictionary)
- gui.server_events.conditions.BattlesCount — DECLARES_METHOD → gui.server_events.conditions.BattlesCount.hasUpperLimit (Runtime class dictionary)
- gui.server_events.conditions.BattlesCount — INHERITS → gui.server_events.conditions.Cumulativable (Runtime class __bases__)
- gui.server_events.conditions.CLASS_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.conditions.CONST_CONTAINER — DECLARES_METHOD → gui.server_events.conditions.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.server_events.conditions.CONST_CONTAINER — DECLARES_METHOD → gui.server_events.conditions.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.server_events.conditions.CONST_CONTAINER — DECLARES_METHOD → gui.server_events.conditions.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.server_events.conditions.CONST_CONTAINER — DECLARES_METHOD → gui.server_events.conditions.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.server_events.conditions.CONST_CONTAINER — DECLARES_METHOD → gui.server_events.conditions.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.server_events.conditions.CONST_CONTAINER — DECLARES_METHOD → gui.server_events.conditions.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.server_events.conditions.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions.ClanKills — DECLARES_METHOD → gui.server_events.conditions.ClanKills.getCamos2ids (Runtime class dictionary)
- gui.server_events.conditions.ClanKills — DECLARES_METHOD → gui.server_events.conditions.ClanKills.isNegative (Runtime class dictionary)
- gui.server_events.conditions.ClanKills — DECLARES_METHOD → gui.server_events.conditions.ClanKills.negate (Runtime class dictionary)
- gui.server_events.conditions.ClanKills — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.ClanKills — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.CorrespondedCamouflage — DECLARES_METHOD → gui.server_events.conditions.CorrespondedCamouflage.getValue (Runtime class dictionary)
- gui.server_events.conditions.CorrespondedCamouflage — DECLARES_METHOD → gui.server_events.conditions.CorrespondedCamouflage.negate (Runtime class dictionary)
- gui.server_events.conditions.CorrespondedCamouflage — INHERITS → gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.CritCondition — DECLARES_METHOD → gui.server_events.conditions.CritCondition.getCritName (Runtime class dictionary)
- gui.server_events.conditions.CritCondition — DECLARES_METHOD → gui.server_events.conditions.CritCondition.getCritType (Runtime class dictionary)
- gui.server_events.conditions.CritCondition — DECLARES_METHOD → gui.server_events.conditions.CritCondition.isNegative (Runtime class dictionary)
- gui.server_events.conditions.CritCondition — DECLARES_METHOD → gui.server_events.conditions.CritCondition.negate (Runtime class dictionary)
- gui.server_events.conditions.CritCondition — DECLARES_PROPERTY → gui.server_events.conditions.CritCondition.relation (Runtime property descriptor)
- gui.server_events.conditions.CritCondition — DECLARES_PROPERTY → gui.server_events.conditions.CritCondition.relationValue (Runtime property descriptor)
- gui.server_events.conditions.CritCondition — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.CritCondition — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.CritsGroup — DECLARES_METHOD → gui.server_events.conditions.CritsGroup.getCrits (Runtime class dictionary)
- gui.server_events.conditions.CritsGroup — DECLARES_METHOD → gui.server_events.conditions.CritsGroup.isNegative (Runtime class dictionary)
- gui.server_events.conditions.CritsGroup — DECLARES_METHOD → gui.server_events.conditions.CritsGroup.negate (Runtime class dictionary)
- gui.server_events.conditions.CritsGroup — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.CritsGroup — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.Cumulativable — DECLARES_METHOD → gui.server_events.conditions.Cumulativable._Cumulativable__getCurrentBattleProgDiff (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable — DECLARES_METHOD → gui.server_events.conditions.Cumulativable._Cumulativable__getProgDiff (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable — DECLARES_METHOD → gui.server_events.conditions.Cumulativable._Cumulativable__isProgressCompleted (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable — DECLARES_METHOD → gui.server_events.conditions.Cumulativable._parseProgress (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable — DECLARES_METHOD → gui.server_events.conditions.Cumulativable.getBonusData (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable — DECLARES_METHOD → gui.server_events.conditions.Cumulativable.getKey (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable — DECLARES_METHOD → gui.server_events.conditions.Cumulativable.getProgressPerGroup (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable — DECLARES_METHOD → gui.server_events.conditions.Cumulativable.getTotalValue (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable — DECLARES_METHOD → gui.server_events.conditions.Cumulativable.getUserString (Runtime class dictionary)
- gui.server_events.conditions.Cumulativable — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.CumulativeResult — DECLARES_METHOD → gui.server_events.conditions.CumulativeResult._CumulativeResult__getLabelString (Runtime class dictionary)
- gui.server_events.conditions.CumulativeResult — DECLARES_METHOD → gui.server_events.conditions.CumulativeResult.getBonusData (Runtime class dictionary)
- gui.server_events.conditions.CumulativeResult — DECLARES_METHOD → gui.server_events.conditions.CumulativeResult.getKey (Runtime class dictionary)
- gui.server_events.conditions.CumulativeResult — DECLARES_METHOD → gui.server_events.conditions.CumulativeResult.getTotalValue (Runtime class dictionary)
- gui.server_events.conditions.CumulativeResult — DECLARES_METHOD → gui.server_events.conditions.CumulativeResult.getUserString (Runtime class dictionary)
- gui.server_events.conditions.CumulativeResult — DECLARES_PROPERTY → gui.server_events.conditions.CumulativeResult.keyName (Runtime property descriptor)
- gui.server_events.conditions.CumulativeResult — INHERITS → gui.server_events.conditions.Cumulativable (Runtime class __bases__)
- gui.server_events.conditions.CumulativeSum — DECLARES_METHOD → gui.server_events.conditions.CumulativeSum.getBonusData (Runtime class dictionary)
- gui.server_events.conditions.CumulativeSum — DECLARES_METHOD → gui.server_events.conditions.CumulativeSum.getKey (Runtime class dictionary)
- gui.server_events.conditions.CumulativeSum — DECLARES_METHOD → gui.server_events.conditions.CumulativeSum.getTotalValue (Runtime class dictionary)
- gui.server_events.conditions.CumulativeSum — INHERITS → gui.server_events.conditions.Cumulativable (Runtime class __bases__)
- gui.server_events.conditions.Customization — DECLARES_METHOD → gui.server_events.conditions.Customization.getValue (Runtime class dictionary)
- gui.server_events.conditions.Customization — DECLARES_METHOD → gui.server_events.conditions.Customization.negate (Runtime class dictionary)
- gui.server_events.conditions.Customization — INHERITS → gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.DailyXPFactor — DECLARES_METHOD → gui.server_events.conditions.DailyXPFactor._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.DailyXPFactor — DECLARES_METHOD → gui.server_events.conditions.DailyXPFactor.negate (Runtime class dictionary)
- gui.server_events.conditions.DailyXPFactor — INHERITS → gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.FirstBlood — DECLARES_METHOD → gui.server_events.conditions.FirstBlood.getValue (Runtime class dictionary)
- gui.server_events.conditions.FirstBlood — DECLARES_METHOD → gui.server_events.conditions.FirstBlood.negate (Runtime class dictionary)
- gui.server_events.conditions.FirstBlood — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.FirstBlood — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.GROUP_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.conditions.GlobalRating — DECLARES_METHOD → gui.server_events.conditions.GlobalRating._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.GlobalRating — DECLARES_METHOD → gui.server_events.conditions.GlobalRating.negate (Runtime class dictionary)
- gui.server_events.conditions.GlobalRating — DECLARES_PROPERTY → gui.server_events.conditions.GlobalRating.relation (Runtime property descriptor)
- gui.server_events.conditions.GlobalRating — DECLARES_PROPERTY → gui.server_events.conditions.GlobalRating.relationValue (Runtime property descriptor)
- gui.server_events.conditions.GlobalRating — INHERITS → gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.init (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.start (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_METHOD → gui.server_events.conditions.IEventsCache.update (Runtime class dictionary)
- gui.server_events.conditions.IEventsCache — DECLARES_PROPERTY → gui.server_events.conditions.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.conditions.IEventsCache — DECLARES_PROPERTY → gui.server_events.conditions.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.conditions.IEventsCache — DECLARES_PROPERTY → gui.server_events.conditions.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.conditions.IEventsCache — DECLARES_PROPERTY → gui.server_events.conditions.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.conditions.IEventsCache — DECLARES_PROPERTY → gui.server_events.conditions.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.conditions.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions.IGR — DECLARES_METHOD → gui.server_events.conditions.IGR._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.IGR — DECLARES_METHOD → gui.server_events.conditions.IGR.getIgrTypes (Runtime class dictionary)
- gui.server_events.conditions.IGR — DECLARES_METHOD → gui.server_events.conditions.IGR.negate (Runtime class dictionary)
- gui.server_events.conditions.IGR — DECLARES_METHOD → gui.server_events.conditions.IGR.update (Runtime class dictionary)
- gui.server_events.conditions.IGR — INHERITS → gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.IGR — INHERITS → gui.server_events.conditions._Updatable (Runtime class __bases__)
- gui.server_events.conditions.IIGRController — DECLARES_METHOD → gui.server_events.conditions.IIGRController.getRoomType (Runtime class dictionary)
- gui.server_events.conditions.IIGRController — DECLARES_METHOD → gui.server_events.conditions.IIGRController.getXPFactor (Runtime class dictionary)
- gui.server_events.conditions.IIGRController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.server_events.conditions.IItemsCache — DECLARES_METHOD → gui.server_events.conditions.IItemsCache.fini (Runtime class dictionary)
- gui.server_events.conditions.IItemsCache — DECLARES_METHOD → gui.server_events.conditions.IItemsCache.init (Runtime class dictionary)
- gui.server_events.conditions.IItemsCache — DECLARES_METHOD → gui.server_events.conditions.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.server_events.conditions.IItemsCache — DECLARES_METHOD → gui.server_events.conditions.IItemsCache.update (Runtime class dictionary)
- gui.server_events.conditions.IItemsCache — DECLARES_PROPERTY → gui.server_events.conditions.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.server_events.conditions.IItemsCache — DECLARES_PROPERTY → gui.server_events.conditions.IItemsCache.items (Runtime property descriptor)
- gui.server_events.conditions.IItemsCache — DECLARES_PROPERTY → gui.server_events.conditions.IItemsCache.waitForSync (Runtime property descriptor)
- gui.server_events.conditions.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getState (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getTier (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — DECLARES_METHOD → gui.server_events.conditions.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.server_events.conditions.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.server_events.conditions.InClan — DECLARES_METHOD → gui.server_events.conditions.InClan._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.InClan — DECLARES_METHOD → gui.server_events.conditions.InClan.getClanIds (Runtime class dictionary)
- gui.server_events.conditions.InClan — DECLARES_METHOD → gui.server_events.conditions.InClan.isNegative (Runtime class dictionary)
- gui.server_events.conditions.InClan — DECLARES_METHOD → gui.server_events.conditions.InClan.negate (Runtime class dictionary)
- gui.server_events.conditions.InClan — INHERITS → gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.InstalledItemCondition — DECLARES_METHOD → gui.server_events.conditions.InstalledItemCondition._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.InstalledItemCondition — DECLARES_METHOD → gui.server_events.conditions.InstalledItemCondition.getItemType (Runtime class dictionary)
- gui.server_events.conditions.InstalledItemCondition — DECLARES_METHOD → gui.server_events.conditions.InstalledItemCondition.getItemsList (Runtime class dictionary)
- gui.server_events.conditions.InstalledItemCondition — DECLARES_METHOD → gui.server_events.conditions.InstalledItemCondition.isNegative (Runtime class dictionary)
- gui.server_events.conditions.InstalledItemCondition — DECLARES_METHOD → gui.server_events.conditions.InstalledItemCondition.negate (Runtime class dictionary)
- gui.server_events.conditions.InstalledItemCondition — INHERITS → gui.server_events.conditions._VehicleRequirement (Runtime class __bases__)
- gui.server_events.conditions.InstalledModulesOnVehicle — DECLARES_METHOD → gui.server_events.conditions.InstalledModulesOnVehicle._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.InstalledModulesOnVehicle — DECLARES_METHOD → gui.server_events.conditions.InstalledModulesOnVehicle.getModulesConditions (Runtime class dictionary)
- gui.server_events.conditions.InstalledModulesOnVehicle — DECLARES_METHOD → gui.server_events.conditions.InstalledModulesOnVehicle.negate (Runtime class dictionary)
- gui.server_events.conditions.InstalledModulesOnVehicle — INHERITS → gui.server_events.conditions._VehicleRequirement (Runtime class __bases__)
- gui.server_events.conditions.MultiStunEvent — DECLARES_METHOD → gui.server_events.conditions.MultiStunEvent.isNegative (Runtime class dictionary)
- gui.server_events.conditions.MultiStunEvent — DECLARES_METHOD → gui.server_events.conditions.MultiStunEvent.negate (Runtime class dictionary)
- gui.server_events.conditions.MultiStunEvent — DECLARES_PROPERTY → gui.server_events.conditions.MultiStunEvent.relation (Runtime property descriptor)
- gui.server_events.conditions.MultiStunEvent — DECLARES_PROPERTY → gui.server_events.conditions.MultiStunEvent.relationValue (Runtime property descriptor)
- gui.server_events.conditions.MultiStunEvent — DECLARES_PROPERTY → gui.server_events.conditions.MultiStunEvent.stunnedByShot (Runtime property descriptor)
- gui.server_events.conditions.MultiStunEvent — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.MultiStunEvent — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.OrGroup — DECLARES_METHOD → gui.server_events.conditions.OrGroup._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.OrGroup — INHERITS → gui.server_events.conditions._ConditionsGroup (Runtime class __bases__)
- gui.server_events.conditions.PremiumAccount — DECLARES_METHOD → gui.server_events.conditions.PremiumAccount._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.PremiumAccount — DECLARES_METHOD → gui.server_events.conditions.PremiumAccount.isPremiumNeeded (Runtime class dictionary)
- gui.server_events.conditions.PremiumAccount — DECLARES_METHOD → gui.server_events.conditions.PremiumAccount.negate (Runtime class dictionary)
- gui.server_events.conditions.PremiumAccount — INHERITS → gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.PremiumPlusAccount — DECLARES_METHOD → gui.server_events.conditions.PremiumPlusAccount._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.PremiumPlusAccount — DECLARES_METHOD → gui.server_events.conditions.PremiumPlusAccount.isPremiumNeeded (Runtime class dictionary)
- gui.server_events.conditions.PremiumPlusAccount — DECLARES_METHOD → gui.server_events.conditions.PremiumPlusAccount.negate (Runtime class dictionary)
- gui.server_events.conditions.PremiumPlusAccount — INHERITS → gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.PremiumVehicle — DECLARES_METHOD → gui.server_events.conditions.PremiumVehicle._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.PremiumVehicle — DECLARES_METHOD → gui.server_events.conditions.PremiumVehicle.getFilterCriteria (Runtime class dictionary)
- gui.server_events.conditions.PremiumVehicle — DECLARES_METHOD → gui.server_events.conditions.PremiumVehicle.negate (Runtime class dictionary)
- gui.server_events.conditions.PremiumVehicle — INHERITS → gui.server_events.conditions._VehicleRequirement (Runtime class __bases__)
- gui.server_events.conditions.QUESTS — DECLARES_METHOD → gui.server_events.conditions.QUESTS.getActionDescription (Runtime class dictionary)
- gui.server_events.conditions.QUESTS — DECLARES_METHOD → gui.server_events.conditions.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.server_events.conditions.QUESTS — DECLARES_METHOD → gui.server_events.conditions.QUESTS.getBonusName (Runtime class dictionary)
- gui.server_events.conditions.QUESTS — DECLARES_METHOD → gui.server_events.conditions.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.server_events.conditions.QUESTS — DECLARES_METHOD → gui.server_events.conditions.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.server_events.conditions.QUESTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.conditions.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.conditions.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.conditions.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.conditions.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.conditions.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.conditions.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.conditions.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.server_events.conditions.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions.RESEARCH_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.server_events.conditions.StaticMapsTrainingWin — DECLARES_METHOD → gui.server_events.conditions.StaticMapsTrainingWin.getCustomDescription (Runtime class dictionary)
- gui.server_events.conditions.StaticMapsTrainingWin — INHERITS → gui.server_events.conditions.Win (Runtime class __bases__)
- gui.server_events.conditions.Survive — DECLARES_METHOD → gui.server_events.conditions.Survive.getValue (Runtime class dictionary)
- gui.server_events.conditions.Survive — DECLARES_METHOD → gui.server_events.conditions.Survive.negate (Runtime class dictionary)
- gui.server_events.conditions.Survive — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.Survive — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.TokenQuestToken — DECLARES_METHOD → gui.server_events.conditions.TokenQuestToken._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.TokenQuestToken — INHERITS → gui.server_events.conditions.Token (Runtime class __bases__)
- gui.server_events.conditions.Token — DECLARES_METHOD → gui.server_events.conditions.Token._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.Token — DECLARES_METHOD → gui.server_events.conditions.Token.getConsumeCount (Runtime class dictionary)
- gui.server_events.conditions.Token — DECLARES_METHOD → gui.server_events.conditions.Token.getID (Runtime class dictionary)
- gui.server_events.conditions.Token — DECLARES_METHOD → gui.server_events.conditions.Token.getImage (Runtime class dictionary)
- gui.server_events.conditions.Token — DECLARES_METHOD → gui.server_events.conditions.Token.getNeededCount (Runtime class dictionary)
- gui.server_events.conditions.Token — DECLARES_METHOD → gui.server_events.conditions.Token.getReceivedCount (Runtime class dictionary)
- gui.server_events.conditions.Token — DECLARES_METHOD → gui.server_events.conditions.Token.getStyleID (Runtime class dictionary)
- gui.server_events.conditions.Token — DECLARES_METHOD → gui.server_events.conditions.Token.getUserName (Runtime class dictionary)
- gui.server_events.conditions.Token — DECLARES_METHOD → gui.server_events.conditions.Token.getWebID (Runtime class dictionary)
- gui.server_events.conditions.Token — DECLARES_METHOD → gui.server_events.conditions.Token.isConsumable (Runtime class dictionary)
- gui.server_events.conditions.Token — DECLARES_METHOD → gui.server_events.conditions.Token.isDailyQuest (Runtime class dictionary)
- gui.server_events.conditions.Token — DECLARES_METHOD → gui.server_events.conditions.Token.isDisplayable (Runtime class dictionary)
- gui.server_events.conditions.Token — DECLARES_METHOD → gui.server_events.conditions.Token.isOnSale (Runtime class dictionary)
- gui.server_events.conditions.Token — DECLARES_METHOD → gui.server_events.conditions.Token.negate (Runtime class dictionary)
- gui.server_events.conditions.Token — INHERITS → gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.UnitResults — DECLARES_METHOD → gui.server_events.conditions.UnitResults.getResults (Runtime class dictionary)
- gui.server_events.conditions.UnitResults — DECLARES_METHOD → gui.server_events.conditions.UnitResults.getUnitKey (Runtime class dictionary)
- gui.server_events.conditions.UnitResults — DECLARES_METHOD → gui.server_events.conditions.UnitResults.getUnitVehDamage (Runtime class dictionary)
- gui.server_events.conditions.UnitResults — DECLARES_METHOD → gui.server_events.conditions.UnitResults.getUnitVehKills (Runtime class dictionary)
- gui.server_events.conditions.UnitResults — DECLARES_METHOD → gui.server_events.conditions.UnitResults.isAllAlive (Runtime class dictionary)
- gui.server_events.conditions.UnitResults — DECLARES_METHOD → gui.server_events.conditions.UnitResults.negate (Runtime class dictionary)
- gui.server_events.conditions.UnitResults — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.UnitResults — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.VehicleBlockedByArmor — DECLARES_METHOD → gui.server_events.conditions.VehicleBlockedByArmor.getLabelKey (Runtime class dictionary)
- gui.server_events.conditions.VehicleBlockedByArmor — DECLARES_METHOD → gui.server_events.conditions.VehicleBlockedByArmor.getVehiclesData (Runtime class dictionary)
- gui.server_events.conditions.VehicleBlockedByArmor — INHERITS → gui.server_events.conditions._CountOrTotalEventsCondition (Runtime class __bases__)
- gui.server_events.conditions.VehicleDamageCumulative — DECLARES_METHOD → gui.server_events.conditions.VehicleDamageCumulative.getBonusData (Runtime class dictionary)
- gui.server_events.conditions.VehicleDamageCumulative — DECLARES_METHOD → gui.server_events.conditions.VehicleDamageCumulative.getKey (Runtime class dictionary)
- gui.server_events.conditions.VehicleDamageCumulative — DECLARES_METHOD → gui.server_events.conditions.VehicleDamageCumulative.getTotalValue (Runtime class dictionary)
- gui.server_events.conditions.VehicleDamageCumulative — DECLARES_METHOD → gui.server_events.conditions.VehicleDamageCumulative.getUserString (Runtime class dictionary)
- gui.server_events.conditions.VehicleDamageCumulative — INHERITS → gui.server_events.conditions.Cumulativable (Runtime class __bases__)
- gui.server_events.conditions.VehicleDamageCumulative — INHERITS → gui.server_events.conditions.VehicleDamage (Runtime class __bases__)
- gui.server_events.conditions.VehicleDamage — DECLARES_METHOD → gui.server_events.conditions.VehicleDamage.getLabelKey (Runtime class dictionary)
- gui.server_events.conditions.VehicleDamage — DECLARES_METHOD → gui.server_events.conditions.VehicleDamage.getVehiclesData (Runtime class dictionary)
- gui.server_events.conditions.VehicleDamage — INHERITS → gui.server_events.conditions._CountOrTotalEventsCondition (Runtime class __bases__)
- gui.server_events.conditions.VehicleDescr — DECLARES_METHOD → gui.server_events.conditions.VehicleDescr._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.VehicleDescr — DECLARES_METHOD → gui.server_events.conditions.VehicleDescr._postProcessCriteria (Runtime class dictionary)
- gui.server_events.conditions.VehicleDescr — DECLARES_METHOD → gui.server_events.conditions.VehicleDescr.clearItemsCache (Runtime class dictionary)
- gui.server_events.conditions.VehicleDescr — DECLARES_METHOD → gui.server_events.conditions.VehicleDescr.getVehiclesList (Runtime class dictionary)
- gui.server_events.conditions.VehicleDescr — DECLARES_METHOD → gui.server_events.conditions.VehicleDescr.negate (Runtime class dictionary)
- gui.server_events.conditions.VehicleDescr — DECLARES_METHOD → gui.server_events.conditions.VehicleDescr.update (Runtime class dictionary)
- gui.server_events.conditions.VehicleDescr — INHERITS → gui.server_events.conditions._Updatable (Runtime class __bases__)
- gui.server_events.conditions.VehicleDescr — INHERITS → gui.server_events.conditions._VehicleRequirement (Runtime class __bases__)
- gui.server_events.conditions.VehicleDescr — INHERITS → gui.server_events.conditions._VehsListParser (Runtime class __bases__)
- gui.server_events.conditions.VehicleKillsCumulative — DECLARES_METHOD → gui.server_events.conditions.VehicleKillsCumulative.getBonusData (Runtime class dictionary)
- gui.server_events.conditions.VehicleKillsCumulative — DECLARES_METHOD → gui.server_events.conditions.VehicleKillsCumulative.getKey (Runtime class dictionary)
- gui.server_events.conditions.VehicleKillsCumulative — DECLARES_METHOD → gui.server_events.conditions.VehicleKillsCumulative.getTotalValue (Runtime class dictionary)
- gui.server_events.conditions.VehicleKillsCumulative — DECLARES_METHOD → gui.server_events.conditions.VehicleKillsCumulative.getUserString (Runtime class dictionary)
- gui.server_events.conditions.VehicleKillsCumulative — INHERITS → gui.server_events.conditions.Cumulativable (Runtime class __bases__)
- gui.server_events.conditions.VehicleKillsCumulative — INHERITS → gui.server_events.conditions.VehicleKills (Runtime class __bases__)
- gui.server_events.conditions.VehicleKills — DECLARES_METHOD → gui.server_events.conditions.VehicleKills.getLabelKey (Runtime class dictionary)
- gui.server_events.conditions.VehicleKills — DECLARES_METHOD → gui.server_events.conditions.VehicleKills.getVehiclesData (Runtime class dictionary)
- gui.server_events.conditions.VehicleKills — DECLARES_METHOD → gui.server_events.conditions.VehicleKills.negate (Runtime class dictionary)
- gui.server_events.conditions.VehicleKills — INHERITS → gui.server_events.conditions._VehsListCondition (Runtime class __bases__)
- gui.server_events.conditions.VehicleStunCumulative — DECLARES_METHOD → gui.server_events.conditions.VehicleStunCumulative.getBonusData (Runtime class dictionary)
- gui.server_events.conditions.VehicleStunCumulative — DECLARES_METHOD → gui.server_events.conditions.VehicleStunCumulative.getKey (Runtime class dictionary)
- gui.server_events.conditions.VehicleStunCumulative — DECLARES_METHOD → gui.server_events.conditions.VehicleStunCumulative.getLabelKey (Runtime class dictionary)
- gui.server_events.conditions.VehicleStunCumulative — DECLARES_METHOD → gui.server_events.conditions.VehicleStunCumulative.getTotalValue (Runtime class dictionary)
- gui.server_events.conditions.VehicleStunCumulative — DECLARES_METHOD → gui.server_events.conditions.VehicleStunCumulative.getUserString (Runtime class dictionary)
- gui.server_events.conditions.VehicleStunCumulative — INHERITS → gui.server_events.conditions.Cumulativable (Runtime class __bases__)
- gui.server_events.conditions.VehicleStunCumulative — INHERITS → gui.server_events.conditions.VehicleStun (Runtime class __bases__)
- gui.server_events.conditions.VehicleStun — DECLARES_METHOD → gui.server_events.conditions.VehicleStun.getLabelKey (Runtime class dictionary)
- gui.server_events.conditions.VehicleStun — DECLARES_METHOD → gui.server_events.conditions.VehicleStun.getVehiclesData (Runtime class dictionary)
- gui.server_events.conditions.VehicleStun — INHERITS → gui.server_events.conditions._CountOrTotalEventsCondition (Runtime class __bases__)
- gui.server_events.conditions.VehiclesOwned — DECLARES_METHOD → gui.server_events.conditions.VehiclesOwned._checkVehicle (Runtime class dictionary)
- gui.server_events.conditions.VehiclesOwned — INHERITS → gui.server_events.conditions._VehsListRequirement (Runtime class __bases__)
- gui.server_events.conditions.VehiclesUnlocked — DECLARES_METHOD → gui.server_events.conditions.VehiclesUnlocked._checkVehicle (Runtime class dictionary)
- gui.server_events.conditions.VehiclesUnlocked — DECLARES_METHOD → gui.server_events.conditions.VehiclesUnlocked._getDefaultCriteria (Runtime class dictionary)
- gui.server_events.conditions.VehiclesUnlocked — INHERITS → gui.server_events.conditions._VehsListRequirement (Runtime class __bases__)
- gui.server_events.conditions.Win — DECLARES_METHOD → gui.server_events.conditions.Win.getValue (Runtime class dictionary)
- gui.server_events.conditions.Win — DECLARES_METHOD → gui.server_events.conditions.Win.negate (Runtime class dictionary)
- gui.server_events.conditions.Win — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions.Win — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions.WotPlus — DECLARES_METHOD → gui.server_events.conditions.WotPlus._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.WotPlus — DECLARES_METHOD → gui.server_events.conditions.WotPlus.isWotPlusNeeded (Runtime class dictionary)
- gui.server_events.conditions.WotPlus — DECLARES_METHOD → gui.server_events.conditions.WotPlus.negate (Runtime class dictionary)
- gui.server_events.conditions.WotPlus — INHERITS → gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions.XPMultipliedVehicle — DECLARES_METHOD → gui.server_events.conditions.XPMultipliedVehicle._isAvailable (Runtime class dictionary)
- gui.server_events.conditions.XPMultipliedVehicle — DECLARES_METHOD → gui.server_events.conditions.XPMultipliedVehicle.getValue (Runtime class dictionary)
- gui.server_events.conditions.XPMultipliedVehicle — DECLARES_METHOD → gui.server_events.conditions.XPMultipliedVehicle.isAvailableReason (Runtime class dictionary)
- gui.server_events.conditions.XPMultipliedVehicle — DECLARES_METHOD → gui.server_events.conditions.XPMultipliedVehicle.negate (Runtime class dictionary)
- gui.server_events.conditions.XPMultipliedVehicle — INHERITS → gui.server_events.conditions._VehicleRequirement (Runtime class __bases__)
- gui.server_events.conditions._AvailabilityCheckable — DECLARES_METHOD → gui.server_events.conditions._AvailabilityCheckable._isAvailable (Runtime class dictionary)
- gui.server_events.conditions._AvailabilityCheckable — DECLARES_METHOD → gui.server_events.conditions._AvailabilityCheckable.isAvailable (Runtime class dictionary)
- gui.server_events.conditions._AvailabilityCheckable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions._ConditionsGroup — DECLARES_METHOD → gui.server_events.conditions._ConditionsGroup._addNewCondition (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup — DECLARES_METHOD → gui.server_events.conditions._ConditionsGroup._sortItems (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup — DECLARES_METHOD → gui.server_events.conditions._ConditionsGroup.add (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup — DECLARES_METHOD → gui.server_events.conditions._ConditionsGroup.find (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup — DECLARES_METHOD → gui.server_events.conditions._ConditionsGroup.findAll (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup — DECLARES_METHOD → gui.server_events.conditions._ConditionsGroup.getName (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup — DECLARES_METHOD → gui.server_events.conditions._ConditionsGroup.getSortedItems (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup — DECLARES_METHOD → gui.server_events.conditions._ConditionsGroup.isAvailable (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup — DECLARES_METHOD → gui.server_events.conditions._ConditionsGroup.isEmpty (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup — DECLARES_METHOD → gui.server_events.conditions._ConditionsGroup.isHidden (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup — DECLARES_METHOD → gui.server_events.conditions._ConditionsGroup.negate (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup — DECLARES_METHOD → gui.server_events.conditions._ConditionsGroup.remove (Runtime class dictionary)
- gui.server_events.conditions._ConditionsGroup — DECLARES_PROPERTY → gui.server_events.conditions._ConditionsGroup.classType (Runtime property descriptor)
- gui.server_events.conditions._ConditionsGroup — INHERITS → gui.server_events.conditions._AvailabilityCheckable (Runtime class __bases__)
- gui.server_events.conditions._ConditionsGroup — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions._ConditionsGroup — INHERITS → gui.server_events.conditions._Typeable (Runtime class __bases__)
- gui.server_events.conditions._Condition — DECLARES_METHOD → gui.server_events.conditions._Condition.clearItemsCache (Runtime class dictionary)
- gui.server_events.conditions._Condition — DECLARES_METHOD → gui.server_events.conditions._Condition.getCustomDescription (Runtime class dictionary)
- gui.server_events.conditions._Condition — DECLARES_METHOD → gui.server_events.conditions._Condition.getCustomTitle (Runtime class dictionary)
- gui.server_events.conditions._Condition — DECLARES_METHOD → gui.server_events.conditions._Condition.getData (Runtime class dictionary)
- gui.server_events.conditions._Condition — DECLARES_METHOD → gui.server_events.conditions._Condition.getName (Runtime class dictionary)
- gui.server_events.conditions._Condition — DECLARES_METHOD → gui.server_events.conditions._Condition.getProgressID (Runtime class dictionary)
- gui.server_events.conditions._Condition — DECLARES_METHOD → gui.server_events.conditions._Condition.getUniqueName (Runtime class dictionary)
- gui.server_events.conditions._Condition — DECLARES_METHOD → gui.server_events.conditions._Condition.getValue (Runtime class dictionary)
- gui.server_events.conditions._Condition — DECLARES_METHOD → gui.server_events.conditions._Condition.isHidden (Runtime class dictionary)
- gui.server_events.conditions._Condition — DECLARES_PROPERTY → gui.server_events.conditions._Condition.classType (Runtime property descriptor)
- gui.server_events.conditions._Condition — DECLARES_PROPERTY → gui.server_events.conditions._Condition.progressID (Runtime property descriptor)
- gui.server_events.conditions._Condition — INHERITS → gui.server_events.conditions._Typeable (Runtime class __bases__)
- gui.server_events.conditions._CountOrTotalEventsCondition — DECLARES_METHOD → gui.server_events.conditions._CountOrTotalEventsCondition.isEventCount (Runtime class dictionary)
- gui.server_events.conditions._CountOrTotalEventsCondition — INHERITS → gui.server_events.conditions._VehsListCondition (Runtime class __bases__)
- gui.server_events.conditions._DossierValue — DECLARES_METHOD → gui.server_events.conditions._DossierValue._checkDossier (Runtime class dictionary)
- gui.server_events.conditions._DossierValue — DECLARES_METHOD → gui.server_events.conditions._DossierValue.negate (Runtime class dictionary)
- gui.server_events.conditions._DossierValue — DECLARES_PROPERTY → gui.server_events.conditions._DossierValue.average (Runtime property descriptor)
- gui.server_events.conditions._DossierValue — DECLARES_PROPERTY → gui.server_events.conditions._DossierValue.recordName (Runtime property descriptor)
- gui.server_events.conditions._DossierValue — DECLARES_PROPERTY → gui.server_events.conditions._DossierValue.relation (Runtime property descriptor)
- gui.server_events.conditions._DossierValue — DECLARES_PROPERTY → gui.server_events.conditions._DossierValue.relationValue (Runtime property descriptor)
- gui.server_events.conditions._DossierValue — INHERITS → gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions._Negatable — DECLARES_METHOD → gui.server_events.conditions._Negatable.negate (Runtime class dictionary)
- gui.server_events.conditions._Negatable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions._RELATIONS_SCHEME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.conditions._RELATIONS — DECLARES_METHOD → gui.server_events.conditions._RELATIONS.getOppositeRelation (Runtime class dictionary)
- gui.server_events.conditions._RELATIONS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.conditions._Requirement — INHERITS → gui.server_events.conditions._AvailabilityCheckable (Runtime class __bases__)
- gui.server_events.conditions._Requirement — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions._Requirement — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions._Typeable — DECLARES_PROPERTY → gui.server_events.conditions._Typeable.classType (Runtime property descriptor)
- gui.server_events.conditions._Typeable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions._Updatable — DECLARES_METHOD → gui.server_events.conditions._Updatable.update (Runtime class dictionary)
- gui.server_events.conditions._Updatable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions._VehicleRequirement — DECLARES_METHOD → gui.server_events.conditions._VehicleRequirement._isAvailable (Runtime class dictionary)
- gui.server_events.conditions._VehicleRequirement — INHERITS → gui.server_events.conditions._Requirement (Runtime class __bases__)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.clearItemsCache (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getAttackReason (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getAttackReasonIdx (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getBeyondVisionRadius (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getClassesDiversity (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getDamageDealt (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getDirectHitsReceived (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getDistance (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getEnemyIsNotSpotted (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getFireStarted (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getLabelKey (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getSpotEnemy (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getTimeLimit (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getVehiclesData (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getVehiclesList (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getWhileFullHealth (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getWhileInvisible (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getWhileMovingAtSpeed (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.getwhileEnemyInvisible (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.isNegative (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.negate (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_METHOD → gui.server_events.conditions._VehsListCondition.parseFilters (Runtime class dictionary)
- gui.server_events.conditions._VehsListCondition — DECLARES_PROPERTY → gui.server_events.conditions._VehsListCondition.data (Runtime property descriptor)
- gui.server_events.conditions._VehsListCondition — DECLARES_PROPERTY → gui.server_events.conditions._VehsListCondition.relation (Runtime property descriptor)
- gui.server_events.conditions._VehsListCondition — DECLARES_PROPERTY → gui.server_events.conditions._VehsListCondition.relationValue (Runtime property descriptor)
- gui.server_events.conditions._VehsListCondition — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.server_events.conditions._VehsListCondition — INHERITS → gui.server_events.conditions._VehsListParser (Runtime class __bases__)
- gui.server_events.conditions._VehsListParser — DECLARES_METHOD → gui.server_events.conditions._VehsListParser._clearItemsCache (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser — DECLARES_METHOD → gui.server_events.conditions._VehsListParser._getDefaultCriteria (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser — DECLARES_METHOD → gui.server_events.conditions._VehsListParser._getVehiclesCache (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser — DECLARES_METHOD → gui.server_events.conditions._VehsListParser._getVehiclesList (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser — DECLARES_METHOD → gui.server_events.conditions._VehsListParser._isAnyVehicleAcceptable (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser — DECLARES_METHOD → gui.server_events.conditions._VehsListParser._parseFilters (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser — DECLARES_METHOD → gui.server_events.conditions._VehsListParser._postProcessCriteria (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser — DECLARES_METHOD → gui.server_events.conditions._VehsListParser.getFilterCriteria (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser — DECLARES_METHOD → gui.server_events.conditions._VehsListParser.isAnyVehicleAcceptable (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser — DECLARES_METHOD → gui.server_events.conditions._VehsListParser.parseClasses (Runtime class dictionary)
- gui.server_events.conditions._VehsListParser — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.conditions._VehsListRequirement — DECLARES_METHOD → gui.server_events.conditions._VehsListRequirement._checkVehicle (Runtime class dictionary)
- gui.server_events.conditions._VehsListRequirement — DECLARES_METHOD → gui.server_events.conditions._VehsListRequirement._isAvailable (Runtime class dictionary)
- gui.server_events.conditions._VehsListRequirement — INHERITS → gui.server_events.conditions._AvailabilityCheckable (Runtime class __bases__)
- gui.server_events.conditions._VehsListRequirement — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- gui.server_events.conditions._VehsListRequirement — INHERITS → gui.server_events.conditions._VehsListCondition (Runtime class __bases__)
- gui.server_events.conditions.abstractproperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.server_events.conditions — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.server_events.conditions — IMPORTS → constants (Runtime module namespace reference)
- gui.server_events.conditions — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.server_events.conditions — IMPORTS → gui.server_events.events_constants (Runtime module namespace reference)
- gui.server_events.conditions — IMPORTS → gui.server_events.formatters (Runtime module namespace reference)
- gui.server_events.conditions — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.server_events.conditions — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.server_events.conditions — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.server_events.conditions — IMPORTS → logging (Runtime module namespace reference)
- gui.server_events.conditions — IMPORTS → operator (Runtime module namespace reference)
- gui.server_events.conditions — IMPORTS → typing (Runtime module namespace reference)
- gui.server_events.conditions — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:07Z | runtime_introspection | Read-only REPL inventory: 471 symbols and 494 relationships.
