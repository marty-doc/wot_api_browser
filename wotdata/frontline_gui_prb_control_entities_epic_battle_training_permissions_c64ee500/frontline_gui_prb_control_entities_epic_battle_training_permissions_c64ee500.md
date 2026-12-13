# frontline.gui.prb_control.entities.epic_battle_training.permissions runtime API

- Module: frontline.gui.prb_control.entities.epic_battle_training.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:52Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### frontline.gui.prb_control.entities.epic_battle_training.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "EpicBattleTrainingIntroPermissions", 
    "EpicBattleTrainingPermissions", 
    "ILegacyPermissions", 
    "LegacyPermissions", 
    "PREBATTLE_ROLE", 
    "absolute_import"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingIntroPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingIntroPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingIntroPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "canChangeSetting", 
    "canChangeVehicle", 
    "canCreateSquad", 
    "canStartBattle", 
    "isCreator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canChangeSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canStartBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.isCreator

- Kind: method
- Signature: (cls, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "canAssignToTeam", 
    "canChangeArena", 
    "canChangeArenaVOIP", 
    "canChangeComment", 
    "canChangeDivision", 
    "canChangeGamePlayMask", 
    "canChangePlayerTeam", 
    "canChangeSetting", 
    "canKick", 
    "canMakeOpenedClosed", 
    "canSetTeamState", 
    "canStartBattle", 
    "isCreator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canAssignToTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeArenaVOIP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeGamePlayMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangePlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canKick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canMakeOpenedClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canSetTeamState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canStartBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.isCreator

- Kind: method
- Signature: (cls, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions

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

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canAssignToTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeArenaVOIP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeGamePlayMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangePlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canKick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canMakeOpenedClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canSetTeamState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

### frontline.gui.prb_control.entities.epic_battle_training.permissions.PREBATTLE_ROLE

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingIntroPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingIntroPermissions.canCreateSquad (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingIntroPermissions — INHERITS → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canChangeSetting (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canChangeVehicle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canCreateSquad (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canStartBattle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.isCreator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions — INHERITS → gui.prb_control.entities.base.legacy.permissions.LegacyPermissions (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canAssignToTeam (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeArena (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeComment (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeDivision (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeSetting (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canKick (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canSetTeamState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canStartBattle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.isCreator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canAssignToTeam (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeArena (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeComment (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeVehicle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canCreateSquad (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canKick (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canSendInvite (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canSetTeamState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions — INHERITS → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:52Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 35 relationships.
