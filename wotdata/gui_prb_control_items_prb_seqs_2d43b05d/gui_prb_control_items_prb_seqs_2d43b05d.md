# gui.prb_control.items.prb_seqs runtime API

- Module: gui.prb_control.items.prb_seqs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:03Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### gui.prb_control.items.prb_seqs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AutoInviteItem", 
    "AutoInvitesIterator", 
    "BadgesHelper", 
    "PREBATTLE_CACHE_KEY", 
    "PREBATTLE_TYPE", 
    "PlayerPrbInfo", 
    "PrbListItem", 
    "PrbListIterator", 
    "RosterIterator", 
    "getPrebattleAutoInvites", 
    "makeLocalServerTime", 
    "passCensor", 
    "time"
  ]
}

### gui.prb_control.items.prb_seqs.AutoInviteItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "addInfo", 
    "arenaTypeID", 
    "description", 
    "isValid", 
    "peripheryID", 
    "prbID", 
    "prbType", 
    "startTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.prb_seqs.AutoInvitesIterator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.items.prb_seqs.BadgesHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BadgesHelper__getBadgeExtraInfo", 
    "_BadgesHelper__getBadgeID", 
    "_BadgesHelper__getSelectedBadges", 
    "getBadge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.prb_seqs.BadgesHelper._BadgesHelper__getBadgeExtraInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.BadgesHelper"
}

### gui.prb_control.items.prb_seqs.BadgesHelper._BadgesHelper__getBadgeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.BadgesHelper"
}

### gui.prb_control.items.prb_seqs.BadgesHelper._BadgesHelper__getSelectedBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.BadgesHelper"
}

### gui.prb_control.items.prb_seqs.BadgesHelper.getBadge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.BadgesHelper"
}

### gui.prb_control.items.prb_seqs.PREBATTLE_CACHE_KEY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_TYPE_ID", 
    "CLUSTER_ID", 
    "COMMENT", 
    "CREATE_TIME", 
    "CREATOR", 
    "CREATOR_BADGES", 
    "CREATOR_CLAN_ABBREV", 
    "CREATOR_CLAN_DB_ID", 
    "CREATOR_DB_ID", 
    "CREATOR_IGR_TYPE", 
    "DESCRIPTION", 
    "IS_FULL", 
    "IS_OPENED", 
    "PLAYER_COUNT", 
    "ROUND_LENGTH", 
    "START_TIME", 
    "STATE", 
    "TYPE"
  ], 
  "bases": []
}

### gui.prb_control.items.prb_seqs.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.prb_control.items.prb_seqs.PlayerPrbInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "accID", 
    "badges", 
    "clanAbbrev", 
    "clanDBID", 
    "dbID", 
    "getBadge", 
    "getEnhancementModules", 
    "getEnhancementVisibility", 
    "getFullName", 
    "getVehicle", 
    "group", 
    "igrType", 
    "inBattle", 
    "isCreator", 
    "isCurrentPlayer", 
    "isOffline", 
    "isReady", 
    "isVehicleSpecified", 
    "lobbyContext", 
    "name", 
    "regionCode", 
    "role", 
    "roster", 
    "state", 
    "time", 
    "vehCompDescr", 
    "vehEnhancements"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.getBadge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.getEnhancementModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.getEnhancementVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.getFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.inBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.isCurrentPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.isOffline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

### gui.prb_control.items.prb_seqs.PlayerPrbInfo.isVehicleSpecified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.PlayerPrbInfo"
}

### gui.prb_control.items.prb_seqs.PrbListItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "arenaTypeID", 
    "badges", 
    "clanAbbrev", 
    "comment", 
    "creator", 
    "creatorDbId", 
    "creatorIgrType", 
    "getBadge", 
    "getCensoredComment", 
    "getCreatorFullName", 
    "isOpened", 
    "playersCount", 
    "prbClusterID", 
    "prbID", 
    "time"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.prb_seqs.PrbListItem.getBadge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.PrbListItem"
}

### gui.prb_control.items.prb_seqs.PrbListItem.getCensoredComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.PrbListItem"
}

### gui.prb_control.items.prb_seqs.PrbListItem.getCreatorFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.prb_seqs.PrbListItem"
}

### gui.prb_control.items.prb_seqs.PrbListIterator

- Kind: function
- Signature: (prebattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.items.prb_seqs.RosterIterator

- Kind: function
- Signature: (roster_data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.items.prb_seqs.getPrebattleAutoInvites

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.items.prb_seqs.makeLocalServerTime

- Kind: function
- Signature: (serverTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.items.prb_seqs.passCensor

- Kind: function
- Signature: (text)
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

- gui.prb_control.items.prb_seqs.AutoInviteItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_seqs.BadgesHelper — DECLARES_METHOD → gui.prb_control.items.prb_seqs.BadgesHelper._BadgesHelper__getBadgeExtraInfo (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.BadgesHelper — DECLARES_METHOD → gui.prb_control.items.prb_seqs.BadgesHelper._BadgesHelper__getBadgeID (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.BadgesHelper — DECLARES_METHOD → gui.prb_control.items.prb_seqs.BadgesHelper._BadgesHelper__getSelectedBadges (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.BadgesHelper — DECLARES_METHOD → gui.prb_control.items.prb_seqs.BadgesHelper.getBadge (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.BadgesHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_seqs.PlayerPrbInfo.getBadge (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_seqs.PlayerPrbInfo.getEnhancementModules (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_seqs.PlayerPrbInfo.getEnhancementVisibility (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_seqs.PlayerPrbInfo.getFullName (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_seqs.PlayerPrbInfo.getVehicle (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_seqs.PlayerPrbInfo.inBattle (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_seqs.PlayerPrbInfo.isCurrentPlayer (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_seqs.PlayerPrbInfo.isOffline (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_seqs.PlayerPrbInfo.isReady (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.prb_seqs.PlayerPrbInfo.isVehicleSpecified (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PlayerPrbInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_seqs.PrbListItem — DECLARES_METHOD → gui.prb_control.items.prb_seqs.PrbListItem.getBadge (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PrbListItem — DECLARES_METHOD → gui.prb_control.items.prb_seqs.PrbListItem.getCensoredComment (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PrbListItem — DECLARES_METHOD → gui.prb_control.items.prb_seqs.PrbListItem.getCreatorFullName (Runtime class dictionary)
- gui.prb_control.items.prb_seqs.PrbListItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.prb_seqs — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:03Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 22 relationships.
