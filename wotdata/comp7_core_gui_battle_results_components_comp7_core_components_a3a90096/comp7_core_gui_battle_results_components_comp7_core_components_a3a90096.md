# comp7_core.gui.battle_results.components.comp7_core_components runtime API

- Module: comp7_core.gui.battle_results.components.comp7_core_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:29Z
- Symbols: 152
- Resources: 0

## Runtime symbols

### comp7_core.gui.battle_results.components.comp7_core_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AllComp7CoreVehicleStatValuesBlock", 
    "Comp7CoreTeamStatsBlock", 
    "Comp7CoreVehicleStatValuesBlock", 
    "Comp7CoreVehicleStatsBlock", 
    "EfficiencyTitleWithSkills", 
    "EntityCaptured", 
    "IsDeserterFlag", 
    "PersonalVehiclesComp7CoreStatsBlock", 
    "R", 
    "RegularVehicleStatValuesBlock", 
    "RegularVehicleStatsBlock", 
    "TeamStatsBlock", 
    "_getStunFilter", 
    "absolute_import", 
    "backport", 
    "base", 
    "checkIfDeserter", 
    "style"
  ]
}

### comp7_core.gui.battle_results.components.comp7_core_components.AllComp7CoreVehicleStatValuesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### comp7_core.gui.battle_results.components.comp7_core_components.AllComp7CoreVehicleStatValuesBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.AllComp7CoreVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_results/components/comp7_core_components.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreTeamStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.vehicles.TeamStatsBlock"
  ]
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "capturePoints", 
    "capturedPointsOfInterest", 
    "damageAssisted", 
    "damageAssistedStun", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damageDealtBySkills", 
    "damagedKilled", 
    "directHitsReceived", 
    "explosionHits", 
    "explosionHitsReceived", 
    "healed", 
    "hits", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "piercingsReceived", 
    "roleSkillUsed", 
    "setRecord", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "teamHitsDamage"
  ], 
  "bases": [
    "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
  ]
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.capturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.capturedPointsOfInterest

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageAssistedStun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageBlockedByArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageDealtBySkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damagedKilled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.directHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.explosionHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.explosionHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.healed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.hits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.mileage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.noDamageDirectHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.piercingsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.roleSkillUsed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_results/components/comp7_core_components.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.shots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.sniperDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.spotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.stunDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.stunNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.teamHitsDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "achievements", 
    "achievementsCount", 
    "badge", 
    "damageDealt", 
    "deathReason", 
    "fortResource", 
    "hasSelectedBadge", 
    "intCD", 
    "isKilledByTeamKiller", 
    "isPersonal", 
    "isPersonalSquad", 
    "isPrematureLeave", 
    "isSuperSquad", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "player", 
    "playerID", 
    "playerRank", 
    "prestigePoints", 
    "rank", 
    "rankIcon", 
    "realKills", 
    "respawns", 
    "setRecord", 
    "squadIndex", 
    "statValues", 
    "suffixBadgeIcon", 
    "suffixBadgeStripIcon", 
    "tkills", 
    "vehicleIcon", 
    "vehicleName", 
    "vehicleShortName", 
    "vehicleSort", 
    "vehicleState", 
    "vehicleStatePrefix", 
    "vehicleStateSuffix", 
    "vehicles", 
    "xp", 
    "xpSort"
  ], 
  "bases": [
    "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
  ]
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.achievements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.achievementsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.badge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.deathReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.fortResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.hasSelectedBadge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isKilledByTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isPersonal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isPersonalSquad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isPrematureLeave

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isSuperSquad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.killerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.kills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.player

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.playerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.playerRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.prestigePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.rankIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.realKills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.respawns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_results/components/comp7_core_components.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.squadIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.statValues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.suffixBadgeIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.suffixBadgeStripIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.tkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleShortName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleSort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleStatePrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleStateSuffix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.xpSort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.EfficiencyTitleWithSkills

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### comp7_core.gui.battle_results.components.comp7_core_components.EfficiencyTitleWithSkills._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.EfficiencyTitleWithSkills", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_results/components/comp7_core_components.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.EntityCaptured

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "POI_CAPTURABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.battle_results.components.comp7_core_components.IsDeserterFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### comp7_core.gui.battle_results.components.comp7_core_components.IsDeserterFlag._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.IsDeserterFlag", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_results/components/comp7_core_components.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.PersonalVehiclesComp7CoreStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### comp7_core.gui.battle_results.components.comp7_core_components.PersonalVehiclesComp7CoreStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.PersonalVehiclesComp7CoreStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_results/components/comp7_core_components.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_RegularVehicleStatValuesBlock__rawDamageAssistedStun", 
    "_RegularVehicleStatValuesBlock__rawStunNum", 
    "_filters", 
    "_isPersonal", 
    "addFilters", 
    "capturePoints", 
    "damageAssisted", 
    "damageAssistedStun", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damagedKilled", 
    "directHitsReceived", 
    "explosionHits", 
    "explosionHitsReceived", 
    "getVO", 
    "hits", 
    "lobbyContext", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "piercingsReceived", 
    "setPersonal", 
    "setRecord", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "teamHitsDamage"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.addFilters

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.capturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageAssistedStun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageBlockedByArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damagedKilled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.directHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.explosionHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.explosionHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.hits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.mileage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.noDamageDirectHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.piercingsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.setPersonal

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.shots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.sniperDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.spotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.stunDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.stunNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.teamHitsDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_isObserver", 
    "_processVehicles", 
    "_setAchievements", 
    "_setBadge", 
    "_setPlayerInfo", 
    "_setTotalStats", 
    "_setVehicleInfo", 
    "_setVehicleState", 
    "_setVehiclesStats", 
    "achievements", 
    "achievementsCount", 
    "badge", 
    "damageDealt", 
    "deathReason", 
    "fortResource", 
    "hasSelectedBadge", 
    "intCD", 
    "isKilledByTeamKiller", 
    "isPersonal", 
    "isPersonalSquad", 
    "isPrematureLeave", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "player", 
    "playerID", 
    "playerRank", 
    "rank", 
    "rankIcon", 
    "realKills", 
    "respawns", 
    "setRecord", 
    "squadIndex", 
    "statValues", 
    "suffixBadgeIcon", 
    "suffixBadgeStripIcon", 
    "tkills", 
    "vehicleIcon", 
    "vehicleName", 
    "vehicleShortName", 
    "vehicleSort", 
    "vehicleState", 
    "vehicleStatePrefix", 
    "vehicleStateSuffix", 
    "vehicles", 
    "xp", 
    "xpSort"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._processVehicles

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setAchievements

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setBadge

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setPlayerInfo

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setTotalStats

- Kind: method
- Signature: (self, result, noPenalties)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "noPenalties"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setVehicleInfo

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setVehicleState

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setVehiclesStats

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.achievements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.achievementsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.badge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.deathReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.fortResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.hasSelectedBadge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isKilledByTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isPersonal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isPersonalSquad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isPrematureLeave

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.killerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.kills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.player

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.playerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.playerRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.rankIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.realKills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.respawns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.squadIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.statValues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.suffixBadgeIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.suffixBadgeStripIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.tkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleShortName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleSort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleStatePrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleStateSuffix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.xpSort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock"
}

### comp7_core.gui.battle_results.components.comp7_core_components.TeamStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TeamStatsBlock__class", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### comp7_core.gui.battle_results.components.comp7_core_components.TeamStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.comp7_core_components.TeamStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components._getStunFilter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.comp7_core_components.checkIfDeserter

- Kind: function
- Signature: (reusable, fairplayViolation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "reusable", 
      "fairplayViolation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_results/components/comp7_core_components.py", 
    "first_line": 15, 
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

- comp7_core.gui.battle_results.components.comp7_core_components.AllComp7CoreVehicleStatValuesBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.AllComp7CoreVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.AllComp7CoreVehicleStatValuesBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreTeamStatsBlock — INHERITS → gui.battle_results.components.vehicles.TeamStatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.capturePoints (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.capturedPointsOfInterest (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageAssisted (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageAssistedStun (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageBlockedByArmor (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageDealt (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damageDealtBySkills (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.damagedKilled (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.directHitsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.explosionHits (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.explosionHitsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.healed (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.hits (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.mileage (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.noDamageDirectHitsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.piercingsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.roleSkillUsed (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.shots (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.sniperDamageDealt (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.spotted (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.stunDuration (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.stunNum (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock.teamHitsDamage (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatValuesBlock — INHERITS → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.achievements (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.achievementsCount (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.badge (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.damageDealt (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.deathReason (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.fortResource (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.hasSelectedBadge (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.intCD (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isKilledByTeamKiller (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isPersonal (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isPersonalSquad (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isPrematureLeave (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isSuperSquad (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.isTeamKiller (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.killerID (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.kills (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.player (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.playerID (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.playerRank (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.prestigePoints (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.rank (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.rankIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.realKills (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.respawns (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.squadIndex (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.statValues (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.suffixBadgeIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.suffixBadgeStripIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.tkills (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleName (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleShortName (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleSort (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleState (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleStatePrefix (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicleStateSuffix (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.vehicles (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.xp (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock.xpSort (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.Comp7CoreVehicleStatsBlock — INHERITS → gui.battle_results.components.vehicles.RegularVehicleStatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.EfficiencyTitleWithSkills — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.EfficiencyTitleWithSkills._convert (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.EfficiencyTitleWithSkills — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.EntityCaptured — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.IsDeserterFlag — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.IsDeserterFlag._convert (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.IsDeserterFlag — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.PersonalVehiclesComp7CoreStatsBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.PersonalVehiclesComp7CoreStatsBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.PersonalVehiclesComp7CoreStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.addFilters (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.getVO (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.setPersonal (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.capturePoints (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageAssisted (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageAssistedStun (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageBlockedByArmor (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damageDealt (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.damagedKilled (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.directHitsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.explosionHits (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.explosionHitsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.hits (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.mileage (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.noDamageDirectHitsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.piercingsReceived (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.shots (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.sniperDamageDealt (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.spotted (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.stunDuration (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.stunNum (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock.teamHitsDamage (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatValuesBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._processVehicles (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setAchievements (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setBadge (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setPlayerInfo (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setTotalStats (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setVehicleInfo (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setVehicleState (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock._setVehiclesStats (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.achievements (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.achievementsCount (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.badge (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.damageDealt (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.deathReason (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.fortResource (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.hasSelectedBadge (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.intCD (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isKilledByTeamKiller (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isPersonal (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isPersonalSquad (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isPrematureLeave (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.isTeamKiller (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.killerID (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.kills (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.player (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.playerID (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.playerRank (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.rank (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.rankIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.realKills (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.respawns (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.squadIndex (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.statValues (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.suffixBadgeIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.suffixBadgeStripIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.tkills (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleIcon (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleName (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleShortName (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleSort (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleState (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleStatePrefix (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicleStateSuffix (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.vehicles (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.xp (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock.xpSort (Runtime property descriptor)
- comp7_core.gui.battle_results.components.comp7_core_components.RegularVehicleStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components.TeamStatsBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.comp7_core_components.TeamStatsBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.comp7_core_components.TeamStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.comp7_core_components — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- comp7_core.gui.battle_results.components.comp7_core_components — IMPORTS → gui.battle_results.components.style (Runtime module namespace reference)
- comp7_core.gui.battle_results.components.comp7_core_components — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:29Z | runtime_introspection | Read-only REPL inventory: 152 symbols and 152 relationships.
