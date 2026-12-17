# last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:00Z
- Symbols: 148
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "ATTACK_REASON", 
    "BATTLE_EFFICIENCY_TYPES", 
    "BATTLE_EVENT_TYPE", 
    "BattleReplay", 
    "BigWorld", 
    "DAMAGE_SOURCE", 
    "FEEDBACK_EVENT_ID", 
    "LSAssistToKillEnemyRibbonsFactory", 
    "LSAssistToStunEnemyRibbonsFactory", 
    "LSDamageRibbonsFactory", 
    "LSGameplayActionID", 
    "LSGameplayActionRibbonsFactory", 
    "LSReceiveDamageRibbonsFactory", 
    "LSRibbonsAggregator", 
    "LSRibbonsAggregatorPlayer", 
    "LS_BATTLE_EFFICIENCY_TYPES", 
    "RibbonsAggregator", 
    "_ACCUMULATED_RIBBON_TYPES", 
    "_AssistRibbonClassFactory", 
    "_BATTLE_EVENT_TO_PLAYER_FEEDBACK_EVENT", 
    "_CausedDamageRibbon", 
    "_DEFAULT_EVENTS_TO_IGNORE", 
    "_DEFAULT_RIBBONS_AGGREGATED_WITH_KILL", 
    "_DEFAULT_RIBBON_FACTORIES", 
    "_LSAbstractDamageRibbonsFactory", 
    "_LSAoeFireDamageRibbon", 
    "_LSCausedAoeAbilityDamage", 
    "_LSCausedAoeDamageInstantShotRibbon", 
    "_LSCausedAoeDamageRibbon", 
    "_LSCausedAoeDrainEnemyHpInstantShotDamageRibbon", 
    "_LSCausedAoeStunInstantShotRibbon", 
    "_LSCausedDamageRibbon", 
    "_LSCausedExtraDamageRibbon", 
    "_LSCausedVampiricDamageRibbon", 
    "_LSDelayedRibbonMixin", 
    "_LSEquipmentActivatedRibbon", 
    "_LSGameplayActionRibbon", 
    "_LSHealthByObelisk", 
    "_LSHealthDrainedByPassiveVampireRibbon", 
    "_LSIncomingRepairRibbon", 
    "_LSModulesDamageBlockedRibbon", 
    "_LSOutcomingRepairRibbon", 
    "_LSPassiveFireDamageRibbon", 
    "_LSReceivedBomberExplosionHitRibbon", 
    "_LSSituationalHealRibbon", 
    "_LSStunAssistRibbon", 
    "_LS_FEEDBACK_EVENTS_TO_IGNORE", 
    "_LS_FEEDBACK_EVENT_TO_RIBBON_CLS_FACTORY", 
    "_LS_RIBBON_TYPES_AGGREGATED_WITH_KILL_RIBBON", 
    "_LS_RIBBON_TYPES_COPY_TO", 
    "_ObeliskDamageTransferRibbon", 
    "_PLAYER_FEEDBACK_EXTRA_DATA_CONVERTERS", 
    "_RadioAssistRibbon", 
    "_ReceivedAOEDamageAbilityHitRibbon", 
    "_ReceivedVampireAbilityRibbon", 
    "_Ribbon", 
    "_RibbonClassFactory", 
    "_SingleVehicleReceivedHitRibbon", 
    "_StunAssistRibbon", 
    "_TrackAssistRibbon", 
    "_formatCounter", 
    "_getVehicleData", 
    "_lsActionRibbonFormatter", 
    "_lsActionRibbonFormatterWithRole", 
    "_lsModulesInvulnerabilityRibbonFormatter", 
    "_singleVehRibbonFormatter", 
    "absolute_import", 
    "aggregateWithKillRibbon", 
    "createRibbonsAggregator", 
    "getVehicleRole", 
    "lsCopyTo", 
    "registerRibbonsFactory", 
    "unpackGameplayActionFeedback", 
    "vehicles"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.ATTACK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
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
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ATTACK_REASON", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.BATTLE_EFFICIENCY_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
  "attribute_names": [
    "ARMOR", 
    "ASSIST", 
    "ASSIST_BY_ABILITY", 
    "ASSIST_SPOT", 
    "ASSIST_STUN", 
    "ASSIST_TRACK", 
    "BASE_CAPTURE_BLOCKED", 
    "BERSERKER", 
    "BURN", 
    "CAPTURE", 
    "COMMANDER_COORDINATION", 
    "COMMANDER_EAGLE_EYE", 
    "COMMANDER_EMERGENCY", 
    "COMMANDER_HOLD_LINE", 
    "COMMANDER_STAY_SHARP", 
    "COMMANDER_TUTOR", 
    "CRITS", 
    "DAMAGE", 
    "DAMAGE_BY_AIRSTRIKE", 
    "DAMAGE_BY_ARTILLERY", 
    "DAMAGE_BY_BATTLESHIP", 
    "DAMAGE_BY_DESTROYER", 
    "DAMAGE_BY_MINEFIELD", 
    "DEALT_DMG_BY_CLING_BRANDER", 
    "DEALT_DMG_BY_CORRODING_SHOT", 
    "DEALT_DMG_BY_FIRE_CIRCLE", 
    "DEALT_DMG_BY_THUNDER_STRIKE", 
    "DEATH_ZONE", 
    "DEFENCE", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DESTRUCTION", 
    "DETECTION", 
    "DRIVER_BULLETPROOF", 
    "DRIVER_MOTOR_EXPERT", 
    "DRIVER_SUSPENSION_REPAIR", 
    "ENEMY_SECTOR_CAPTURED", 
    "FIRE_DAMAGE_ZONE", 
    "GUNNER_FOCUS", 
    "GUNNER_LONE_WOLF", 
    "HE_ROCKET", 
    "LOADER_DESPERADO", 
    "LOADER_INTUITION", 
    "LOADER_MELEE", 
    "LOADER_SECOND_CHANCE", 
    "MINEFIELD_ZONE", 
    "PERK", 
    "RADIOMAN_EXPERT", 
    "RADIOMAN_SIDE_BY_SIDE", 
    "RADIOMAN_THREAT_SEARCH", 
    "RAM", 
    "RECEIVED_BURN", 
    "RECEIVED_BY_AIRSTRIKE", 
    "RECEIVED_BY_ARTILLERY", 
    "RECEIVED_BY_CLING_BRANDER", 
    "RECEIVED_BY_CORRODING_SHOT", 
    "RECEIVED_BY_DEATH_ZONE", 
    "RECEIVED_BY_FIRE_CIRCLE", 
    "RECEIVED_BY_MINEFIELD", 
    "RECEIVED_BY_SMOKE", 
    "RECEIVED_BY_THUNDER_STRIKE", 
    "RECEIVED_CRITS", 
    "RECEIVED_DAMAGE", 
    "RECEIVED_DMG_BY_SPAWNED_BOT", 
    "RECEIVED_HE_ROCKET", 
    "RECEIVED_RAM", 
    "RECEIVED_WORLD_COLLISION", 
    "SPAWNED_BOT_DMG", 
    "STATIC_DEATH_ZONE", 
    "STUN", 
    "TEAM_DESTRUCTION", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_RECOVERY", 
    "WEATHER_ZONE", 
    "WORLD_COLLISION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.BATTLE_EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LS_GAMEPLAY_ACTION", 
    "_extra_attrs"
  ], 
  "bases": [
    "BattleFeedbackCommon.BATTLE_EVENT_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.DAMAGE_SOURCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ARTILLERY", 
    "BOMBERS", 
    "HIDE", 
    "PLAYER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.FEEDBACK_EVENT_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.FEEDBACK_EVENT_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSAssistToKillEnemyRibbonsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSAssistToStunEnemyRibbonsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSDamageRibbonsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ATTACK_REASONS", 
    "_DEFAULT_FACTORY"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EQUIPMENT_ACTIVATED", 
    "HEALTH_DRAINED_BY_PASSIVE_VAMPIRE", 
    "HEAL_BY_OBELISK", 
    "HEAL_BY_SELF_SITUATIONAL", 
    "MODULES_DAMAGE_BLOCKED", 
    "UNKNOWN", 
    "VEHICLE_REPAIR_INCOMING", 
    "VEHICLE_REPAIR_OUTCOMING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionRibbonsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GAMEPLAY_ACTIONS", 
    "_getLSRibbonClass", 
    "getRibbonClass", 
    "registerActionRibbon"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionRibbonsFactory._getLSRibbonClass

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionRibbonsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionRibbonsFactory.getRibbonClass

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionRibbonsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionRibbonsFactory.registerActionRibbon

- Kind: method
- Signature: (cls, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionRibbonsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "reason"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSReceiveDamageRibbonsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ATTACK_REASONS", 
    "_DEFAULT_FACTORY"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FEEDBACK_EVENTS_TO_IGNORE", 
    "FEEDBACK_EVENT_TO_RIBBON_CLS_FACTORY", 
    "RIBBON_TYPES_AGGREGATED_WITH_KILL_RIBBON", 
    "RIBBON_TYPES_COPY_TO", 
    "_aggregateRibbons"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregator._aggregateRibbons

- Kind: method
- Signature: (self, ribbons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbons"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregatorPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_aggregateRibbons", 
    "_onPlayerFeedbackReceived"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregator"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregatorPlayer._aggregateRibbons

- Kind: method
- Signature: (self, ribbons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregatorPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbons"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregatorPlayer._onPlayerFeedbackReceived

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregatorPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LS_BATTLE_EFFICIENCY_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "LS_AOE_BURN", 
    "LS_AOE_DAMAGE", 
    "LS_AOE_DAMAGE_RECEIVED", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DMG_VAMPIRE", 
    "LS_DMG_VAMPIRE_RECEIVED", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_HEAL_SITUATIONAL", 
    "LS_MODULES_DAMAGE_BLOCKED", 
    "LS_NITRO_ACTIVATED", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_REPAIR", 
    "LS_REPAIR_BY_OTHER", 
    "LS_REPAIR_OTHER", 
    "LS_REPAIR_VEHICLE_BY_OBELISK", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "FEEDBACK_EVENTS_TO_IGNORE", 
    "FEEDBACK_EVENT_TO_RIBBON_CLS_FACTORY", 
    "KILL_RIBBON_BATTLE_EFFICIENCY_TYPE", 
    "RIBBON_TYPES_AGGREGATED_WITH_KILL_RIBBON", 
    "_RibbonsAggregator__filterRibbons", 
    "_RibbonsAggregator__getSortedList", 
    "_RibbonsAggregator__onRespawnBaseMoving", 
    "_aggregateRibbons", 
    "_onPerksChanged", 
    "_onPlayerFeedbackReceived", 
    "_onPostMortemSwitched", 
    "_onVehicleStateUpdated", 
    "clearRibbonsData", 
    "getRibbon", 
    "resetRibbonData", 
    "resume", 
    "sessionProvider", 
    "start", 
    "stop", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__filterRibbons

- Kind: method
- Signature: (self, ribbons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbons"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__getSortedList

- Kind: method
- Signature: (self, ribbons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbons"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._aggregateRibbons

- Kind: method
- Signature: (self, ribbons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbons"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPerksChanged

- Kind: method
- Signature: (self, perkData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "perkData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPlayerFeedbackReceived

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.clearRibbonsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.getRibbon

- Kind: method
- Signature: (self, ribbonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.resetRibbonData

- Kind: method
- Signature: (self, ribbonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._AssistRibbonClassFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_AssistRibbonClassFactory__radioAssistCls", 
    "_AssistRibbonClassFactory__stunAssistCls", 
    "_AssistRibbonClassFactory__trackAssistCls", 
    "getRibbonClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._AssistRibbonClassFactory.getRibbonClass

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._AssistRibbonClassFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._CausedDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._CausedDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._CausedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ATTACK_REASONS", 
    "_getLSRibbonClass", 
    "getRibbonClass", 
    "registerAttackReasonRibbon"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory._getLSRibbonClass

- Kind: method
- Signature: (cls, reasonID, secondaryReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "reasonID", 
      "secondaryReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory.getRibbonClass

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory.registerAttackReasonRibbon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "reason", 
      "secondaryReason"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAoeFireDamageRibbon

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedAoeAbilityDamage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BATTLE_EFFICIENCY_TYPE", 
    "_canAggregate", 
    "getDamageSource"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedAoeAbilityDamage._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedAoeAbilityDamage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedAoeAbilityDamage.getDamageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedAoeAbilityDamage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedAoeDamageInstantShotRibbon

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedAoeDamageRibbon

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedAoeDrainEnemyHpInstantShotDamageRibbon

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedAoeStunInstantShotRibbon

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BATTLE_EFFICIENCY_TYPE", 
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CausedDamageRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedExtraDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BATTLE_EFFICIENCY_TYPE", 
    "DELAY", 
    "getDamageSource"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon", 
    "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSDelayedRibbonMixin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedExtraDamageRibbon.getDamageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedExtraDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedVampiricDamageRibbon

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSDelayedRibbonMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DELAY", 
    "delayedTill"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSDelayedRibbonMixin.delayedTill

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSDelayedRibbonMixin"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EQUIPMENT_TO_RIBBON", 
    "_canAggregate", 
    "actionValue", 
    "getFormatter", 
    "getType", 
    "isShowActionSource", 
    "shouldShow"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon.actionValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon.isShowActionSource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon.shouldShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_EFFICIENCY_TYPE", 
    "_actionID", 
    "_actionValue", 
    "_aggregate", 
    "_canAggregate", 
    "_effType", 
    "_isPlayerVehicle", 
    "_vehicleID", 
    "actionID", 
    "actionValue", 
    "createFromFeedbackEvent", 
    "getFormatter", 
    "getType", 
    "isShowActionSource", 
    "vehicleID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon.actionID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon.actionValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon.isShowActionSource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon.vehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthByObelisk

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE_EFFICIENCY_TYPE", 
    "_canAggregate", 
    "getFormatter", 
    "isShowActionSource"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthByObelisk._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthByObelisk", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthByObelisk.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthByObelisk", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthByObelisk.isShowActionSource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthByObelisk"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthDrainedByPassiveVampireRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BATTLE_EFFICIENCY_TYPE", 
    "_canAggregate", 
    "isShowActionSource"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthDrainedByPassiveVampireRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthDrainedByPassiveVampireRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthDrainedByPassiveVampireRibbon.isShowActionSource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthDrainedByPassiveVampireRibbon"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BATTLE_EFFICIENCY_TYPE", 
    "_canAggregate", 
    "getType", 
    "healerID", 
    "isSelfHeal"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon.healerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon.isSelfHeal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BATTLE_EFFICIENCY_TYPE", 
    "_aggregate", 
    "_canAggregate", 
    "getFormatter", 
    "isShowActionSource"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon.isShowActionSource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSOutcomingRepairRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BATTLE_EFFICIENCY_TYPE", 
    "_canAggregate", 
    "isShowActionSource"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSOutcomingRepairRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSOutcomingRepairRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSOutcomingRepairRibbon.isShowActionSource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSOutcomingRepairRibbon"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSPassiveFireDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "BATTLE_EFFICIENCY_TYPE"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSReceivedBomberExplosionHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "TYPE", 
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSReceivedBomberExplosionHitRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSReceivedBomberExplosionHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSReceivedBomberExplosionHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSReceivedBomberExplosionHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSSituationalHealRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BATTLE_EFFICIENCY_TYPE", 
    "_canAggregate", 
    "isShowActionSource"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSSituationalHealRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSSituationalHealRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSSituationalHealRibbon.isShowActionSource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSSituationalHealRibbon"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSStunAssistRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_canAggregate", 
    "getDamageSource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StunAssistRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSStunAssistRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSStunAssistRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSStunAssistRibbon.getDamageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSStunAssistRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ObeliskDamageTransferRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "BATTLE_EFFICIENCY_TYPE"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._RadioAssistRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._RadioAssistRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._RadioAssistRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedAOEDamageAbilityHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "TYPE", 
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedAOEDamageAbilityHitRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedAOEDamageAbilityHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedAOEDamageAbilityHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedAOEDamageAbilityHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedVampireAbilityRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "TYPE", 
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedVampireAbilityRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedVampireAbilityRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedVampireAbilityRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedVampireAbilityRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_aggregate", 
    "_canAggregate", 
    "_id", 
    "_isAggregating", 
    "aggregate", 
    "createFromFeedbackEvent", 
    "getFormatter", 
    "getID", 
    "getType", 
    "isAggregating", 
    "isRoleBonus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon.aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon.isAggregating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon.isRoleBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRibbonClass"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory.getRibbonClass

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleReceivedHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_canAggregate", 
    "_extractExtraValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleReceivedHitRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleReceivedHitRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleReceivedHitRibbon._extractExtraValue

- Kind: method
- Signature: (cls, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleReceivedHitRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._StunAssistRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._StunAssistRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._StunAssistRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._TrackAssistRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._TrackAssistRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._TrackAssistRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._formatCounter

- Kind: function
- Signature: (counter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "counter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._getVehicleData

- Kind: function
- Signature: (arenaDP, vehArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arenaDP", 
      "vehArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._lsActionRibbonFormatter

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._lsActionRibbonFormatterWithRole

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._lsModulesInvulnerabilityRibbonFormatter

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._singleVehRibbonFormatter

- Kind: function
- Signature: (ribbon, arenaDP, updater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ribbon", 
      "arenaDP", 
      "updater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.aggregateWithKillRibbon

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.createRibbonsAggregator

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
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.getVehicleRole

- Kind: function
- Signature: (vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/ls_vehicle_role_helper.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.lsCopyTo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ribbonType", 
      "isMergeCopy"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.registerRibbonsFactory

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
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.unpackGameplayActionFeedback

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
    "filename": "last_stand/scripts/common/last_stand_common/ls_battle_feedback.py", 
    "first_line": 23, 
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

- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.ATTACK_REASON — INHERITS → constants.ATTACK_REASON (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.ATTACK_REASON — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.BATTLE_EFFICIENCY_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.BATTLE_EVENT_TYPE — INHERITS → BattleFeedbackCommon.BATTLE_EVENT_TYPE (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.BATTLE_EVENT_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.DAMAGE_SOURCE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.FEEDBACK_EVENT_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.FEEDBACK_EVENT_ID — INHERITS → gui.battle_control.battle_constants.FEEDBACK_EVENT_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSAssistToKillEnemyRibbonsFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSAssistToStunEnemyRibbonsFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSDamageRibbonsFactory — INHERITS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionID — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionRibbonsFactory — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionRibbonsFactory._getLSRibbonClass (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionRibbonsFactory — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionRibbonsFactory.getRibbonClass (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionRibbonsFactory — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionRibbonsFactory.registerActionRibbon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSGameplayActionRibbonsFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSReceiveDamageRibbonsFactory — INHERITS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregatorPlayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregatorPlayer._aggregateRibbons (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregatorPlayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregatorPlayer._onPlayerFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregatorPlayer — INHERITS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregator (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregator._aggregateRibbons (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LSRibbonsAggregator — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.LS_BATTLE_EFFICIENCY_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__filterRibbons (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__getSortedList (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__onRespawnBaseMoving (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._aggregateRibbons (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPerksChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPlayerFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.clearRibbonsData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.getRibbon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.resetRibbonData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.resume (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.suspend (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._AssistRibbonClassFactory — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._AssistRibbonClassFactory.getRibbonClass (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._AssistRibbonClassFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._CausedDamageRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._CausedDamageRibbon.getType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._CausedDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory._getLSRibbonClass (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory.getRibbonClass (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory.registerAttackReasonRibbon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSAbstractDamageRibbonsFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedAoeAbilityDamage — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedAoeAbilityDamage._canAggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedAoeAbilityDamage — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedAoeAbilityDamage.getDamageSource (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedAoeAbilityDamage — INHERITS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon.getFormatter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon.getType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CausedDamageRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedExtraDamageRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedExtraDamageRibbon.getDamageSource (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedExtraDamageRibbon — INHERITS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedExtraDamageRibbon — INHERITS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSDelayedRibbonMixin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSDelayedRibbonMixin — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSDelayedRibbonMixin.delayedTill (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSDelayedRibbonMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon._canAggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon.getFormatter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon.getType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon.actionValue (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon.isShowActionSource (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon.shouldShow (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSEquipmentActivatedRibbon — INHERITS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon._aggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon._canAggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon.createFromFeedbackEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon.getFormatter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon.getType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon.actionID (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon.actionValue (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon.isShowActionSource (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon.vehicleID (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthByObelisk — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthByObelisk._canAggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthByObelisk — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthByObelisk.getFormatter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthByObelisk — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthByObelisk.isShowActionSource (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthByObelisk — INHERITS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthDrainedByPassiveVampireRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthDrainedByPassiveVampireRibbon._canAggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthDrainedByPassiveVampireRibbon — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthDrainedByPassiveVampireRibbon.isShowActionSource (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSHealthDrainedByPassiveVampireRibbon — INHERITS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon._canAggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon.getType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon.healerID (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon.isSelfHeal (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSIncomingRepairRibbon — INHERITS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon._aggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon._canAggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon.getFormatter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon.isShowActionSource (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSModulesDamageBlockedRibbon — INHERITS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSOutcomingRepairRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSOutcomingRepairRibbon._canAggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSOutcomingRepairRibbon — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSOutcomingRepairRibbon.isShowActionSource (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSOutcomingRepairRibbon — INHERITS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSPassiveFireDamageRibbon — INHERITS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSReceivedBomberExplosionHitRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSReceivedBomberExplosionHitRibbon.getFormatter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSReceivedBomberExplosionHitRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSReceivedBomberExplosionHitRibbon.getType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSReceivedBomberExplosionHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSSituationalHealRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSSituationalHealRibbon._canAggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSSituationalHealRibbon — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSSituationalHealRibbon.isShowActionSource (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSSituationalHealRibbon — INHERITS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSGameplayActionRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSStunAssistRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSStunAssistRibbon._canAggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSStunAssistRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSStunAssistRibbon.getDamageSource (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSStunAssistRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StunAssistRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ObeliskDamageTransferRibbon — INHERITS → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._LSCausedDamageRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._RadioAssistRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._RadioAssistRibbon.getType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._RadioAssistRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedAOEDamageAbilityHitRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedAOEDamageAbilityHitRibbon.getFormatter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedAOEDamageAbilityHitRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedAOEDamageAbilityHitRibbon.getType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedAOEDamageAbilityHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedVampireAbilityRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedVampireAbilityRibbon.getFormatter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedVampireAbilityRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedVampireAbilityRibbon.getType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._ReceivedVampireAbilityRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory.getRibbonClass (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon._aggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon._canAggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon.aggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon.createFromFeedbackEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon.getFormatter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon.getID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon.getType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon.isRoleBonus (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon.isAggregating (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._Ribbon — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleReceivedHitRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleReceivedHitRibbon._canAggregate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleReceivedHitRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleReceivedHitRibbon._extractExtraValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleReceivedHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._StunAssistRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._StunAssistRibbon.getType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._StunAssistRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._TrackAssistRibbon — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._TrackAssistRibbon.getType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator._TrackAssistRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator — IMPORTS → BattleReplay (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:00Z | runtime_introspection | Read-only REPL inventory: 148 symbols and 136 relationships.
