# comp7_light.helpers.comp7_light_server_settings runtime API

- Module: comp7_light.helpers.comp7_light_server_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:33Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### comp7_light.helpers.comp7_light_server_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleReplay", 
    "Comp7LightServerSettings", 
    "Configs", 
    "Event", 
    "EventManager", 
    "ILobbyContext", 
    "_Comp7LightConfig", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "makeTupleByDict", 
    "namedtuple", 
    "viewitems"
  ]
}

### comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7LightServerSettings__lobbyContext", 
    "_Comp7LightServerSettings__onServerSettingsChanged", 
    "_Comp7LightServerSettings__setInitialValues", 
    "_Comp7LightServerSettings__update", 
    "comp7LightConfig", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings._Comp7LightServerSettings__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/helpers/comp7_light_server_settings.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings._Comp7LightServerSettings__setInitialValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/helpers/comp7_light_server_settings.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings._Comp7LightServerSettings__update

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/helpers/comp7_light_server_settings.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings.comp7LightConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings"
}

### comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/helpers/comp7_light_server_settings.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.comp7_light_server_settings.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_LIGHT_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.helpers.comp7_light_server_settings.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### comp7_light.helpers.comp7_light_server_settings.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.comp7_light_server_settings.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.helpers.comp7_light_server_settings.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.comp7_light_server_settings.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.EventManager"
}

### comp7_light.helpers.comp7_light_server_settings.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext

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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext", 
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

### comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig"
  ]
}

### comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/helpers/comp7_light_server_settings.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/helpers/comp7_light_server_settings.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/helpers/comp7_light_server_settings.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.comp7_light_server_settings._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7_light.helpers.comp7_light_server_settings.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ntClass", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.helpers.comp7_light_server_settings.namedtuple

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

### comp7_light.helpers.comp7_light_server_settings.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings._Comp7LightServerSettings__onServerSettingsChanged (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings._Comp7LightServerSettings__setInitialValues (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings._Comp7LightServerSettings__update (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings.fini (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings — DECLARES_PROPERTY → comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings.comp7LightConfig (Runtime property descriptor)
- comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.helpers.comp7_light_server_settings.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.helpers.comp7_light_server_settings.EventManager — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.EventManager.clear (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.EventManager — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.EventManager.register (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.EventManager — DECLARES_PROPERTY → comp7_light.helpers.comp7_light_server_settings.EventManager.hasAnyListener (Runtime property descriptor)
- comp7_light.helpers.comp7_light_server_settings.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.helpers.comp7_light_server_settings.Event — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.Event.clear (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.clear (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getBattlesCount (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getCredentials (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getGuiCtx (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getPeripheryName (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getRegionCode (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getServerSettings (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isAccountComplete (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.setAccountComplete (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.setCredentials (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.setServerSettings (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.update (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_PROPERTY → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.collectUiStats (Runtime property descriptor)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — DECLARES_PROPERTY → comp7_light.helpers.comp7_light_server_settings.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig.asDict (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig.defaults (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig — DECLARES_METHOD → comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig.replace (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig — INHERITS → comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig (Runtime class __bases__)
- comp7_light.helpers.comp7_light_server_settings — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7_light.helpers.comp7_light_server_settings — IMPORTS → BattleReplay (Runtime module namespace reference)
- comp7_light.helpers.comp7_light_server_settings — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_light.helpers.comp7_light_server_settings — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:33Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 55 relationships.
