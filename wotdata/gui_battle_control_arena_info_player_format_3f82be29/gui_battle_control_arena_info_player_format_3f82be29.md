# gui.battle_control.arena_info.player_format runtime API

- Module: gui.battle_control.arena_info.player_format
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:51Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### gui.battle_control.arena_info.player_format

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ILobbyContext", 
    "PlayerFormatResult", 
    "PlayerFullNameFormatter", 
    "_FORMAT_MASK", 
    "_PLAYER_FULL_NAME_FORMATS", 
    "absolute_import", 
    "dependency", 
    "getRegionCode", 
    "namedtuple"
  ]
}

### gui.battle_control.arena_info.player_format.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.player_format.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext"
}

### gui.battle_control.arena_info.player_format.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext"
}

### gui.battle_control.arena_info.player_format.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.PlayerFormatResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PlayerFormatResult(playerFullName, playerName, playerFakeName, clanAbbrev, regionCode, vehicleName)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "clanAbbrev", 
    "playerFakeName", 
    "playerFullName", 
    "playerName", 
    "regionCode", 
    "vehicleName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.arena_info.player_format.PlayerFormatResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.PlayerFormatResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.PlayerFormatResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PlayerFormatResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.PlayerFormatResult", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.PlayerFormatResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PlayerFormatResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.PlayerFormatResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.player_format.PlayerFormatResult.clanAbbrev

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.player_format.PlayerFormatResult"
}

### gui.battle_control.arena_info.player_format.PlayerFormatResult.playerFakeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.player_format.PlayerFormatResult"
}

### gui.battle_control.arena_info.player_format.PlayerFormatResult.playerFullName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.player_format.PlayerFormatResult"
}

### gui.battle_control.arena_info.player_format.PlayerFormatResult.playerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.player_format.PlayerFormatResult"
}

### gui.battle_control.arena_info.player_format.PlayerFormatResult.regionCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.player_format.PlayerFormatResult"
}

### gui.battle_control.arena_info.player_format.PlayerFormatResult.vehicleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.player_format.PlayerFormatResult"
}

### gui.battle_control.arena_info.player_format.PlayerFullNameFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_normalizePlayerName", 
    "create", 
    "format", 
    "setClanShown", 
    "setRegionShown", 
    "setVehicleShortNameShown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.player_format.PlayerFullNameFormatter._normalizePlayerName

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.PlayerFullNameFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/player_format.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.PlayerFullNameFormatter.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.PlayerFullNameFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "isVehicleShortNameShown", 
      "isClanShown", 
      "isRegionShown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/player_format.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.PlayerFullNameFormatter.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.PlayerFullNameFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vInfoVO", 
      "playerName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/player_format.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.PlayerFullNameFormatter.setClanShown

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.PlayerFullNameFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/player_format.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.PlayerFullNameFormatter.setRegionShown

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.PlayerFullNameFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/player_format.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format.PlayerFullNameFormatter.setVehicleShortNameShown

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.player_format.PlayerFullNameFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/player_format.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.player_format._FORMAT_MASK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "NONE", 
    "REGION", 
    "REG_CLAN", 
    "VEHICLE", 
    "VEH_CLAN", 
    "VEH_REGION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.player_format.getRegionCode

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.player_format.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.update (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.player_format.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_PROPERTY → gui.battle_control.arena_info.player_format.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_control.arena_info.player_format.ILobbyContext — DECLARES_PROPERTY → gui.battle_control.arena_info.player_format.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_control.arena_info.player_format.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_METHOD → gui.battle_control.arena_info.player_format.PlayerFormatResult._asdict (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_METHOD → gui.battle_control.arena_info.player_format.PlayerFormatResult._make (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_METHOD → gui.battle_control.arena_info.player_format.PlayerFormatResult._replace (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_PROPERTY → gui.battle_control.arena_info.player_format.PlayerFormatResult.clanAbbrev (Runtime property descriptor)
- gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_PROPERTY → gui.battle_control.arena_info.player_format.PlayerFormatResult.playerFakeName (Runtime property descriptor)
- gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_PROPERTY → gui.battle_control.arena_info.player_format.PlayerFormatResult.playerFullName (Runtime property descriptor)
- gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_PROPERTY → gui.battle_control.arena_info.player_format.PlayerFormatResult.playerName (Runtime property descriptor)
- gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_PROPERTY → gui.battle_control.arena_info.player_format.PlayerFormatResult.regionCode (Runtime property descriptor)
- gui.battle_control.arena_info.player_format.PlayerFormatResult — DECLARES_PROPERTY → gui.battle_control.arena_info.player_format.PlayerFormatResult.vehicleName (Runtime property descriptor)
- gui.battle_control.arena_info.player_format.PlayerFormatResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.arena_info.player_format.PlayerFullNameFormatter — DECLARES_METHOD → gui.battle_control.arena_info.player_format.PlayerFullNameFormatter._normalizePlayerName (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.PlayerFullNameFormatter — DECLARES_METHOD → gui.battle_control.arena_info.player_format.PlayerFullNameFormatter.create (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.PlayerFullNameFormatter — DECLARES_METHOD → gui.battle_control.arena_info.player_format.PlayerFullNameFormatter.format (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.PlayerFullNameFormatter — DECLARES_METHOD → gui.battle_control.arena_info.player_format.PlayerFullNameFormatter.setClanShown (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.PlayerFullNameFormatter — DECLARES_METHOD → gui.battle_control.arena_info.player_format.PlayerFullNameFormatter.setRegionShown (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.PlayerFullNameFormatter — DECLARES_METHOD → gui.battle_control.arena_info.player_format.PlayerFullNameFormatter.setVehicleShortNameShown (Runtime class dictionary)
- gui.battle_control.arena_info.player_format.PlayerFullNameFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.player_format._FORMAT_MASK — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.player_format — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:51Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 53 relationships.
