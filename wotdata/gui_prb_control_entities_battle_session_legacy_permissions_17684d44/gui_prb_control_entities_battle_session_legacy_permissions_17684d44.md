# gui.prb_control.entities.battle_session.legacy.permissions runtime API

- Module: gui.prb_control.entities.battle_session.legacy.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:11Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.battle_session.legacy.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 5, 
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
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/permissions.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.canAssignToTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "isSelfAssignment"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/permissions.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.canExitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/permissions.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/permissions.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.isCreator

- Kind: method
- Signature: (cls, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "roles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/permissions.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "isSelfAssignment"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeArenaVOIP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeGamePlayMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangePlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canKick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canMakeOpenedClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canSetTeamState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.MaxCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.MaxCount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rosters", 
      "team", 
      "teamLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rosters", 
      "team", 
      "teamLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 129, 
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

- 2026-12-17T12:27:11Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 25 relationships.
