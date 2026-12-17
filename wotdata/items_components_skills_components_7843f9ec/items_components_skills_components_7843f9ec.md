# items.components.skills_components runtime API

- Module: items.components.skills_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:11Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### items.components.skills_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BasicSkill", 
    "BrotherhoodSkill", 
    "CommanderEnemyShotPredictor", 
    "CommanderSkillWithDelay", 
    "CommanderTutorSkill", 
    "CommonSkill", 
    "CrewMasterySkill", 
    "DriverSmoothDrivingSkill", 
    "ExtendedSkill", 
    "GunnerArmorerSkill", 
    "GunnerSniperSkill", 
    "Optional", 
    "RadiomanLastEffortSkill", 
    "SkillTypeName", 
    "SkillsConfig", 
    "StubPerkIDs", 
    "absolute_import", 
    "legacy_stuff", 
    "skills_constants"
  ]
}

### items.components.skills_components.BasicSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BasicSkill__name", 
    "_BasicSkill__uiSettings", 
    "_BasicSkill__vsePerk", 
    "kpi", 
    "name", 
    "params", 
    "recreate", 
    "situational", 
    "tooltipSection", 
    "typeName", 
    "uiSettings", 
    "vsePerk"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

### items.components.skills_components.BasicSkill.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

### items.components.skills_components.BasicSkill.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

### items.components.skills_components.BasicSkill.params

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

### items.components.skills_components.BasicSkill.recreate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_components.BasicSkill", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/components/skills_components.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.skills_components.BasicSkill.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

### items.components.skills_components.BasicSkill.tooltipSection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

### items.components.skills_components.BasicSkill.typeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

### items.components.skills_components.BasicSkill.uiSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

### items.components.skills_components.BasicSkill.vsePerk

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

### items.components.skills_components.BrotherhoodSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "crewLevelIncrease"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

### items.components.skills_components.BrotherhoodSkill.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BrotherhoodSkill"
}

### items.components.skills_components.CommanderEnemyShotPredictor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "explosionMultiplier", 
    "minExplosionRadius", 
    "recalculatingHeight", 
    "targetRadius"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

### items.components.skills_components.CommanderEnemyShotPredictor.explosionMultiplier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CommanderEnemyShotPredictor"
}

### items.components.skills_components.CommanderEnemyShotPredictor.minExplosionRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CommanderEnemyShotPredictor"
}

### items.components.skills_components.CommanderEnemyShotPredictor.recalculatingHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CommanderEnemyShotPredictor"
}

### items.components.skills_components.CommanderEnemyShotPredictor.targetRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CommanderEnemyShotPredictor"
}

### items.components.skills_components.CommanderSkillWithDelay

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "delay"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

### items.components.skills_components.CommanderSkillWithDelay.delay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CommanderSkillWithDelay"
}

### items.components.skills_components.CommanderTutorSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "efficiency", 
    "xpBonusFactorPerLevel"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

### items.components.skills_components.CommanderTutorSkill.efficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CommanderTutorSkill"
}

### items.components.skills_components.CommanderTutorSkill.xpBonusFactorPerLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CommanderTutorSkill"
}

### items.components.skills_components.CommonSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

### items.components.skills_components.CrewMasterySkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "crewLevelIncrease"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

### items.components.skills_components.CrewMasterySkill.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CrewMasterySkill"
}

### items.components.skills_components.DriverSmoothDrivingSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "shotDispersionFactorPerLevel"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

### items.components.skills_components.DriverSmoothDrivingSkill.shotDispersionFactorPerLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.DriverSmoothDrivingSkill"
}

### items.components.skills_components.ExtendedSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_setOfParameters", 
    "recreate"
  ], 
  "bases": [
    "items.components.skills_components.BasicSkill"
  ]
}

### items.components.skills_components.ExtendedSkill.recreate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_components.ExtendedSkill", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/components/skills_components.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.skills_components.GunnerArmorerSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "shotDispersionFactorPerLevel"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

### items.components.skills_components.GunnerArmorerSkill.shotDispersionFactorPerLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.GunnerArmorerSkill"
}

### items.components.skills_components.GunnerSniperSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "deviceChanceToHitBoost"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

### items.components.skills_components.GunnerSniperSkill.deviceChanceToHitBoost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.GunnerSniperSkill"
}

### items.components.skills_components.RadiomanLastEffortSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "chanceToHitPerLevel", 
    "durationPerLevel"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

### items.components.skills_components.RadiomanLastEffortSkill.chanceToHitPerLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.RadiomanLastEffortSkill"
}

### items.components.skills_components.RadiomanLastEffortSkill.durationPerLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.RadiomanLastEffortSkill"
}

### items.components.skills_components.SkillTypeName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMMANDER_SPECIAL", 
    "COMMON", 
    "MAIN", 
    "SITUATIONAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.skills_components.SkillsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "addSkill", 
    "brotherhood", 
    "camouflage", 
    "commander", 
    "commander_coordination", 
    "commander_eagleEye", 
    "commander_emergency", 
    "commander_enemyShotPredictor", 
    "commander_holdLine", 
    "commander_practical", 
    "commander_sixthSense", 
    "commander_staySharp", 
    "commander_tutor", 
    "driver", 
    "driver_badRoadsKing", 
    "driver_bulletproof", 
    "driver_motorExpert", 
    "driver_rammingMaster", 
    "driver_reliablePlacement", 
    "driver_smoothDriving", 
    "driver_suspensionRepair", 
    "driver_virtuoso", 
    "fireFighting", 
    "getNumberOfActiveSkills", 
    "getSkill", 
    "gunner", 
    "gunner_armorer", 
    "gunner_focus", 
    "gunner_loneWolf", 
    "gunner_pointBlast", 
    "gunner_quickAiming", 
    "gunner_rancorous", 
    "gunner_smoothTurret", 
    "gunner_sniper", 
    "loader", 
    "loader_ammunitionImprove", 
    "loader_desperado", 
    "loader_intuition", 
    "loader_magMastery", 
    "loader_melee", 
    "loader_pedant", 
    "loader_perfectCharge", 
    "loader_secondChance", 
    "radioman", 
    "radioman_battleTempered", 
    "radioman_expert", 
    "radioman_finder", 
    "radioman_interference", 
    "radioman_sideBySide", 
    "radioman_signalInterception", 
    "radioman_threatSearch", 
    "repair", 
    "vsePerkToSkill"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

### items.components.skills_components.SkillsConfig.addSkill

- Kind: method
- Signature: (self, name, skill)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_components.SkillsConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "skill"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/skills_components.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_components.SkillsConfig.getNumberOfActiveSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_components.SkillsConfig", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/skills_components.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_components.SkillsConfig.getSkill

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_components.SkillsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/skills_components.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_components.StubPerkIDs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "COMMANDER_TUTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.skills_components.BasicSkill — DECLARES_METHOD → items.components.skills_components.BasicSkill.recreate (Runtime class dictionary)
- items.components.skills_components.BasicSkill — DECLARES_PROPERTY → items.components.skills_components.BasicSkill.kpi (Runtime property descriptor)
- items.components.skills_components.BasicSkill — DECLARES_PROPERTY → items.components.skills_components.BasicSkill.name (Runtime property descriptor)
- items.components.skills_components.BasicSkill — DECLARES_PROPERTY → items.components.skills_components.BasicSkill.params (Runtime property descriptor)
- items.components.skills_components.BasicSkill — DECLARES_PROPERTY → items.components.skills_components.BasicSkill.situational (Runtime property descriptor)
- items.components.skills_components.BasicSkill — DECLARES_PROPERTY → items.components.skills_components.BasicSkill.tooltipSection (Runtime property descriptor)
- items.components.skills_components.BasicSkill — DECLARES_PROPERTY → items.components.skills_components.BasicSkill.typeName (Runtime property descriptor)
- items.components.skills_components.BasicSkill — DECLARES_PROPERTY → items.components.skills_components.BasicSkill.uiSettings (Runtime property descriptor)
- items.components.skills_components.BasicSkill — DECLARES_PROPERTY → items.components.skills_components.BasicSkill.vsePerk (Runtime property descriptor)
- items.components.skills_components.BasicSkill — INHERITS → items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.components.skills_components.BrotherhoodSkill — DECLARES_PROPERTY → items.components.skills_components.BrotherhoodSkill.crewLevelIncrease (Runtime property descriptor)
- items.components.skills_components.BrotherhoodSkill — INHERITS → items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.CommanderEnemyShotPredictor — DECLARES_PROPERTY → items.components.skills_components.CommanderEnemyShotPredictor.explosionMultiplier (Runtime property descriptor)
- items.components.skills_components.CommanderEnemyShotPredictor — DECLARES_PROPERTY → items.components.skills_components.CommanderEnemyShotPredictor.minExplosionRadius (Runtime property descriptor)
- items.components.skills_components.CommanderEnemyShotPredictor — DECLARES_PROPERTY → items.components.skills_components.CommanderEnemyShotPredictor.recalculatingHeight (Runtime property descriptor)
- items.components.skills_components.CommanderEnemyShotPredictor — DECLARES_PROPERTY → items.components.skills_components.CommanderEnemyShotPredictor.targetRadius (Runtime property descriptor)
- items.components.skills_components.CommanderEnemyShotPredictor — INHERITS → items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.CommanderSkillWithDelay — DECLARES_PROPERTY → items.components.skills_components.CommanderSkillWithDelay.delay (Runtime property descriptor)
- items.components.skills_components.CommanderSkillWithDelay — INHERITS → items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.CommanderTutorSkill — DECLARES_PROPERTY → items.components.skills_components.CommanderTutorSkill.efficiency (Runtime property descriptor)
- items.components.skills_components.CommanderTutorSkill — DECLARES_PROPERTY → items.components.skills_components.CommanderTutorSkill.xpBonusFactorPerLevel (Runtime property descriptor)
- items.components.skills_components.CommanderTutorSkill — INHERITS → items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.CommonSkill — INHERITS → items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.CrewMasterySkill — DECLARES_PROPERTY → items.components.skills_components.CrewMasterySkill.crewLevelIncrease (Runtime property descriptor)
- items.components.skills_components.CrewMasterySkill — INHERITS → items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.DriverSmoothDrivingSkill — DECLARES_PROPERTY → items.components.skills_components.DriverSmoothDrivingSkill.shotDispersionFactorPerLevel (Runtime property descriptor)
- items.components.skills_components.DriverSmoothDrivingSkill — INHERITS → items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.ExtendedSkill — DECLARES_METHOD → items.components.skills_components.ExtendedSkill.recreate (Runtime class dictionary)
- items.components.skills_components.ExtendedSkill — INHERITS → items.components.skills_components.BasicSkill (Runtime class __bases__)
- items.components.skills_components.GunnerArmorerSkill — DECLARES_PROPERTY → items.components.skills_components.GunnerArmorerSkill.shotDispersionFactorPerLevel (Runtime property descriptor)
- items.components.skills_components.GunnerArmorerSkill — INHERITS → items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.GunnerSniperSkill — DECLARES_PROPERTY → items.components.skills_components.GunnerSniperSkill.deviceChanceToHitBoost (Runtime property descriptor)
- items.components.skills_components.GunnerSniperSkill — INHERITS → items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.RadiomanLastEffortSkill — DECLARES_PROPERTY → items.components.skills_components.RadiomanLastEffortSkill.chanceToHitPerLevel (Runtime property descriptor)
- items.components.skills_components.RadiomanLastEffortSkill — DECLARES_PROPERTY → items.components.skills_components.RadiomanLastEffortSkill.durationPerLevel (Runtime property descriptor)
- items.components.skills_components.RadiomanLastEffortSkill — INHERITS → items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.SkillTypeName — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.skills_components.SkillsConfig — DECLARES_METHOD → items.components.skills_components.SkillsConfig.addSkill (Runtime class dictionary)
- items.components.skills_components.SkillsConfig — DECLARES_METHOD → items.components.skills_components.SkillsConfig.getNumberOfActiveSkills (Runtime class dictionary)
- items.components.skills_components.SkillsConfig — DECLARES_METHOD → items.components.skills_components.SkillsConfig.getSkill (Runtime class dictionary)
- items.components.skills_components.SkillsConfig — INHERITS → items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.components.skills_components.StubPerkIDs — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.skills_components — IMPORTS → items.components.legacy_stuff (Runtime module namespace reference)
- items.components.skills_components — IMPORTS → items.components.skills_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:11Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 44 relationships.
