# grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator runtime API

- Module: grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:41Z
- Symbols: 104
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ATTACK_REASON", 
    "BattleReplay", 
    "DAMAGE_SOURCE", 
    "FEEDBACK_EVENT_ID", 
    "GRINCH_BATTLE_EFFICIENCY_TYPES", 
    "GrinchDamageRibbonsFactory", 
    "GrinchReceivedDamageRibbonsFactory", 
    "GrinchRibbonsAggregator", 
    "GrinchRibbonsAggregatorPlayer", 
    "RibbonsAggregator", 
    "_ACCUMULATED_RIBBON_TYPES", 
    "_AbilityAssistBlizzardRibbon", 
    "_AbilityAssistBuffRibbon", 
    "_AbilityAssistSonarRibbon", 
    "_AbstractGrinchRibbonsFactory", 
    "_BaseDefenderBonusRibbon", 
    "_BasePointsRibbon", 
    "_BlizzardDamageRibbon", 
    "_BlizzardReceivedDamageRibbon", 
    "_DEFAULT_RIBBONS_AGGREGATED_WITH_KILL", 
    "_DEFAULT_RIBBON_FACTORIES", 
    "_DartDamageRibbon", 
    "_DartReceivedDamageRibbon", 
    "_GRINCH_FEEDBACK_EVENT_TO_RIBBON_CLS_FACTORY", 
    "_GRINCH_RIBBON_TYPES_AGGREGATED_WITH_KILL_RIBBON", 
    "_MissileDamageReceivedRibbon", 
    "_MissileDamageRibbon", 
    "_PresentsDeliveryRibbon", 
    "_RageReceivedDamageRibbon", 
    "_RibbonClassFactory", 
    "_RibbonSingleClassFactory", 
    "_SingleVehicleDamageRibbon", 
    "_SnowstormDamageRibbon", 
    "_SonarAssistReceivedDamageRibbon", 
    "_SonarDamageRibbon", 
    "_SonarReceivedDamageRibbon", 
    "_TurretDamageRibbon", 
    "_TurretDestroyedRibbon", 
    "_baseRibbonFormatter", 
    "_destroyedTurretsRibbonFormatter", 
    "_formatCounter", 
    "_getVehicleData", 
    "_singleVehFormatterWithNoDmgSource", 
    "_singleVehRibbonFormatter", 
    "absolute_import", 
    "backport", 
    "createRibbonsAggregator", 
    "registerRibbonsFactory"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.ATTACK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "BASE_DEFENDER_BONUS", 
    "BLIZZARD_ABILITY", 
    "DART", 
    "MISSILE_DAMAGE", 
    "RAGE", 
    "REDIRECTED_DAMAGE", 
    "SLAVE_BOT_DAMAGED", 
    "SNOWSTORM", 
    "SONAR_ABILITY", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ATTACK_REASON", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.DAMAGE_SOURCE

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.FEEDBACK_EVENT_ID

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GRINCH_BATTLE_EFFICIENCY_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "BASE_DEFENDER_BONUS", 
    "BLIZZARD_CAUSED_DAMAGE", 
    "DAMAGED_BY_BLIZZARD", 
    "DAMAGED_BY_DART", 
    "DAMAGED_BY_SNOWSTORM", 
    "DART_DAMAGE_CAUSED", 
    "MISSILE_DAMAGE_CAUSED", 
    "MISSILE_DAMAGE_RECEIVED", 
    "PRESENTS_DELIVERY", 
    "RAGE", 
    "SONAR_CAUSED_DAMAGE", 
    "SONAR_DAMAGE", 
    "TURRET_DEALT_DAMAGE", 
    "TURRET_DESTROYED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchDamageRibbonsFactory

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
    "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchReceivedDamageRibbonsFactory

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
    "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FEEDBACK_EVENT_TO_RIBBON_CLS_FACTORY", 
    "RIBBON_TYPES_AGGREGATED_WITH_KILL_RIBBON"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer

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
    "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregator"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer._aggregateRibbons

- Kind: method
- Signature: (self, ribbons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbons"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer._onPlayerFeedbackReceived

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__filterRibbons

- Kind: method
- Signature: (self, ribbons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__getSortedList

- Kind: method
- Signature: (self, ribbons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._aggregateRibbons

- Kind: method
- Signature: (self, ribbons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPerksChanged

- Kind: method
- Signature: (self, perkData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPlayerFeedbackReceived

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.clearRibbonsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.getRibbon

- Kind: method
- Signature: (self, ribbonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.resetRibbonData

- Kind: method
- Signature: (self, ribbonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ATTACK_REASONS", 
    "_getRibbonClass", 
    "getRibbonClass", 
    "registerAttackReasonRibbon"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory._getRibbonClass

- Kind: method
- Signature: (cls, reasonID, secondaryReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "reasonID", 
      "secondaryReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory.getRibbonClass

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory.registerAttackReasonRibbon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory", 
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
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_aggregate", 
    "_points", 
    "createFromFeedbackEvent", 
    "getPoints"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon", 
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
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory.getRibbonClass

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory", 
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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonSingleClassFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_RibbonSingleClassFactory__cls", 
    "getRibbonClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonSingleClassFactory.getRibbonClass

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonSingleClassFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon._extractExtraValue

- Kind: method
- Signature: (cls, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._baseRibbonFormatter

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
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._destroyedTurretsRibbonFormatter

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
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._formatCounter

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._getVehicleData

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._singleVehFormatterWithNoDmgSource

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
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._singleVehRibbonFormatter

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.createRibbonsAggregator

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
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.registerRibbonsFactory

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
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.py", 
    "first_line": 37, 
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

- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.ATTACK_REASON — INHERITS → constants.ATTACK_REASON (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.ATTACK_REASON — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.DAMAGE_SOURCE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.FEEDBACK_EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GRINCH_BATTLE_EFFICIENCY_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchDamageRibbonsFactory — INHERITS → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchReceivedDamageRibbonsFactory — INHERITS → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer._aggregateRibbons (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer._onPlayerFeedbackReceived (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer — INHERITS → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregator (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregator — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__filterRibbons (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__getSortedList (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__onRespawnBaseMoving (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._aggregateRibbons (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPerksChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPlayerFeedbackReceived (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPostMortemSwitched (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.clearRibbonsData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.getRibbon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.resetRibbonData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.resume (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.suspend (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory._getRibbonClass (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory.getRibbonClass (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory.registerAttackReasonRibbon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon._aggregate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon.createFromFeedbackEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon.getPoints (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory.getRibbonClass (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonSingleClassFactory — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonSingleClassFactory.getRibbonClass (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonSingleClassFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon._canAggregate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon._extractExtraValue (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator — IMPORTS → BattleReplay (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:41Z | runtime_introspection | Read-only REPL inventory: 104 symbols and 98 relationships.
