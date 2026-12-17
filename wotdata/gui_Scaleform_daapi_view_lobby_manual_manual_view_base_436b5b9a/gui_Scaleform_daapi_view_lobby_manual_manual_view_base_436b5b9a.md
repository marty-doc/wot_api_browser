# gui.Scaleform.daapi.view.lobby.manual.manual_view_base runtime API

- Module: gui.Scaleform.daapi.view.lobby.manual.manual_view_base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:11Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CommonSoundSpaceSettings", 
    "ILobbyContext", 
    "IManualController", 
    "ManualViewBase", 
    "States", 
    "StatesGroup", 
    "View", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "getNewContentCount", 
    "getView", 
    "isActivated", 
    "pageFilter", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController.getNewContentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController.getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController.isActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController.pageFilter

- Kind: method
- Signature: (self, pageType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pageType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lessonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BC_HANGAR_MUSIC_GUIDE_ENTER_SOUND_ID", 
    "BC_HANGAR_MUSIC_GUIDE_EXIT_SOUND_ID", 
    "SOUND_SPACE", 
    "SOUND_STATE_PLACE", 
    "STATE_PLACE_GARAGE", 
    "STATE_PLACE_MENU_GUIDE", 
    "_COMMON_SOUND_SPACE", 
    "_ManualViewBase__onServerSettingChanged", 
    "_close", 
    "closeView", 
    "lobbyContext", 
    "manualController"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase._ManualViewBase__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/manual/manual_view_base.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase._close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/manual/manual_view_base.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/manual/manual_view_base.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.States

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "HANGAR_FILTERED_OFF", 
    "HANGAR_FILTERED_ON", 
    "HANGAR_PLACE_GARAGE", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "VIDEO_OVERLAY_OFF", 
    "VIDEO_OVERLAY_ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.StatesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HANGAR_FILTERED", 
    "HANGAR_PLACE", 
    "HANGAR_PLACE_BATTLE_PASS", 
    "HANGAR_PLACE_TASKS", 
    "OVERLAY_HANGAR_GENERAL", 
    "VIDEO_OVERLAY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__tutorialLoader", 
    "_destroy", 
    "_populate", 
    "alias", 
    "canBeClosed", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "initSoundManager", 
    "isViewModal", 
    "isVisible", 
    "key", 
    "layer", 
    "onFocusIn", 
    "setCurrentScope", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "setupContextHints", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta", 
    "gui.Scaleform.framework.entities.view_interface.ViewInterface"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.getUniqueName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.initSoundManager

- Kind: method
- Signature: (self, soundSpace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundSpace"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.setCurrentScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.setupContextHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hintID", 
      "hintsArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_view_base._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController.getNewContentCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController.getView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController.isActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController.pageFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.IManualController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase._ManualViewBase__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase._close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.StatesGroup — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.States — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View._destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.canBeClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.getParentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.getUniqueName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.initSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.isViewModal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.setCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.setParentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.setUniqueName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.setupContextHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.key (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.layer (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.soundManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.uniqueName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View.viewScope (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base.View — INHERITS → gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.manual.manual_view_base — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:11Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 90 relationships.
