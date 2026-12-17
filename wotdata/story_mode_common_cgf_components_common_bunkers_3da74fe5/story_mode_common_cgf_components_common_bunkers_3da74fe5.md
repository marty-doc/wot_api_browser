# story_mode_common.cgf_components_common.bunkers runtime API

- Module: story_mode_common.cgf_components_common.bunkers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:27Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### story_mode_common.cgf_components_common.bunkers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ATTACK_REASON", 
    "BunkerLogicComponentDescriptor", 
    "CGF", 
    "ComponentProperty", 
    "absolute_import"
  ]
}

### story_mode_common.cgf_components_common.bunkers.ATTACK_REASON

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

### story_mode_common.cgf_components_common.bunkers.ATTACK_REASON.getIndex

- Kind: method
- Signature: (cls, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.cgf_components_common.bunkers.ATTACK_REASON", 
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

### story_mode_common.cgf_components_common.bunkers.ATTACK_REASON.getValue

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.cgf_components_common.bunkers.ATTACK_REASON", 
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

### story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "category", 
    "destroyedChild", 
    "destructibleEntityId", 
    "domain", 
    "editorTitle", 
    "markerDistance", 
    "resistAttackReasons", 
    "transitionChild"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode_common.cgf_components_common.bunkers.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode_common.cgf_components_common.bunkers.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.cgf_components_common.bunkers.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.cgf_components_common.bunkers.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_common.cgf_components_common.bunkers.ComponentProperty"
}

### story_mode_common.cgf_components_common.bunkers.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_common.cgf_components_common.bunkers.ComponentProperty"
}

### story_mode_common.cgf_components_common.bunkers.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode_common.cgf_components_common.bunkers.ComponentProperty"
}

### story_mode_common.cgf_components_common.bunkers.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode_common.cgf_components_common.bunkers.ComponentProperty"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode_common.cgf_components_common.bunkers.ATTACK_REASON — DECLARES_METHOD → story_mode_common.cgf_components_common.bunkers.ATTACK_REASON.getIndex (Runtime class dictionary)
- story_mode_common.cgf_components_common.bunkers.ATTACK_REASON — DECLARES_METHOD → story_mode_common.cgf_components_common.bunkers.ATTACK_REASON.getValue (Runtime class dictionary)
- story_mode_common.cgf_components_common.bunkers.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode_common.cgf_components_common.bunkers.ComponentProperty — DECLARES_METHOD → story_mode_common.cgf_components_common.bunkers.ComponentProperty.applyIndex (Runtime class dictionary)
- story_mode_common.cgf_components_common.bunkers.ComponentProperty — DECLARES_PROPERTY → story_mode_common.cgf_components_common.bunkers.ComponentProperty.index (Runtime property descriptor)
- story_mode_common.cgf_components_common.bunkers.ComponentProperty — DECLARES_PROPERTY → story_mode_common.cgf_components_common.bunkers.ComponentProperty.metadata (Runtime property descriptor)
- story_mode_common.cgf_components_common.bunkers.ComponentProperty — DECLARES_PROPERTY → story_mode_common.cgf_components_common.bunkers.ComponentProperty.name (Runtime property descriptor)
- story_mode_common.cgf_components_common.bunkers.ComponentProperty — DECLARES_PROPERTY → story_mode_common.cgf_components_common.bunkers.ComponentProperty.ownerName (Runtime property descriptor)
- story_mode_common.cgf_components_common.bunkers.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode_common.cgf_components_common.bunkers — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:27Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
