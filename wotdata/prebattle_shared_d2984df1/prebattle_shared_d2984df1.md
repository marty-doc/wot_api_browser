# prebattle_shared runtime API

- Module: prebattle_shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:25Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### prebattle_shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "AmmoIterator", 
    "BadgesCommon", 
    "IGR_TYPE", 
    "IS_DEVELOPMENT", 
    "ITEM_TYPES", 
    "LIMIT_DEFAULTS", 
    "LOG_DEBUG", 
    "PREBATTLE_ACCOUNT_STATE", 
    "PREBATTLE_ROLE", 
    "PrebattleSettings", 
    "SETTING_DEFAULTS", 
    "TeamLimits", 
    "VEHICLE_CLASSES", 
    "_collectCurrentReplaceableVehicleComponents", 
    "absolute_import", 
    "decodeRoster", 
    "encodeRoster", 
    "getClanWarsExtraEquipments", 
    "isObserver", 
    "isTeamValid", 
    "isVehicleValid", 
    "lfilter", 
    "nations", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### prebattle_shared.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### prebattle_shared.AmmoIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### prebattle_shared.AmmoIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "prebattle_shared.AmmoIterator"
}

### prebattle_shared.BadgesCommon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BADGES_EXTRA_INFO", 
    "_BADGE_IDS", 
    "_BADGE_IDS_LEN_FORMAT", 
    "_getBadgeIDsFormat", 
    "_packLen", 
    "_unpackLen", 
    "getExtraInfo", 
    "packPlayerBadges", 
    "selectedBadgesEmpty", 
    "unpackPlayerBadges"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### prebattle_shared.BadgesCommon._getBadgeIDsFormat

- Kind: method
- Signature: (badgesLen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "prebattle_shared.BadgesCommon"
}

### prebattle_shared.BadgesCommon._packLen

- Kind: method
- Signature: (lenValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "prebattle_shared.BadgesCommon"
}

### prebattle_shared.BadgesCommon._unpackLen

- Kind: method
- Signature: (packedData, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "prebattle_shared.BadgesCommon"
}

### prebattle_shared.BadgesCommon.getExtraInfo

- Kind: method
- Signature: (account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "prebattle_shared.BadgesCommon"
}

### prebattle_shared.BadgesCommon.packPlayerBadges

- Kind: method
- Signature: (badgesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "prebattle_shared.BadgesCommon"
}

### prebattle_shared.BadgesCommon.selectedBadgesEmpty

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "prebattle_shared.BadgesCommon"
}

### prebattle_shared.BadgesCommon.unpackPlayerBadges

- Kind: method
- Signature: (packedData, initialOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "prebattle_shared.BadgesCommon"
}

### prebattle_shared.IGR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

### prebattle_shared.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### prebattle_shared.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### prebattle_shared.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prebattle_shared.PREBATTLE_ACCOUNT_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AFK", 
    "IN_BATTLE", 
    "MAIN_STATE_MASK", 
    "NOT_READY", 
    "OFFLINE", 
    "READY", 
    "UNKNOWN"
  ], 
  "bases": []
}

### prebattle_shared.PREBATTLE_ROLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ASSIGNMENT_1", 
    "ASSIGNMENT_1_2", 
    "ASSIGNMENT_2", 
    "CHANGE_ARENA", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_GAMEPLAYSMASK", 
    "INVITE", 
    "KICK_1", 
    "KICK_2", 
    "OPEN_CLOSE", 
    "SEE_1", 
    "SEE_2", 
    "SELF_ASSIGNMENT_1", 
    "SELF_ASSIGNMENT_2", 
    "SQUAD_CREATOR", 
    "SQUAD_DEFAULT", 
    "TEAM_READY_1", 
    "TEAM_READY_2", 
    "TRAINING_CREATOR", 
    "TRAINING_DEFAULT"
  ], 
  "bases": []
}

### prebattle_shared.PrebattleSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getTeamLimits"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### prebattle_shared.PrebattleSettings.getTeamLimits

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "prebattle_shared.PrebattleSettings"
}

### prebattle_shared.TeamLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### prebattle_shared._collectCurrentReplaceableVehicleComponents

- Kind: function
- Signature: (vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prebattle_shared.decodeRoster

- Kind: function
- Signature: (roster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prebattle_shared.encodeRoster

- Kind: function
- Signature: (team, assigned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prebattle_shared.getClanWarsExtraEquipments

- Kind: function
- Signature: (clansEquipments, joinedAccountsDBIDs, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prebattle_shared.isObserver

- Kind: function
- Signature: (vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prebattle_shared.isTeamValid

- Kind: function
- Signature: (accountsInfo, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prebattle_shared.isVehicleValid

- Kind: function
- Signature: (vehDescr, vehAmmo, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prebattle_shared.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true
}

### prebattle_shared.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prebattle_shared.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- prebattle_shared.AmmoIterator — DECLARES_METHOD → prebattle_shared.AmmoIterator.next (Runtime class dictionary)
- prebattle_shared.AmmoIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- prebattle_shared.BadgesCommon — DECLARES_METHOD → prebattle_shared.BadgesCommon._getBadgeIDsFormat (Runtime class dictionary)
- prebattle_shared.BadgesCommon — DECLARES_METHOD → prebattle_shared.BadgesCommon._packLen (Runtime class dictionary)
- prebattle_shared.BadgesCommon — DECLARES_METHOD → prebattle_shared.BadgesCommon._unpackLen (Runtime class dictionary)
- prebattle_shared.BadgesCommon — DECLARES_METHOD → prebattle_shared.BadgesCommon.getExtraInfo (Runtime class dictionary)
- prebattle_shared.BadgesCommon — DECLARES_METHOD → prebattle_shared.BadgesCommon.packPlayerBadges (Runtime class dictionary)
- prebattle_shared.BadgesCommon — DECLARES_METHOD → prebattle_shared.BadgesCommon.selectedBadgesEmpty (Runtime class dictionary)
- prebattle_shared.BadgesCommon — DECLARES_METHOD → prebattle_shared.BadgesCommon.unpackPlayerBadges (Runtime class dictionary)
- prebattle_shared.BadgesCommon — INHERITS → __builtin__.object (Runtime class __bases__)
- prebattle_shared.PrebattleSettings — DECLARES_METHOD → prebattle_shared.PrebattleSettings.getTeamLimits (Runtime class dictionary)
- prebattle_shared.PrebattleSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- prebattle_shared.TeamLimits — INHERITS → __builtin__.object (Runtime class __bases__)
- prebattle_shared — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- prebattle_shared — IMPORTS → items.vehicles (Runtime module namespace reference)
- prebattle_shared — IMPORTS → nations (Runtime module namespace reference)
- prebattle_shared — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:25Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 17 relationships.
