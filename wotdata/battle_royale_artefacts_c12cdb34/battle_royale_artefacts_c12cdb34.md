# battle_royale_artefacts runtime API

- Module: battle_royale_artefacts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:29Z
- Symbols: 144
- Resources: 0

## Runtime symbols

### battle_royale_artefacts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "ATTACK_REASON", 
    "ATTACK_REASON_INDICES", 
    "AdaptationHealthRestore", 
    "AfterburningBattleRoyale", 
    "ArcadeEquipmentConfigReader", 
    "AreaMarkerConfigReader", 
    "BRHealPoint", 
    "BRMinefield", 
    "BattleDescriptionConfigReader", 
    "Berserker", 
    "Bomber", 
    "BomberArcade", 
    "BomberArcadeWithOwnDamage", 
    "ConsumableSpawnBot", 
    "CorrodingShot", 
    "CountableConsumableConfigReader", 
    "DOTParams", 
    "Equipment", 
    "FireCircle", 
    "HOTParams", 
    "HealPointConfigReader", 
    "IS_CLIENT", 
    "InfluenceZone", 
    "Minefield", 
    "PREDEFINED_HEAL_GROUPS", 
    "R", 
    "RegenerationKit", 
    "Repairkit", 
    "RepairkitBattleRoyale", 
    "SERVER_TICK_LENGTH", 
    "SelfBuff", 
    "ShotPassion", 
    "Smoke", 
    "SmokeArcade", 
    "ThunderStrike", 
    "TooltipConfigReader", 
    "TrapPoint", 
    "Vector3", 
    "VehicleFactorsXmlReader", 
    "ZonesCircle", 
    "_ClientSpawnBotVisuals", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "division", 
    "getIntegralFormat", 
    "getNiceNumberFormat", 
    "i18n", 
    "stunConfig", 
    "text", 
    "vehicles"
  ]
}

### battle_royale_artefacts.ATTACK_REASON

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

### battle_royale_artefacts.ATTACK_REASON.getIndex

- Kind: method
- Signature: (cls, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.ATTACK_REASON", 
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

### battle_royale_artefacts.ATTACK_REASON.getValue

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.ATTACK_REASON", 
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

### battle_royale_artefacts.AdaptationHealthRestore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readBasicConfig", 
    "_readConfig", 
    "areaVisual", 
    "battleDescription", 
    "duration", 
    "immediatelyRestore", 
    "posteffectPrefab", 
    "restoringCoefficient", 
    "restoringCoefficientTeamMates", 
    "teamMateRestoringRadius"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale_artefacts.AdaptationHealthRestore._getDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.AdaptationHealthRestore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.AdaptationHealthRestore._prepareDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.AdaptationHealthRestore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.AdaptationHealthRestore._readBasicConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.AdaptationHealthRestore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.AdaptationHealthRestore._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.AdaptationHealthRestore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.AfterburningBattleRoyale

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readConfig", 
    "battleDescription", 
    "consumeSeconds", 
    "deploySeconds", 
    "enginePowerFactor", 
    "maxSpeedFactor", 
    "rechargeSeconds", 
    "updateVehicleAttrFactors", 
    "vehicleRotationSpeed"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale_artefacts.AfterburningBattleRoyale._getDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.AfterburningBattleRoyale", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.AfterburningBattleRoyale._prepareDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.AfterburningBattleRoyale", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.AfterburningBattleRoyale._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.AfterburningBattleRoyale", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.AfterburningBattleRoyale.updateVehicleAttrFactors

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.AfterburningBattleRoyale", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDescr", 
      "factors", 
      "aspect"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.ArcadeEquipmentConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_SHARED_ARCADE_SLOTS", 
    "initArcadeInformation", 
    "readArcadeInformation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_artefacts.ArcadeEquipmentConfigReader.initArcadeInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.ArcadeEquipmentConfigReader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.ArcadeEquipmentConfigReader.readArcadeInformation

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.ArcadeEquipmentConfigReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.AreaMarkerConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_MARKER_SLOTS_", 
    "initMarkerInformation", 
    "readMarkerConfig"
  ], 
  "bases": [
    "items.artefacts.BaseMarkerConfigReader"
  ]
}

### battle_royale_artefacts.AreaMarkerConfigReader.initMarkerInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.AreaMarkerConfigReader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.AreaMarkerConfigReader.readMarkerConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.AreaMarkerConfigReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.BRHealPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_prepareDescription", 
    "_readConfig", 
    "battleDescription", 
    "consumeAmmo", 
    "cooldownTime", 
    "depth", 
    "duration", 
    "expireByDamageReceived", 
    "healGroup", 
    "healPerTick", 
    "height", 
    "inactivationDelay", 
    "longDescription", 
    "longFilterAlert", 
    "radius", 
    "shortDescription", 
    "tickInterval", 
    "tooltipIdentifiers", 
    "wwsoundEquipmentUsed"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.CountableConsumableConfigReader", 
    "items.artefacts.HealPointConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale_artefacts.BRHealPoint._prepareDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.BRHealPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.BRHealPoint._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.BRHealPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.BRMinefield

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_readConfig", 
    "applyRadiusVisible", 
    "areaColor", 
    "areaLength", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "battleDescription", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "consumeAmmo", 
    "cooldownTime", 
    "disableAllyDamage", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "mineParams", 
    "noOwner", 
    "shortDescription", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Minefield", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale_artefacts.BRMinefield._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.BRMinefield", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.BattleDescriptionConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BATTLE_DESCRIPTION_SLOTS", 
    "initBattleDescriptionSlots", 
    "readBattleDescriptionConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_artefacts.BattleDescriptionConfigReader.initBattleDescriptionSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.BattleDescriptionConfigReader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.BattleDescriptionConfigReader.readBattleDescriptionConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.BattleDescriptionConfigReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.Berserker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_prepareDescription", 
    "_readConfig", 
    "dotParams"
  ], 
  "bases": [
    "battle_royale_artefacts.SelfBuff"
  ]
}

### battle_royale_artefacts.Berserker._prepareDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Berserker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.Berserker._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Berserker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.Bomber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_readConfig", 
    "antepositions", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "bombingMask", 
    "bombsNumber", 
    "consumeAmmo", 
    "cooldownTime", 
    "delay", 
    "deployTime", 
    "gravity", 
    "heights", 
    "influenceZone", 
    "lateropositions", 
    "longDescription", 
    "longFilterAlert", 
    "modelName", 
    "noOwner", 
    "piercingPower", 
    "shellCompactDescr", 
    "shootingDistance", 
    "shortDescription", 
    "soundEvent", 
    "speed", 
    "tooltipIdentifiers", 
    "tracerKind", 
    "waveFraction", 
    "wwsoundEquipmentUsed"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.CountableConsumableConfigReader", 
    "items.artefacts.BomberConfigReader"
  ]
}

### battle_royale_artefacts.Bomber._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Bomber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 2631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.BomberArcade

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_readConfig", 
    "antepositions", 
    "applyRadiusVisible", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "battleDescription", 
    "bombingMask", 
    "bombsNumber", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "consumeAmmo", 
    "cooldownTime", 
    "delay", 
    "deployTime", 
    "gravity", 
    "heights", 
    "influenceZone", 
    "lateropositions", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "modelName", 
    "noOwner", 
    "piercingPower", 
    "shellCompactDescr", 
    "shootingDistance", 
    "shortDescription", 
    "soundEvent", 
    "speed", 
    "tooltipIdentifiers", 
    "tracerKind", 
    "waveFraction", 
    "wwsoundEquipmentUsed"
  ], 
  "bases": [
    "items.artefacts.Bomber", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale_artefacts.BomberArcade._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.BomberArcade", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.BomberArcadeWithOwnDamage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readConfig", 
    "_readOwnDamageConfig", 
    "abilityRadius", 
    "antepositions", 
    "applyRadiusVisible", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "battleDescription", 
    "bombingMask", 
    "bombsNumber", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "consumeAmmo", 
    "cooldownTime", 
    "damageSpread", 
    "delay", 
    "deployTime", 
    "directHitRadius", 
    "gravity", 
    "heights", 
    "influenceZone", 
    "initOwnDamageParams", 
    "lateropositions", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "maxDamage", 
    "maxModuleDamage", 
    "minApplyRadius", 
    "minDamage", 
    "minModuleDamage", 
    "minStunTime", 
    "modelName", 
    "noOwner", 
    "piercingPower", 
    "shellCompactDescr", 
    "shootingDistance", 
    "shortDescription", 
    "soundEvent", 
    "speed", 
    "stunRadius", 
    "stunTime", 
    "tooltipIdentifiers", 
    "tracerKind", 
    "waveFraction", 
    "wwsoundEquipmentUsed"
  ], 
  "bases": [
    "items.artefacts.Bomber", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale_artefacts.BomberArcadeWithOwnDamage._getDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.BomberArcadeWithOwnDamage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.BomberArcadeWithOwnDamage._prepareDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.BomberArcadeWithOwnDamage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.BomberArcadeWithOwnDamage._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.BomberArcadeWithOwnDamage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.BomberArcadeWithOwnDamage._readOwnDamageConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.BomberArcadeWithOwnDamage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.BomberArcadeWithOwnDamage.initOwnDamageParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.BomberArcadeWithOwnDamage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.ConsumableSpawnBot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_prepareDescription", 
    "_readConfig", 
    "applyRadiusVisible", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaRadius", 
    "areaUsedPrefab", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "battleDescription", 
    "botLifeTime", 
    "botSpawnPointOffset", 
    "botType", 
    "botVehCompDescr", 
    "botXRayFactor", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "clientVisuals", 
    "consumeAmmo", 
    "cooldownTime", 
    "damageReductionRate", 
    "delay", 
    "disableAllyDamage", 
    "explosionByShoot", 
    "explosionDamage", 
    "explosionRadius", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "shortDescription", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.CountableConsumableConfigReader", 
    "items.artefacts.AreaMarkerConfigReader", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale_artefacts.ConsumableSpawnBot._prepareDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.ConsumableSpawnBot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.ConsumableSpawnBot._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.ConsumableSpawnBot", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.CorrodingShot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readConfig", 
    "battleDescription", 
    "canBeStoppedRepairKit", 
    "damagePercentAfterShot", 
    "dotEffectDuration", 
    "dotParams", 
    "effectsIndex", 
    "increaseFactors", 
    "tooltipMovie"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale_artefacts.CorrodingShot._getDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.CorrodingShot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.CorrodingShot._prepareDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.CorrodingShot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.CorrodingShot._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.CorrodingShot", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.CountableConsumableConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_CONSUMABLE_SLOTS", 
    "initCountableConsumableSlots", 
    "readCountableConsumableConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_artefacts.CountableConsumableConfigReader.initCountableConsumableSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.CountableConsumableConfigReader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.CountableConsumableConfigReader.readCountableConsumableConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.CountableConsumableConfigReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.DOTParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig", 
    "attackReasonID", 
    "canDie", 
    "damagePerTick", 
    "groupID", 
    "restoreHealth", 
    "tickInterval"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_artefacts.DOTParams._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.DOTParams", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 2713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.Equipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_readBasicConfig", 
    "checkCompatibilityWithActiveEquipment", 
    "checkCompatibilityWithEquipment", 
    "clientSelector", 
    "cooldownSeconds", 
    "doesDependOnOptionalDevice", 
    "equipmentType", 
    "extraName", 
    "messagePostfix", 
    "offload", 
    "ownerPrefab", 
    "playerMessagesKey", 
    "repeatedStunDurationFactor", 
    "reuseCount", 
    "soundNotification", 
    "stunResistanceDuration", 
    "stunResistanceEffect", 
    "updateVehicleAttrFactorsForAspect", 
    "usagePrefab", 
    "usagePrefabEnemy"
  ], 
  "bases": [
    "items.artefacts.Artefact"
  ]
}

### battle_royale_artefacts.Equipment._readBasicConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Equipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.Equipment.checkCompatibilityWithActiveEquipment

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Equipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.Equipment.checkCompatibilityWithEquipment

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Equipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.Equipment.doesDependOnOptionalDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Equipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.Equipment.extraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Equipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.Equipment.offload

- Kind: method
- Signature: (self, inventoryCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Equipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inventoryCallback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.Equipment.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Equipment", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDescr", 
      "factors", 
      "aspect"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale_artefacts.FireCircle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readConfig"
  ], 
  "bases": [
    "battle_royale_artefacts.ZonesCircle", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale_artefacts.FireCircle._getDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.FireCircle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.FireCircle._prepareDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.FireCircle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.FireCircle._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.FireCircle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.HOTParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readConfig", 
    "healCrew", 
    "healDevices", 
    "healGroup", 
    "healPerTick", 
    "tickInterval"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_artefacts.HOTParams._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.HOTParams", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 2739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.HealPointConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_HEAL_POINT_SLOTS", 
    "initHealPointSlots", 
    "readHealPointConfig"
  ], 
  "bases": [
    "items.artefacts.BuffConfigReader"
  ]
}

### battle_royale_artefacts.HealPointConfigReader.initHealPointSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.HealPointConfigReader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.HealPointConfigReader.readHealPointConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.HealPointConfigReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale_artefacts.InfluenceZone

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_readConfig", 
    "componentName", 
    "debuffFactors", 
    "depth", 
    "dotParams", 
    "fireEffectName", 
    "height", 
    "hotParams", 
    "influenceType", 
    "radius", 
    "terrainResistance", 
    "timer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_artefacts.InfluenceZone._readConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.InfluenceZone", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.Minefield

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_readConfig", 
    "applyRadiusVisible", 
    "areaColor", 
    "areaLength", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "consumeAmmo", 
    "cooldownTime", 
    "disableAllyDamage", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "mineParams", 
    "noOwner", 
    "shortDescription", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "items.artefacts.CountableConsumableConfigReader"
  ]
}

### battle_royale_artefacts.Minefield._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Minefield", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 2916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.RegenerationKit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readConfig", 
    "healGroup", 
    "healTime", 
    "healthRegenPerTick", 
    "initialHeal", 
    "tickInterval"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale_artefacts.RegenerationKit._getDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.RegenerationKit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.RegenerationKit._prepareDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.RegenerationKit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.RegenerationKit._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.RegenerationKit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.Repairkit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_readConfig", 
    "bonusValue"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### battle_royale_artefacts.Repairkit._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Repairkit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.RepairkitBattleRoyale

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.Repairkit", 
    "items.artefacts.CountableConsumableConfigReader"
  ]
}

### battle_royale_artefacts.RepairkitBattleRoyale._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.RepairkitBattleRoyale", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battle_royale_artefacts.SelfBuff

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readConfig", 
    "battleDescription", 
    "cooldownTime", 
    "duration", 
    "increaseFactors", 
    "longDescription", 
    "longFilterAlert", 
    "shortDescription", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale_artefacts.SelfBuff._getDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.SelfBuff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.SelfBuff._prepareDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.SelfBuff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.SelfBuff._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.SelfBuff", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.ShotPassion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readBasicConfig", 
    "_readConfig", 
    "affectingAbilities", 
    "battleDescription", 
    "cooldownTime", 
    "damageIncreasePerShot", 
    "duration", 
    "enableHEDamage", 
    "enableRamDamage", 
    "enableThunderStrikeDamageIncrease", 
    "increaseFactors", 
    "maxDamageIncreasePerShot", 
    "posteffectPrefab"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale_artefacts.ShotPassion._getDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.ShotPassion", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.ShotPassion._prepareDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.ShotPassion", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.ShotPassion._readBasicConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.ShotPassion", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.ShotPassion._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.ShotPassion", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.Smoke

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_readConfig", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "consumeAmmo", 
    "cooldownTime", 
    "deltaDelayRange", 
    "dispersionRadius", 
    "dotParams", 
    "expandedHeight", 
    "expandedRadius", 
    "expansionDuration", 
    "heightUpFraction", 
    "longDescription", 
    "longFilterAlert", 
    "minDelay", 
    "noOwner", 
    "orthogonalDir", 
    "postEffectTeams", 
    "projectilesNumber", 
    "randomizeDuration", 
    "shellCompactDescr", 
    "shortDescription", 
    "shotSoundPreDelay", 
    "smokeEffectNameAlly", 
    "smokeEffectNameEnemy", 
    "smokeModelName", 
    "smokeOpacity", 
    "startHeight", 
    "startRadius", 
    "tooltipIdentifiers", 
    "totalDuration", 
    "vignetteColor", 
    "vignetteIntensity", 
    "visionRadiusFactor", 
    "wwsoundShot"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.CountableConsumableConfigReader", 
    "items.artefacts.SmokeConfigReader"
  ]
}

### battle_royale_artefacts.Smoke._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Smoke", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 2682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.SmokeArcade

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "_prepareDescription", 
    "_readConfig", 
    "applyRadiusVisible", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "battleDescription", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "consumeAmmo", 
    "cooldownTime", 
    "deltaDelayRange", 
    "dispersionRadius", 
    "dotParams", 
    "expandedHeight", 
    "expandedRadius", 
    "expansionDuration", 
    "heightUpFraction", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "minDelay", 
    "noOwner", 
    "orthogonalDir", 
    "postEffectTeams", 
    "projectilesNumber", 
    "randomizeDuration", 
    "shellCompactDescr", 
    "shortDescription", 
    "shotSoundPreDelay", 
    "smokeEffectNameAlly", 
    "smokeEffectNameEnemy", 
    "smokeModelName", 
    "smokeOpacity", 
    "startHeight", 
    "startRadius", 
    "tooltipIdentifiers", 
    "totalDuration", 
    "vignetteColor", 
    "vignetteIntensity", 
    "visionRadiusFactor", 
    "wwsoundShot"
  ], 
  "bases": [
    "items.artefacts.Smoke", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale_artefacts.SmokeArcade._prepareDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.SmokeArcade", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.SmokeArcade._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.SmokeArcade", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.ThunderStrike

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_prepareDescription", 
    "_readConfig", 
    "applyRadiusVisible", 
    "areaColor", 
    "areaLength", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "battleDescription", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "canBeStoppedRepairKit", 
    "cooldownTime", 
    "damage", 
    "decreaseFactors", 
    "delay", 
    "deployTime", 
    "duration", 
    "isDamageAll", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "noOwner", 
    "shortDescription", 
    "thunderCount", 
    "thunderPeriod", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale_artefacts.ThunderStrike._prepareDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.ThunderStrike", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.ThunderStrike._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.ThunderStrike", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.TooltipConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_SHARED_TOOLTIPS_CONSUMABLE_SLOTS", 
    "initTooltipInformation", 
    "readTooltipInformation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_artefacts.TooltipConfigReader.initTooltipInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.TooltipConfigReader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.TooltipConfigReader.readTooltipInformation

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.TooltipConfigReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.TrapPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_prepareDescription", 
    "_readConfig", 
    "battleDescription", 
    "influenceZone"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.CountableConsumableConfigReader", 
    "battle_royale_artefacts.BattleDescriptionConfigReader"
  ]
}

### battle_royale_artefacts.TrapPoint._getDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.TrapPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.TrapPoint._prepareDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.TrapPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.TrapPoint._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.TrapPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### battle_royale_artefacts.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

### battle_royale_artefacts.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

### battle_royale_artefacts.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

### battle_royale_artefacts.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

### battle_royale_artefacts.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### battle_royale_artefacts.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

### battle_royale_artefacts.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

### battle_royale_artefacts.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

### battle_royale_artefacts.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale_artefacts.Vector3"
}

### battle_royale_artefacts.VehicleFactorsXmlReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_VehicleFactorsXmlReader__readerImpl", 
    "readFactors"
  ], 
  "bases": [
    "items.artefacts.CommonXmlSectionReader"
  ]
}

### battle_royale_artefacts.VehicleFactorsXmlReader.readFactors

- Kind: method
- Signature: (xmlCtx, section, subsection_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.VehicleFactorsXmlReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsection_name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.ZonesCircle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDescription", 
    "_readConfig", 
    "influenceZone", 
    "radius", 
    "vehicleHeightMultiplier", 
    "zonesCount"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### battle_royale_artefacts.ZonesCircle._getDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.ZonesCircle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.ZonesCircle._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_artefacts.ZonesCircle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_artefacts.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts._ClientSpawnBotVisuals

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "deliveringAnimationDuration", 
    "deliveringAnimationStartDelay", 
    "highlightDelay", 
    "markerPositionOffset", 
    "markerScale"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_artefacts.getIntegralFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_system_locale.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.getNiceNumberFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_system_locale.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_artefacts.text

- Kind: function
- Signature: (resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_r.py", 
    "first_line": 14, 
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

- battle_royale_artefacts.ATTACK_REASON — DECLARES_METHOD → battle_royale_artefacts.ATTACK_REASON.getIndex (Runtime class dictionary)
- battle_royale_artefacts.ATTACK_REASON — DECLARES_METHOD → battle_royale_artefacts.ATTACK_REASON.getValue (Runtime class dictionary)
- battle_royale_artefacts.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.AdaptationHealthRestore — DECLARES_METHOD → battle_royale_artefacts.AdaptationHealthRestore._getDescription (Runtime class dictionary)
- battle_royale_artefacts.AdaptationHealthRestore — DECLARES_METHOD → battle_royale_artefacts.AdaptationHealthRestore._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.AdaptationHealthRestore — DECLARES_METHOD → battle_royale_artefacts.AdaptationHealthRestore._readBasicConfig (Runtime class dictionary)
- battle_royale_artefacts.AdaptationHealthRestore — DECLARES_METHOD → battle_royale_artefacts.AdaptationHealthRestore._readConfig (Runtime class dictionary)
- battle_royale_artefacts.AdaptationHealthRestore — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.AdaptationHealthRestore — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.AdaptationHealthRestore — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.AfterburningBattleRoyale — DECLARES_METHOD → battle_royale_artefacts.AfterburningBattleRoyale._getDescription (Runtime class dictionary)
- battle_royale_artefacts.AfterburningBattleRoyale — DECLARES_METHOD → battle_royale_artefacts.AfterburningBattleRoyale._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.AfterburningBattleRoyale — DECLARES_METHOD → battle_royale_artefacts.AfterburningBattleRoyale._readConfig (Runtime class dictionary)
- battle_royale_artefacts.AfterburningBattleRoyale — DECLARES_METHOD → battle_royale_artefacts.AfterburningBattleRoyale.updateVehicleAttrFactors (Runtime class dictionary)
- battle_royale_artefacts.AfterburningBattleRoyale — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.AfterburningBattleRoyale — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.AfterburningBattleRoyale — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.ArcadeEquipmentConfigReader — DECLARES_METHOD → battle_royale_artefacts.ArcadeEquipmentConfigReader.initArcadeInformation (Runtime class dictionary)
- battle_royale_artefacts.ArcadeEquipmentConfigReader — DECLARES_METHOD → battle_royale_artefacts.ArcadeEquipmentConfigReader.readArcadeInformation (Runtime class dictionary)
- battle_royale_artefacts.ArcadeEquipmentConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.AreaMarkerConfigReader — DECLARES_METHOD → battle_royale_artefacts.AreaMarkerConfigReader.initMarkerInformation (Runtime class dictionary)
- battle_royale_artefacts.AreaMarkerConfigReader — DECLARES_METHOD → battle_royale_artefacts.AreaMarkerConfigReader.readMarkerConfig (Runtime class dictionary)
- battle_royale_artefacts.AreaMarkerConfigReader — INHERITS → items.artefacts.BaseMarkerConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BRHealPoint — DECLARES_METHOD → battle_royale_artefacts.BRHealPoint._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.BRHealPoint — DECLARES_METHOD → battle_royale_artefacts.BRHealPoint._readConfig (Runtime class dictionary)
- battle_royale_artefacts.BRHealPoint — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BRHealPoint — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BRHealPoint — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.BRHealPoint — INHERITS → items.artefacts.HealPointConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BRHealPoint — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BRMinefield — DECLARES_METHOD → battle_royale_artefacts.BRMinefield._readConfig (Runtime class dictionary)
- battle_royale_artefacts.BRMinefield — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BRMinefield — INHERITS → items.artefacts.Minefield (Runtime class __bases__)
- battle_royale_artefacts.BattleDescriptionConfigReader — DECLARES_METHOD → battle_royale_artefacts.BattleDescriptionConfigReader.initBattleDescriptionSlots (Runtime class dictionary)
- battle_royale_artefacts.BattleDescriptionConfigReader — DECLARES_METHOD → battle_royale_artefacts.BattleDescriptionConfigReader.readBattleDescriptionConfig (Runtime class dictionary)
- battle_royale_artefacts.BattleDescriptionConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.Berserker — DECLARES_METHOD → battle_royale_artefacts.Berserker._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.Berserker — DECLARES_METHOD → battle_royale_artefacts.Berserker._readConfig (Runtime class dictionary)
- battle_royale_artefacts.Berserker — INHERITS → battle_royale_artefacts.SelfBuff (Runtime class __bases__)
- battle_royale_artefacts.BomberArcadeWithOwnDamage — DECLARES_METHOD → battle_royale_artefacts.BomberArcadeWithOwnDamage._getDescription (Runtime class dictionary)
- battle_royale_artefacts.BomberArcadeWithOwnDamage — DECLARES_METHOD → battle_royale_artefacts.BomberArcadeWithOwnDamage._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.BomberArcadeWithOwnDamage — DECLARES_METHOD → battle_royale_artefacts.BomberArcadeWithOwnDamage._readConfig (Runtime class dictionary)
- battle_royale_artefacts.BomberArcadeWithOwnDamage — DECLARES_METHOD → battle_royale_artefacts.BomberArcadeWithOwnDamage._readOwnDamageConfig (Runtime class dictionary)
- battle_royale_artefacts.BomberArcadeWithOwnDamage — DECLARES_METHOD → battle_royale_artefacts.BomberArcadeWithOwnDamage.initOwnDamageParams (Runtime class dictionary)
- battle_royale_artefacts.BomberArcadeWithOwnDamage — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BomberArcadeWithOwnDamage — INHERITS → items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BomberArcadeWithOwnDamage — INHERITS → items.artefacts.Bomber (Runtime class __bases__)
- battle_royale_artefacts.BomberArcade — DECLARES_METHOD → battle_royale_artefacts.BomberArcade._readConfig (Runtime class dictionary)
- battle_royale_artefacts.BomberArcade — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BomberArcade — INHERITS → items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- battle_royale_artefacts.BomberArcade — INHERITS → items.artefacts.Bomber (Runtime class __bases__)
- battle_royale_artefacts.Bomber — DECLARES_METHOD → battle_royale_artefacts.Bomber._readConfig (Runtime class dictionary)
- battle_royale_artefacts.Bomber — INHERITS → items.artefacts.BomberConfigReader (Runtime class __bases__)
- battle_royale_artefacts.Bomber — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.Bomber — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.Bomber — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ConsumableSpawnBot — DECLARES_METHOD → battle_royale_artefacts.ConsumableSpawnBot._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.ConsumableSpawnBot — DECLARES_METHOD → battle_royale_artefacts.ConsumableSpawnBot._readConfig (Runtime class dictionary)
- battle_royale_artefacts.ConsumableSpawnBot — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ConsumableSpawnBot — INHERITS → items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ConsumableSpawnBot — INHERITS → items.artefacts.AreaMarkerConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ConsumableSpawnBot — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ConsumableSpawnBot — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.ConsumableSpawnBot — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale_artefacts.CorrodingShot — DECLARES_METHOD → battle_royale_artefacts.CorrodingShot._getDescription (Runtime class dictionary)
- battle_royale_artefacts.CorrodingShot — DECLARES_METHOD → battle_royale_artefacts.CorrodingShot._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.CorrodingShot — DECLARES_METHOD → battle_royale_artefacts.CorrodingShot._readConfig (Runtime class dictionary)
- battle_royale_artefacts.CorrodingShot — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.CorrodingShot — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.CorrodingShot — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.CountableConsumableConfigReader — DECLARES_METHOD → battle_royale_artefacts.CountableConsumableConfigReader.initCountableConsumableSlots (Runtime class dictionary)
- battle_royale_artefacts.CountableConsumableConfigReader — DECLARES_METHOD → battle_royale_artefacts.CountableConsumableConfigReader.readCountableConsumableConfig (Runtime class dictionary)
- battle_royale_artefacts.CountableConsumableConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.DOTParams — DECLARES_METHOD → battle_royale_artefacts.DOTParams._readConfig (Runtime class dictionary)
- battle_royale_artefacts.DOTParams — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.Equipment — DECLARES_METHOD → battle_royale_artefacts.Equipment._readBasicConfig (Runtime class dictionary)
- battle_royale_artefacts.Equipment — DECLARES_METHOD → battle_royale_artefacts.Equipment.checkCompatibilityWithActiveEquipment (Runtime class dictionary)
- battle_royale_artefacts.Equipment — DECLARES_METHOD → battle_royale_artefacts.Equipment.checkCompatibilityWithEquipment (Runtime class dictionary)
- battle_royale_artefacts.Equipment — DECLARES_METHOD → battle_royale_artefacts.Equipment.doesDependOnOptionalDevice (Runtime class dictionary)
- battle_royale_artefacts.Equipment — DECLARES_METHOD → battle_royale_artefacts.Equipment.extraName (Runtime class dictionary)
- battle_royale_artefacts.Equipment — DECLARES_METHOD → battle_royale_artefacts.Equipment.offload (Runtime class dictionary)
- battle_royale_artefacts.Equipment — DECLARES_METHOD → battle_royale_artefacts.Equipment.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- battle_royale_artefacts.Equipment — INHERITS → items.artefacts.Artefact (Runtime class __bases__)
- battle_royale_artefacts.FireCircle — DECLARES_METHOD → battle_royale_artefacts.FireCircle._getDescription (Runtime class dictionary)
- battle_royale_artefacts.FireCircle — DECLARES_METHOD → battle_royale_artefacts.FireCircle._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.FireCircle — DECLARES_METHOD → battle_royale_artefacts.FireCircle._readConfig (Runtime class dictionary)
- battle_royale_artefacts.FireCircle — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.FireCircle — INHERITS → battle_royale_artefacts.ZonesCircle (Runtime class __bases__)
- battle_royale_artefacts.FireCircle — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.HOTParams — DECLARES_METHOD → battle_royale_artefacts.HOTParams._readConfig (Runtime class dictionary)
- battle_royale_artefacts.HOTParams — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.HealPointConfigReader — DECLARES_METHOD → battle_royale_artefacts.HealPointConfigReader.initHealPointSlots (Runtime class dictionary)
- battle_royale_artefacts.HealPointConfigReader — DECLARES_METHOD → battle_royale_artefacts.HealPointConfigReader.readHealPointConfig (Runtime class dictionary)
- battle_royale_artefacts.HealPointConfigReader — INHERITS → items.artefacts.BuffConfigReader (Runtime class __bases__)
- battle_royale_artefacts.InfluenceZone — DECLARES_METHOD → battle_royale_artefacts.InfluenceZone._readConfig (Runtime class dictionary)
- battle_royale_artefacts.InfluenceZone — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.Minefield — DECLARES_METHOD → battle_royale_artefacts.Minefield._readConfig (Runtime class dictionary)
- battle_royale_artefacts.Minefield — INHERITS → items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- battle_royale_artefacts.Minefield — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.Minefield — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.Minefield — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale_artefacts.RegenerationKit — DECLARES_METHOD → battle_royale_artefacts.RegenerationKit._getDescription (Runtime class dictionary)
- battle_royale_artefacts.RegenerationKit — DECLARES_METHOD → battle_royale_artefacts.RegenerationKit._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.RegenerationKit — DECLARES_METHOD → battle_royale_artefacts.RegenerationKit._readConfig (Runtime class dictionary)
- battle_royale_artefacts.RegenerationKit — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.RegenerationKit — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.RegenerationKit — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.RepairkitBattleRoyale — DECLARES_METHOD → battle_royale_artefacts.RepairkitBattleRoyale._readConfig (Runtime class dictionary)
- battle_royale_artefacts.RepairkitBattleRoyale — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.RepairkitBattleRoyale — INHERITS → items.artefacts.Repairkit (Runtime class __bases__)
- battle_royale_artefacts.Repairkit — DECLARES_METHOD → battle_royale_artefacts.Repairkit._readConfig (Runtime class dictionary)
- battle_royale_artefacts.Repairkit — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.SelfBuff — DECLARES_METHOD → battle_royale_artefacts.SelfBuff._getDescription (Runtime class dictionary)
- battle_royale_artefacts.SelfBuff — DECLARES_METHOD → battle_royale_artefacts.SelfBuff._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.SelfBuff — DECLARES_METHOD → battle_royale_artefacts.SelfBuff._readConfig (Runtime class dictionary)
- battle_royale_artefacts.SelfBuff — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.SelfBuff — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.SelfBuff — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.SelfBuff — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ShotPassion — DECLARES_METHOD → battle_royale_artefacts.ShotPassion._getDescription (Runtime class dictionary)
- battle_royale_artefacts.ShotPassion — DECLARES_METHOD → battle_royale_artefacts.ShotPassion._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.ShotPassion — DECLARES_METHOD → battle_royale_artefacts.ShotPassion._readBasicConfig (Runtime class dictionary)
- battle_royale_artefacts.ShotPassion — DECLARES_METHOD → battle_royale_artefacts.ShotPassion._readConfig (Runtime class dictionary)
- battle_royale_artefacts.ShotPassion — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ShotPassion — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ShotPassion — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.SmokeArcade — DECLARES_METHOD → battle_royale_artefacts.SmokeArcade._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.SmokeArcade — DECLARES_METHOD → battle_royale_artefacts.SmokeArcade._readConfig (Runtime class dictionary)
- battle_royale_artefacts.SmokeArcade — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.SmokeArcade — INHERITS → items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- battle_royale_artefacts.SmokeArcade — INHERITS → items.artefacts.Smoke (Runtime class __bases__)
- battle_royale_artefacts.Smoke — DECLARES_METHOD → battle_royale_artefacts.Smoke._readConfig (Runtime class dictionary)
- battle_royale_artefacts.Smoke — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.Smoke — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.Smoke — INHERITS → items.artefacts.SmokeConfigReader (Runtime class __bases__)
- battle_royale_artefacts.Smoke — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ThunderStrike — DECLARES_METHOD → battle_royale_artefacts.ThunderStrike._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.ThunderStrike — DECLARES_METHOD → battle_royale_artefacts.ThunderStrike._readConfig (Runtime class dictionary)
- battle_royale_artefacts.ThunderStrike — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ThunderStrike — INHERITS → items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ThunderStrike — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.ThunderStrike — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.ThunderStrike — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- battle_royale_artefacts.TooltipConfigReader — DECLARES_METHOD → battle_royale_artefacts.TooltipConfigReader.initTooltipInformation (Runtime class dictionary)
- battle_royale_artefacts.TooltipConfigReader — DECLARES_METHOD → battle_royale_artefacts.TooltipConfigReader.readTooltipInformation (Runtime class dictionary)
- battle_royale_artefacts.TooltipConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts.TrapPoint — DECLARES_METHOD → battle_royale_artefacts.TrapPoint._getDescription (Runtime class dictionary)
- battle_royale_artefacts.TrapPoint — DECLARES_METHOD → battle_royale_artefacts.TrapPoint._prepareDescription (Runtime class dictionary)
- battle_royale_artefacts.TrapPoint — DECLARES_METHOD → battle_royale_artefacts.TrapPoint._readConfig (Runtime class dictionary)
- battle_royale_artefacts.TrapPoint — INHERITS → battle_royale_artefacts.BattleDescriptionConfigReader (Runtime class __bases__)
- battle_royale_artefacts.TrapPoint — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- battle_royale_artefacts.TrapPoint — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.angle (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.cross2D (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.distSqrTo (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.distTo (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.dot (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.flatDistSqrTo (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.flatDistTo (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.getVector (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.isFinite (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.isZero (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.list (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.normalise (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.scale (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.set (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.setPitchYaw (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.setVector (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.signedAngle (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_METHOD → battle_royale_artefacts.Vector3.tuple (Runtime class dictionary)
- battle_royale_artefacts.Vector3 — DECLARES_PROPERTY → battle_royale_artefacts.Vector3.isReference (Runtime property descriptor)
- battle_royale_artefacts.Vector3 — DECLARES_PROPERTY → battle_royale_artefacts.Vector3.length (Runtime property descriptor)
- battle_royale_artefacts.Vector3 — DECLARES_PROPERTY → battle_royale_artefacts.Vector3.lengthSquared (Runtime property descriptor)
- battle_royale_artefacts.Vector3 — DECLARES_PROPERTY → battle_royale_artefacts.Vector3.pitch (Runtime property descriptor)
- battle_royale_artefacts.Vector3 — DECLARES_PROPERTY → battle_royale_artefacts.Vector3.x (Runtime property descriptor)
- battle_royale_artefacts.Vector3 — DECLARES_PROPERTY → battle_royale_artefacts.Vector3.y (Runtime property descriptor)
- battle_royale_artefacts.Vector3 — DECLARES_PROPERTY → battle_royale_artefacts.Vector3.yaw (Runtime property descriptor)
- battle_royale_artefacts.Vector3 — DECLARES_PROPERTY → battle_royale_artefacts.Vector3.z (Runtime property descriptor)
- battle_royale_artefacts.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- battle_royale_artefacts.VehicleFactorsXmlReader — DECLARES_METHOD → battle_royale_artefacts.VehicleFactorsXmlReader.readFactors (Runtime class dictionary)
- battle_royale_artefacts.VehicleFactorsXmlReader — INHERITS → items.artefacts.CommonXmlSectionReader (Runtime class __bases__)
- battle_royale_artefacts.ZonesCircle — DECLARES_METHOD → battle_royale_artefacts.ZonesCircle._getDescription (Runtime class dictionary)
- battle_royale_artefacts.ZonesCircle — DECLARES_METHOD → battle_royale_artefacts.ZonesCircle._readConfig (Runtime class dictionary)
- battle_royale_artefacts.ZonesCircle — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- battle_royale_artefacts._ClientSpawnBotVisuals — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_artefacts — IMPORTS → helpers.i18n (Runtime module namespace reference)
- battle_royale_artefacts — IMPORTS → items._xml (Runtime module namespace reference)
- battle_royale_artefacts — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- battle_royale_artefacts — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:29Z | runtime_introspection | Read-only REPL inventory: 144 symbols and 189 relationships.
