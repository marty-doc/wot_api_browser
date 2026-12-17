# gui.battle_control.battle_ctx runtime API

- Module: gui.battle_control.battle_ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:55Z
- Symbols: 122
- Resources: 0

## Runtime symbols

### gui.battle_control.battle_ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BattleContext", 
    "IBattleContext", 
    "IBattleSessionProvider", 
    "R", 
    "Settings", 
    "SquadRoster", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "collectSquadFinder", 
    "dependency", 
    "logging", 
    "player_format"
  ]
}

### gui.battle_control.battle_ctx.BattleContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_isInTeams", 
    "areQuestsEnabledForArena", 
    "createPlayerFullNameFormatter", 
    "extractLastArenaWinStatus", 
    "getArenaDP", 
    "getArenaDescriptionString", 
    "getArenaFrameLabel", 
    "getArenaRespawnIcon", 
    "getArenaScreenIcon", 
    "getArenaSmallIcon", 
    "getArenaTypeName", 
    "getArenaWinString", 
    "getBattleTypeIconPathBig", 
    "getBattleTypeIconPathSmall", 
    "getFrameLabel", 
    "getGuiEventType", 
    "getPlayerFullName", 
    "getPlayerFullNameParts", 
    "getPlayerGuiProps", 
    "getPlayerName", 
    "getSelectedQuestIDs", 
    "getSelectedQuestInfo", 
    "getSessionIDByVehID", 
    "getTeamName", 
    "getVehIDBySessionID", 
    "getVehicleInfo", 
    "hasSquadRestrictions", 
    "isAlly", 
    "isCurrentPlayer", 
    "isEnemy", 
    "isGeneral", 
    "isInTeam", 
    "isInvitationEnabled", 
    "isObserver", 
    "isPlayerObserver", 
    "isSquadMan", 
    "isTeamKiller", 
    "resetPlayerFullNameFormatter", 
    "setLastArenaWinStatus", 
    "setPlayerFullNameFormatter", 
    "start", 
    "stop"
  ], 
  "bases": [
    "skeletons.gui.battle_session.IBattleContext"
  ]
}

### gui.battle_control.battle_ctx.BattleContext._isInTeams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "teams", 
      "vID", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.areQuestsEnabledForArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.createPlayerFullNameFormatter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "showVehShortName", 
      "showClan", 
      "showRegion"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.extractLastArenaWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getArenaDescriptionString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getArenaFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getArenaRespawnIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getArenaScreenIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getArenaSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getArenaTypeName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getArenaWinString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getBattleTypeIconPathBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getBattleTypeIconPathSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getGuiEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID", 
      "pName", 
      "showVehShortName", 
      "showClan", 
      "showRegion"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getPlayerFullNameParts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID", 
      "pName", 
      "showVehShortName", 
      "showClan", 
      "showRegion"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getPlayerGuiProps

- Kind: method
- Signature: (self, vID, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getPlayerName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getSelectedQuestIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getSelectedQuestInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getSessionIDByVehID

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getTeamName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enemy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getVehIDBySessionID

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.getVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.hasSquadRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.isAlly

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.isCurrentPlayer

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.isEnemy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.isGeneral

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.isInTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "teamIdx", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.isInvitationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.isObserver

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.isPlayerObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.isSquadMan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.isTeamKiller

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.resetPlayerFullNameFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.setLastArenaWinStatus

- Kind: method
- Signature: (self, winStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "winStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.setPlayerFullNameFormatter

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.start

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.BattleContext.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.BattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_ctx.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "createPlayerFullNameFormatter", 
    "extractLastArenaWinStatus", 
    "getArenaDP", 
    "getArenaDescriptionString", 
    "getArenaFrameLabel", 
    "getArenaRespawnIcon", 
    "getArenaScreenIcon", 
    "getArenaSmallIcon", 
    "getArenaTypeName", 
    "getArenaWinString", 
    "getBattleTypeIconPathBig", 
    "getBattleTypeIconPathSmall", 
    "getGuiEventType", 
    "getPlayerFullName", 
    "getPlayerFullNameParts", 
    "getPlayerGuiProps", 
    "getPlayerName", 
    "getSelectedQuestIDs", 
    "getSelectedQuestInfo", 
    "getSessionIDByVehID", 
    "getTeamName", 
    "getVehIDBySessionID", 
    "getVehicleInfo", 
    "hasSquadRestrictions", 
    "isAlly", 
    "isCurrentPlayer", 
    "isEnemy", 
    "isInTeam", 
    "isInvitationEnabled", 
    "isObserver", 
    "isPlayerObserver", 
    "isSquadMan", 
    "isTeamKiller", 
    "resetPlayerFullNameFormatter", 
    "setLastArenaWinStatus", 
    "setPlayerFullNameFormatter", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_ctx.IBattleContext.createPlayerFullNameFormatter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "showVehShortName", 
      "showClan", 
      "showRegion"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.extractLastArenaWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getArenaDescriptionString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 908, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getArenaFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getArenaRespawnIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getArenaScreenIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getArenaSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 941, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getArenaTypeName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getArenaWinString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getBattleTypeIconPathBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getBattleTypeIconPathSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getGuiEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID", 
      "pName", 
      "showVehShortName", 
      "showClan", 
      "showRegion"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getPlayerFullNameParts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID", 
      "pName", 
      "showVehShortName", 
      "showClan", 
      "showRegion"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getPlayerGuiProps

- Kind: method
- Signature: (self, vID, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getPlayerName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getSelectedQuestIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getSelectedQuestInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getSessionIDByVehID

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getTeamName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enemy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getVehIDBySessionID

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.getVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.hasSquadRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 929, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.isAlly

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.isCurrentPlayer

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.isEnemy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.isInTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "teamIdx", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.isInvitationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.isObserver

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.isPlayerObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.isSquadMan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.isTeamKiller

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.resetPlayerFullNameFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.setLastArenaWinStatus

- Kind: method
- Signature: (self, winStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "winStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.setPlayerFullNameFormatter

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.start

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleContext.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider"
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider"
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider"
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider"
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider"
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider"
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_ctx.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_ctx.SquadRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### gui.battle_control.battle_ctx._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_control.battle_ctx.collectSquadFinder

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "guiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 407, 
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

- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext._isInTeams (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.areQuestsEnabledForArena (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.createPlayerFullNameFormatter (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.extractLastArenaWinStatus (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getArenaDP (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getArenaDescriptionString (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getArenaFrameLabel (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getArenaRespawnIcon (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getArenaScreenIcon (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getArenaSmallIcon (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getArenaTypeName (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getArenaWinString (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getBattleTypeIconPathBig (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getBattleTypeIconPathSmall (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getFrameLabel (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getGuiEventType (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getPlayerFullNameParts (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getPlayerGuiProps (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getPlayerName (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getSelectedQuestIDs (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getSelectedQuestInfo (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getSessionIDByVehID (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getTeamName (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getVehIDBySessionID (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.getVehicleInfo (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.hasSquadRestrictions (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.isAlly (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.isCurrentPlayer (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.isEnemy (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.isGeneral (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.isInTeam (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.isInvitationEnabled (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.isObserver (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.isPlayerObserver (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.isSquadMan (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.isTeamKiller (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.resetPlayerFullNameFormatter (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.setLastArenaWinStatus (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.setPlayerFullNameFormatter (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.start (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.BattleContext.stop (Runtime class dictionary)
- gui.battle_control.battle_ctx.BattleContext — INHERITS → skeletons.gui.battle_session.IBattleContext (Runtime class __bases__)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.createPlayerFullNameFormatter (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.extractLastArenaWinStatus (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getArenaDP (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getArenaDescriptionString (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getArenaFrameLabel (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getArenaRespawnIcon (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getArenaScreenIcon (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getArenaSmallIcon (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getArenaTypeName (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getArenaWinString (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getBattleTypeIconPathBig (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getBattleTypeIconPathSmall (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getGuiEventType (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getPlayerFullNameParts (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getPlayerGuiProps (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getPlayerName (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getSelectedQuestIDs (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getSelectedQuestInfo (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getSessionIDByVehID (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getTeamName (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getVehIDBySessionID (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.getVehicleInfo (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.hasSquadRestrictions (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.isAlly (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.isCurrentPlayer (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.isEnemy (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.isInTeam (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.isInvitationEnabled (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.isObserver (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.isPlayerObserver (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.isSquadMan (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.isTeamKiller (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.resetPlayerFullNameFormatter (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.setLastArenaWinStatus (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.setPlayerFullNameFormatter (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.start (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleContext.stop (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_ctx.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_ctx.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_ctx.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_ctx.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_ctx.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_ctx.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.battle_ctx.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_ctx.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.battle_ctx.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_ctx.SquadRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- gui.battle_control.battle_ctx — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.battle_ctx — IMPORTS → Settings (Runtime module namespace reference)
- gui.battle_control.battle_ctx — IMPORTS → gui.battle_control.arena_info.player_format (Runtime module namespace reference)
- gui.battle_control.battle_ctx — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.battle_ctx — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.battle_ctx — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:55Z | runtime_introspection | Read-only REPL inventory: 122 symbols and 125 relationships.
