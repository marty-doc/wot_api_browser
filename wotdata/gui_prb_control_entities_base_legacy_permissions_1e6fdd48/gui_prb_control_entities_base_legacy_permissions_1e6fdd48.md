# gui.prb_control.entities.base.legacy.permissions runtime API

- Module: gui.prb_control.entities.base.legacy.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:51Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.legacy.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ILegacyPermissions", 
    "IPrbPermissions", 
    "LegacyIntroPermissions", 
    "LegacyPermissions", 
    "PREBATTLE_ACCOUNT_STATE", 
    "PREBATTLE_ROLE", 
    "PREBATTLE_TEAM_STATE", 
    "ReprInjector", 
    "TeamStateInfo"
  ]
}

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canAssignToTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions", 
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
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeArenaVOIP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeGamePlayMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangePlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canKick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions", 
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
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canMakeOpenedClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canSetTeamState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions", 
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
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canStartBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.isCreator

- Kind: method
- Signature: (cls, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "roles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.IPrbPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad", 
    "canExitFromQueue", 
    "canSendInvite", 
    "hasSquadArrow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.IPrbPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/permissions.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.IPrbPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/permissions.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canExitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.IPrbPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/permissions.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.IPrbPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/permissions.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.hasSquadArrow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.IPrbPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/permissions.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.LegacyIntroPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
  ]
}

### gui.prb_control.entities.base.legacy.permissions.LegacyIntroPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyIntroPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/permissions.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions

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

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canAssignToTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions", 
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

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions", 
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

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeArenaVOIP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions", 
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

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions", 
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

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeGamePlayMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions", 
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

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangePlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions", 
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

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions", 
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

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions", 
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

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canKick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions", 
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

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canMakeOpenedClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions", 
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

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions", 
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

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canSetTeamState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions", 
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

### gui.prb_control.entities.base.legacy.permissions.PREBATTLE_ACCOUNT_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.prb_control.entities.base.legacy.permissions.PREBATTLE_ROLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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

### gui.prb_control.entities.base.legacy.permissions.PREBATTLE_TEAM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LOCKED", 
    "NOT_READY", 
    "READY"
  ], 
  "bases": []
}

### gui.prb_control.entities.base.legacy.permissions.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.legacy.permissions.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.TeamStateInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isInQueue", 
    "isLocked", 
    "isNotReady", 
    "isReady", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.TeamStateInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.TeamStateInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isNotReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.TeamStateInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.TeamStateInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 139, 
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

- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canAssignToTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeArena (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeDivision (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeSetting (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canSetTeamState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canStartBattle (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.isCreator (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.hasSquadArrow (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.IPrbPermissions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.permissions.LegacyIntroPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.LegacyIntroPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyIntroPermissions — INHERITS → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canAssignToTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeArena (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canSetTeamState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions — INHERITS → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.permissions.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.permissions.TeamStateInfo — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.TeamStateInfo — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isLocked (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.TeamStateInfo — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isNotReady (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.TeamStateInfo — DECLARES_METHOD → gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isReady (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.TeamStateInfo — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:51Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 43 relationships.
