# gui.prb_control.entities.battle_session.legacy.permissions runtime API

- Module: gui.prb_control.entities.battle_session.legacy.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:50Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.battle_session.legacy.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BattleSessionPermissions", 
    "LegacyPermissions", 
    "MaxCount", 
    "TeamNoPlayersInBattle", 
    "prb_getters"
  ]
}

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_canAddPlayers", 
    "canAssignToTeam", 
    "canExitFromQueue", 
    "canSendInvite", 
    "isCreator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
  ]
}

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions._canAddPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.canAssignToTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.canExitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.isCreator

- Kind: method
- Signature: (cls, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "canAssignToTeam", 
    "canChangeArena", 
    "canChangeArenaVOIP", 
    "canChangeComment", 
    "canChangeGamePlayMask", 
    "canChangePlayerTeam", 
    "canChangeVehicle", 
    "canCreateSquad", 
    "canKick", 
    "canMakeOpenedClosed", 
    "canSendInvite", 
    "canSetTeamState"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
  ]
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canAssignToTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeArenaVOIP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeGamePlayMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangePlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canKick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canMakeOpenedClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canSetTeamState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

### gui.prb_control.entities.battle_session.legacy.permissions.MaxCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

### gui.prb_control.entities.battle_session.legacy.permissions.MaxCount.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.MaxCount"
}

### gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_TeamNoPlayersInBattle__isPlayerInBattle", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

### gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle._TeamNoPlayersInBattle__isPlayerInBattle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle"
}

### gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions._canAddPlayers (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.canAssignToTeam (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.isCreator (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions — INHERITS → gui.prb_control.entities.base.legacy.permissions.LegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canAssignToTeam (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeArena (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canSetTeamState (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions — INHERITS → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.permissions.MaxCount — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.MaxCount.check (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.MaxCount — INHERITS → gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle._TeamNoPlayersInBattle__isPlayerInBattle (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle — DECLARES_METHOD → gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle.check (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle — INHERITS → gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.permissions — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:50Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 25 relationships.
