# gui.server_events.personal_missions_cache runtime API

- Module: gui.server_events.personal_missions_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:20Z
- Symbols: 305
- Resources: 0

## Runtime symbols

### gui.server_events.personal_missions_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_MODE_VEHICLE_TAGS", 
    "Event", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCache", 
    "ISettingsCore", 
    "LVL_RESTRICTED_OPERATIONS_ID", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "PERSONAL_MISSION_REGULAR_MIN_LEVEL", 
    "PMCampaign", 
    "PMOperation", 
    "PM_BRANCH", 
    "PM_BRANCH_TO_FREE_TOKEN_NAME", 
    "PM_TUTOR_FIELDS", 
    "PersonalMission", 
    "PersonalMissionsCache", 
    "PersonalMissionsProgressRequester", 
    "_ALL_SYNCED", 
    "_EVENTS_CACHE_UPDATED", 
    "_PMBranch", 
    "_SETTINGS_SYNCED", 
    "checkForTags", 
    "defaultdict", 
    "dependency", 
    "first", 
    "personal_missions", 
    "processDisabledFlag", 
    "typing", 
    "vehicleRequirementsCheck", 
    "vehicles", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.server_events.personal_missions_cache.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.server_events.personal_missions_cache.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.IItemsCache"
}

### gui.server_events.personal_missions_cache.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.IItemsCache"
}

### gui.server_events.personal_missions_cache.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.IItemsCache"
}

### gui.server_events.personal_missions_cache.ILobbyContext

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

### gui.server_events.personal_missions_cache.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

### gui.server_events.personal_missions_cache.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext"
}

### gui.server_events.personal_missions_cache.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ILobbyContext", 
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

### gui.server_events.personal_missions_cache.ISettingsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_missions_cache.ISettingsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCache.delSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCache.getSectionSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCache.getSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCache.getVersion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCache.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCache.setSectionSettings

- Kind: method
- Signature: (self, section, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCache.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCache.setVersion

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCache.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

### gui.server_events.personal_missions_cache.ISettingsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache", 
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
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCache"
}

### gui.server_events.personal_missions_cache.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_missions_cache.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

### gui.server_events.personal_missions_cache.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

### gui.server_events.personal_missions_cache.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

### gui.server_events.personal_missions_cache.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

### gui.server_events.personal_missions_cache.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore"
}

### gui.server_events.personal_missions_cache.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.personal_missions_cache.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.personal_missions_cache.PERSONAL_MISSION_REGULAR_MIN_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.personal_missions_cache.PMCampaign

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_PMCampaign__branch", 
    "_PMCampaign__campaignFinishedQuest", 
    "_PMCampaign__id", 
    "_PMCampaign__info", 
    "_PMCampaign__isFullCompleted", 
    "_PMCampaign__isStarted", 
    "_PMCampaign__isUnlocked", 
    "_PMCampaign__operations", 
    "addOperation", 
    "getCampaignFinishedQuest", 
    "getID", 
    "getName", 
    "getOperations", 
    "getUserDescription", 
    "getUserName", 
    "isFullCompleted", 
    "isStarted", 
    "isUnlocked", 
    "updateProgress"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_missions_cache.PMCampaign.addOperation

- Kind: method
- Signature: (self, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1047, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMCampaign.getCampaignFinishedQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMCampaign.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMCampaign.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMCampaign.getOperations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMCampaign.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMCampaign.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMCampaign.isFullCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMCampaign.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMCampaign.isUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMCampaign.updateProgress

- Kind: method
- Signature: (self, hiddenQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMCampaign", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hiddenQuests"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 95, 
  "attribute_names": [
    "_PMOperation__achievements", 
    "_PMOperation__bonuses", 
    "_PMOperation__branch", 
    "_PMOperation__disabled", 
    "_PMOperation__finalQuests", 
    "_PMOperation__freeTokensCount", 
    "_PMOperation__freeTokensTotalCount", 
    "_PMOperation__getOperationMissionCategoryIconPath", 
    "_PMOperation__getVehDetailsFromTokens", 
    "_PMOperation__hasRequiredVehicles", 
    "_PMOperation__id", 
    "_PMOperation__info", 
    "_PMOperation__initialQuests", 
    "_PMOperation__isAwardAchieved", 
    "_PMOperation__isPaused", 
    "_PMOperation__isUnlocked", 
    "_PMOperation__isWithAwardListBranch", 
    "_PMOperation__isWithoutAwardListBranch", 
    "_PMOperation__pmPointsMaxCount", 
    "_PMOperation__pmPointsTotalCount", 
    "_PMOperation__quests", 
    "_PMOperation__requiredLevel", 
    "_PMOperation__rewardHonorQuest", 
    "_PMOperation__rewardQuest", 
    "_PMOperation__tokens", 
    "_PMOperation__vehDetails", 
    "addQuest", 
    "getAchievements", 
    "getAllianceID", 
    "getAwardListRewardHonorQuest", 
    "getBonuses", 
    "getBranch", 
    "getBranchName", 
    "getCampaignID", 
    "getChainByClassifierAttr", 
    "getChainClassifier", 
    "getChainDescription", 
    "getChainIcon", 
    "getChainMajorTag", 
    "getChainName", 
    "getChainSize", 
    "getChainSortKey", 
    "getChainTotalTokensCount", 
    "getChainsCount", 
    "getCompletedFinalQuests", 
    "getCompletedQuests", 
    "getFinalQuests", 
    "getFreeTokensCount", 
    "getFreeTokensTotalCount", 
    "getFullCompletedQuests", 
    "getID", 
    "getIconID", 
    "getInProgressQuests", 
    "getInitialQuests", 
    "getIterationChain", 
    "getMaxPmPointsCount", 
    "getName", 
    "getNextOperationIDs", 
    "getPMAwardListVehicleBonus", 
    "getPawnedQuests", 
    "getPrice", 
    "getQuests", 
    "getQuestsByFilter", 
    "getQuestsCount", 
    "getQuestsInChainByFilter", 
    "getRequiredVehicleLevel", 
    "getRewardQuest", 
    "getShortUserName", 
    "getSmallChainIcon", 
    "getTokens", 
    "getTokensCount", 
    "getTokensPawnedCount", 
    "getTotalPmPointsCount", 
    "getTotalTokensCount", 
    "getUserDescription", 
    "getUserName", 
    "getVehDetails", 
    "getVehicleBonus", 
    "hasCollectedAllPoints", 
    "hasRequiredVehicles", 
    "isActive", 
    "isAvailable", 
    "isAwardAchieved", 
    "isCompleted", 
    "isDisabled", 
    "isFullCompleted", 
    "isInProgress", 
    "isPaused", 
    "isStarted", 
    "isUnlocked", 
    "isWithAwardListBranch", 
    "isWithoutAwardListBranch", 
    "setDisabledState", 
    "setRequiredVehicleLevel", 
    "updateProgress"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_missions_cache.PMOperation._PMOperation__getOperationMissionCategoryIconPath

- Kind: method
- Signature: (size, classifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "size", 
      "classifier"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation._PMOperation__getVehDetailsFromTokens

- Kind: method
- Signature: (self, hiddenQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hiddenQuests"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.addQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getAllianceID

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chainID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getAwardListRewardHonorQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getBranch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getBranchName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getCampaignID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getChainByClassifierAttr

- Kind: method
- Signature: (self, classifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "classifier"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getChainClassifier

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chainID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getChainDescription

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chainID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getChainIcon

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chainID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getChainMajorTag

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chainID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getChainName

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chainID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getChainSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getChainSortKey

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chainID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getChainTotalTokensCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chainID", 
      "isMainBonuses"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getChainsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getCompletedFinalQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRewardReceived"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getCompletedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRewardReceived"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getFinalQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getFreeTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getFreeTokensTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getFullCompletedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRewardReceived"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getIconID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getInProgressQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getInitialQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getIterationChain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getMaxPmPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getNextOperationIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getPMAwardListVehicleBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getPawnedQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getQuestsByFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getQuestsInChainByFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chainID", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getRequiredVehicleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getRewardQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getShortUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getSmallChainIcon

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chainID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getTokensPawnedCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getTotalPmPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getTotalTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getVehDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.getVehicleBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.hasCollectedAllPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.hasRequiredVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.isAwardAchieved

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRewardReceived"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.isFullCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isQuestRewardReceived", 
      "isFinalRewardReceived"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.isInProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.isUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.isWithAwardListBranch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.isWithoutAwardListBranch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.setDisabledState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.setRequiredVehicleLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PMOperation.updateProgress

- Kind: method
- Signature: (self, qp, hiddenQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PMOperation", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "qp", 
      "hiddenQuests"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PM_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### gui.server_events.personal_missions_cache.PM_BRANCH_TO_FREE_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### gui.server_events.personal_missions_cache.PM_TUTOR_FIELDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FIRST_ENTRY_AWARDS_SHOWN", 
    "INITIAL_FAL_COUNT", 
    "MULTIPLE_FAL_SHOWN", 
    "ONE_FAL_SHOWN", 
    "PM2_MULTIPLE_FAL_SHOWN", 
    "PM2_ONE_FAL_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.server_events.personal_missions_cache.PersonalMission

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ONE_BATTLE_OPERATIONS_IDS", 
    "_PersonalMission__campaignID", 
    "_PersonalMission__canBePawned", 
    "_PersonalMission__checkForFlags", 
    "_PersonalMission__checkForStates", 
    "_PersonalMission__conditionsConfig", 
    "_PersonalMission__conditionsProgress", 
    "_PersonalMission__disabled", 
    "_PersonalMission__hasRequiredVehicles", 
    "_PersonalMission__missionConditionState", 
    "_PersonalMission__pmType", 
    "_PersonalMission__pqProgress", 
    "_TankmanBonus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_data", 
    "_groupID", 
    "_id", 
    "areTokensPawned", 
    "canBePawned", 
    "canBeSelected", 
    "clearConditionState", 
    "getAddQuestID", 
    "getBonuses", 
    "getCampaignID", 
    "getChainID", 
    "getConditionsConfig", 
    "getConditionsProgress", 
    "getDummyHeaderType", 
    "getGeneralQuestID", 
    "getInternalID", 
    "getMainQuestID", 
    "getMajorTag", 
    "getOperationID", 
    "getPMType", 
    "getPawnCost", 
    "getQuestBranch", 
    "getQuestBranchName", 
    "getQuestClassifier", 
    "getShortUserName", 
    "getTankmanBonus", 
    "getUserAdvice", 
    "getUserDescription", 
    "getUserName", 
    "getUserType", 
    "getVehMaxLevel", 
    "getVehMinLevel", 
    "hasAdditionalConditions", 
    "hasCompletedAllMissionConditions", 
    "hasCompletedUniqueBattleConditions", 
    "hasProgress", 
    "hasRequiredVehicles", 
    "isAmongUsedQuestVehicle", 
    "isAvailable", 
    "isAvailableToPerform", 
    "isCompleted", 
    "isDisabled", 
    "isDone", 
    "isFinal", 
    "isFullCompleted", 
    "isInProgress", 
    "isInitial", 
    "isMainCompleted", 
    "isOnPause", 
    "isOneBattleQuest", 
    "isUnlocked", 
    "needToGetAddReward", 
    "needToGetAllReward", 
    "needToGetMainReward", 
    "needToGetReward", 
    "needToGetTankWoman", 
    "setCanBePawned", 
    "setDisabledState", 
    "setMissionConditionState", 
    "setRequiredVehiclesPresence", 
    "updatePqStateInBattle", 
    "updateProgress"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

### gui.server_events.personal_missions_cache.PersonalMission._PersonalMission__checkForFlags

- Kind: method
- Signature: (self, flagsToCheck)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flagsToCheck"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission._PersonalMission__checkForStates

- Kind: method
- Signature: (self, *statesToCheck)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1895, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.areTokensPawned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.canBePawned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.canBeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.clearConditionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getAddQuestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "bonusName", 
      "filterFunc", 
      "isMain", 
      "returnAwardList", 
      "isDelayed", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getCampaignID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getChainID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getConditionsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getConditionsProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getDummyHeaderType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getGeneralQuestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getInternalID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getMainQuestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getMajorTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getOperationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getPMType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getPawnCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getQuestBranch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getQuestBranchName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getQuestClassifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getShortUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getTankmanBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getUserAdvice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getVehMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.getVehMinLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.hasAdditionalConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.hasCompletedAllMissionConditions

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.hasCompletedUniqueBattleConditions

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.hasProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.hasRequiredVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.isAmongUsedQuestVehicle

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.isAvailableToPerform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "progress", 
      "isRewardReceived"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.isDone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.isFullCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRewardReceived"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.isInProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.isMainCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRewardReceived"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.isOnPause

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission"
}

### gui.server_events.personal_missions_cache.PersonalMission.isOneBattleQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.isUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.needToGetAddReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.needToGetAllReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.needToGetMainReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.needToGetReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.needToGetTankWoman

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.setCanBePawned

- Kind: method
- Signature: (self, canBePawned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "canBePawned"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.setDisabledState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.setMissionConditionState

- Kind: method
- Signature: (self, vehID, progressID, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehID", 
      "progressID", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.setRequiredVehiclesPresence

- Kind: method
- Signature: (self, hasRequiredVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasRequiredVehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.updatePqStateInBattle

- Kind: method
- Signature: (self, pqState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pqState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMission.updateProgress

- Kind: method
- Signature: (self, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMission", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questsProgress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "_PersonalMissionsCache__cacheQuestRequirement", 
    "_PersonalMissionsCache__clearCaches", 
    "_PersonalMissionsCache__lobbyContext", 
    "_PersonalMissionsCache__makeCampaign", 
    "_PersonalMissionsCache__makeOperation", 
    "_PersonalMissionsCache__makeQuest", 
    "_PersonalMissionsCache__onSettingsCacheSynced", 
    "_PersonalMissionsCache__settingsCache", 
    "_PersonalMissionsCache__settingsCore", 
    "_PersonalMissionsCache__tryToPreserveInitialFreeAwardSheetsCount", 
    "_PersonalMissionsCache__updateVehLevelRestrictions", 
    "_PersonalMissionsCache__updateVehRequirementsCache", 
    "fini", 
    "getActiveCampaigns", 
    "getActiveOperations", 
    "getActualQuests", 
    "getAllCampaigns", 
    "getAllOperations", 
    "getAllQuests", 
    "getAllSelectedQuests", 
    "getAllTokens", 
    "getCampaignsForBranch", 
    "getDisabledPMOperations", 
    "getFreeTokensCount", 
    "getIncompleteOperation", 
    "getLastActiveOperationID", 
    "getOperationPmPointsData", 
    "getOperationsForBranch", 
    "getPawnedTokensCount", 
    "getQuestsForBranch", 
    "getQuestsProgress", 
    "getSelectedQuestsForBranch", 
    "getStartedOperations", 
    "getTokensForBranch", 
    "getVehicleLevelRestrictions", 
    "hasQuestsForReward", 
    "hasQuestsForSelect", 
    "hasVehicleForQuests", 
    "init", 
    "isBranchWithAwardListActive", 
    "isBranchWithoutAwardListActive", 
    "isCampaignActive", 
    "isEnabled", 
    "isQuestsProgressSynced", 
    "isWithoutAwardListBranchActivated", 
    "itemsCache", 
    "mayPawnQuest", 
    "questsProgressRequest", 
    "stop", 
    "update", 
    "updateDisabledStateForQuests"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__cacheQuestRequirement

- Kind: method
- Signature: (self, branch, q, invVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "branch", 
      "q", 
      "invVehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__clearCaches

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__makeCampaign

- Kind: method
- Signature: (self, branch, campaignID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branch", 
      "campaignID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__makeOperation

- Kind: method
- Signature: (self, branch, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branch", 
      "operationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__makeQuest

- Kind: method
- Signature: (self, branch, questData, pmID, campaignID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "branch", 
      "questData", 
      "pmID", 
      "campaignID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__onSettingsCacheSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__tryToPreserveInitialFreeAwardSheetsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__updateVehLevelRestrictions

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__updateVehRequirementsCache

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getActiveCampaigns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getActiveOperations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branches"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getActualQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "branch", 
      "operationNumber", 
      "withCompleted"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllCampaigns

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branches"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllOperations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branches"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branches"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllSelectedQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getCampaignsForBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getDisabledPMOperations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branches"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getFreeTokensCount

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getIncompleteOperation

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getLastActiveOperationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getOperationPmPointsData

- Kind: method
- Signature: (self, branch, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branch", 
      "operationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getOperationsForBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getPawnedTokensCount

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getQuestsForBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getQuestsProgress

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getSelectedQuestsForBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getStartedOperations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branches"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getTokensForBranch

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.getVehicleLevelRestrictions

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.hasQuestsForReward

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.hasQuestsForSelect

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.hasVehicleForQuests

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.isBranchWithAwardListActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.isBranchWithoutAwardListActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.isCampaignActive

- Kind: method
- Signature: (self, branchName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branchName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.isEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.isQuestsProgressSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.isWithoutAwardListBranchActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.mayPawnQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.questsProgressRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventsCache", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsCache.updateDisabledStateForQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "PersonalMissionProgress", 
    "_DefaultLastWomanIDs", 
    "_PersonalMissionsProgressRequester__getQuestsData", 
    "_PersonalMissionsProgressRequester__getReqularProgress", 
    "clear", 
    "getActiveCampaigns", 
    "getConditionsProgressByID", 
    "getPersonalMissionProgress", 
    "getPersonalMissionsFreeSlots", 
    "getSelectedPersonalMissionsIDs", 
    "getTankmanLastIDs", 
    "isCampaignActive", 
    "request"
  ], 
  "bases": [
    "gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester"
  ]
}

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getReqularProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getActiveCampaigns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getConditionsProgressByID

- Kind: method
- Signature: (self, conditionsProgressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "conditionsProgressID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getPersonalMissionProgress

- Kind: method
- Signature: (self, pqType, personalMissionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pqType", 
      "personalMissionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getPersonalMissionsFreeSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "removedCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getSelectedPersonalMissionsIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getTankmanLastIDs

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.isCampaignActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/QuestsProgressRequester.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.personal_missions_cache._ALL_SYNCED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.personal_missions_cache._EVENTS_CACHE_UPDATED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.personal_missions_cache._PMBranch

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "branch", 
    "campaigns", 
    "clear", 
    "freeTokensCount", 
    "hasQuestsForReward", 
    "hasQuestsForSelect", 
    "operations", 
    "pawnedTokensCount", 
    "quests", 
    "questsProgress", 
    "stop", 
    "vehRequirementsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_missions_cache._PMBranch.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache._PMBranch", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache._PMBranch.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_missions_cache._PMBranch", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache._SETTINGS_SYNCED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.personal_missions_cache.checkForTags

- Kind: function
- Signature: (vTags, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vTags", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.server_events.personal_missions_cache.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.processDisabledFlag

- Kind: function
- Signature: (collection, disabledIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "collection", 
      "disabledIds"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_missions_cache.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.vehicleRequirementsCheck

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

### gui.server_events.personal_missions_cache.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_missions_cache.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.server_events.personal_missions_cache.IItemsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.IItemsCache.fini (Runtime class dictionary)
- gui.server_events.personal_missions_cache.IItemsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.IItemsCache.init (Runtime class dictionary)
- gui.server_events.personal_missions_cache.IItemsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.server_events.personal_missions_cache.IItemsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.IItemsCache.update (Runtime class dictionary)
- gui.server_events.personal_missions_cache.IItemsCache — DECLARES_PROPERTY → gui.server_events.personal_missions_cache.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.server_events.personal_missions_cache.IItemsCache — DECLARES_PROPERTY → gui.server_events.personal_missions_cache.IItemsCache.items (Runtime property descriptor)
- gui.server_events.personal_missions_cache.IItemsCache — DECLARES_PROPERTY → gui.server_events.personal_missions_cache.IItemsCache.waitForSync (Runtime property descriptor)
- gui.server_events.personal_missions_cache.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.clear (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.update (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_METHOD → gui.server_events.personal_missions_cache.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_PROPERTY → gui.server_events.personal_missions_cache.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ILobbyContext — DECLARES_PROPERTY → gui.server_events.personal_missions_cache.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_cache.ISettingsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCache.clear (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCache.delSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCache.fini (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCache.getSectionSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCache.getSetting (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCache.getVersion (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCache.init (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCache.isSynced (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCache.setSectionSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCache.setSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCache.setVersion (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCache.update (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCache — DECLARES_PROPERTY → gui.server_events.personal_missions_cache.ISettingsCache.settings (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ISettingsCache — DECLARES_PROPERTY → gui.server_events.personal_missions_cache.ISettingsCache.waitForSync (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ISettingsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.applySetting (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.applySettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.clear (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.fini (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.getSetting (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.init (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.packSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_METHOD → gui.server_events.personal_missions_cache.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_PROPERTY → gui.server_events.personal_missions_cache.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_PROPERTY → gui.server_events.personal_missions_cache.ISettingsCore.isReady (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_PROPERTY → gui.server_events.personal_missions_cache.ISettingsCore.options (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_PROPERTY → gui.server_events.personal_missions_cache.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ISettingsCore — DECLARES_PROPERTY → gui.server_events.personal_missions_cache.ISettingsCore.storages (Runtime property descriptor)
- gui.server_events.personal_missions_cache.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_cache.PMCampaign — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMCampaign.addOperation (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMCampaign.getCampaignFinishedQuest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMCampaign.getID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMCampaign.getName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMCampaign.getOperations (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMCampaign.getUserDescription (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMCampaign.getUserName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMCampaign.isFullCompleted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMCampaign.isStarted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMCampaign.isUnlocked (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMCampaign.updateProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMCampaign — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation._PMOperation__getOperationMissionCategoryIconPath (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation._PMOperation__getVehDetailsFromTokens (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.addQuest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getAchievements (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getAllianceID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getAwardListRewardHonorQuest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getBonuses (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getBranchName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getCampaignID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getChainByClassifierAttr (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getChainClassifier (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getChainDescription (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getChainIcon (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getChainMajorTag (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getChainName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getChainSize (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getChainSortKey (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getChainTotalTokensCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getChainsCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getCompletedFinalQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getCompletedQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getFinalQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getFreeTokensCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getFreeTokensTotalCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getFullCompletedQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getIconID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getInProgressQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getInitialQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getIterationChain (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getMaxPmPointsCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getNextOperationIDs (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getPMAwardListVehicleBonus (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getPawnedQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getPrice (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getQuestsByFilter (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getQuestsCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getQuestsInChainByFilter (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getRequiredVehicleLevel (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getRewardQuest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getShortUserName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getSmallChainIcon (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getTokens (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getTokensCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getTokensPawnedCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getTotalPmPointsCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getTotalTokensCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getUserDescription (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getUserName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getVehDetails (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.getVehicleBonus (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.hasCollectedAllPoints (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.hasRequiredVehicles (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.isActive (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.isAvailable (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.isAwardAchieved (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.isCompleted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.isDisabled (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.isFullCompleted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.isInProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.isPaused (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.isStarted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.isUnlocked (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.isWithAwardListBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.isWithoutAwardListBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.setDisabledState (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.setRequiredVehicleLevel (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — DECLARES_METHOD → gui.server_events.personal_missions_cache.PMOperation.updateProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PMOperation — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_cache.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.server_events.personal_missions_cache.PM_TUTOR_FIELDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__cacheQuestRequirement (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__clearCaches (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__makeCampaign (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__makeOperation (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__makeQuest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__onSettingsCacheSynced (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__tryToPreserveInitialFreeAwardSheetsCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__updateVehLevelRestrictions (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache._PersonalMissionsCache__updateVehRequirementsCache (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.fini (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getActiveCampaigns (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getActiveOperations (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getActualQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllCampaigns (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllOperations (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllSelectedQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getAllTokens (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getCampaignsForBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getDisabledPMOperations (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getFreeTokensCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getIncompleteOperation (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getLastActiveOperationID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getOperationPmPointsData (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getOperationsForBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getPawnedTokensCount (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getQuestsForBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getQuestsProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getSelectedQuestsForBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getStartedOperations (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getTokensForBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.getVehicleLevelRestrictions (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.hasQuestsForReward (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.hasQuestsForSelect (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.hasVehicleForQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.init (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.isBranchWithAwardListActive (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.isBranchWithoutAwardListActive (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.isCampaignActive (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.isEnabled (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.isQuestsProgressSynced (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.isWithoutAwardListBranchActivated (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.mayPawnQuest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.questsProgressRequest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.stop (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.update (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsCache.updateDisabledStateForQuests (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getQuestsData (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getReqularProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.clear (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getActiveCampaigns (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getConditionsProgressByID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getPersonalMissionProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getPersonalMissionsFreeSlots (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getSelectedPersonalMissionsIDs (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.getTankmanLastIDs (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.isCampaignActive (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester.request (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMissionsProgressRequester — INHERITS → gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester (Runtime class __bases__)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission._PersonalMission__checkForFlags (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission._PersonalMission__checkForStates (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.areTokensPawned (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.canBePawned (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.canBeSelected (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.clearConditionState (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getAddQuestID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getBonuses (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getCampaignID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getChainID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getConditionsConfig (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getConditionsProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getDummyHeaderType (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getGeneralQuestID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getInternalID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getMainQuestID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getMajorTag (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getOperationID (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getPMType (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getPawnCost (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getQuestBranch (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getQuestBranchName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getQuestClassifier (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getShortUserName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getTankmanBonus (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getUserAdvice (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getUserDescription (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getUserName (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getUserType (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getVehMaxLevel (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.getVehMinLevel (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.hasAdditionalConditions (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.hasCompletedAllMissionConditions (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.hasCompletedUniqueBattleConditions (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.hasProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.hasRequiredVehicles (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.isAmongUsedQuestVehicle (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.isAvailable (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.isAvailableToPerform (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.isCompleted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.isDisabled (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.isDone (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.isFinal (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.isFullCompleted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.isInProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.isInitial (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.isMainCompleted (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.isOneBattleQuest (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.isUnlocked (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.needToGetAddReward (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.needToGetAllReward (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.needToGetMainReward (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.needToGetReward (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.needToGetTankWoman (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.setCanBePawned (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.setDisabledState (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.setMissionConditionState (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.setRequiredVehiclesPresence (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.updatePqStateInBattle (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_METHOD → gui.server_events.personal_missions_cache.PersonalMission.updateProgress (Runtime class dictionary)
- gui.server_events.personal_missions_cache.PersonalMission — DECLARES_PROPERTY → gui.server_events.personal_missions_cache.PersonalMission.isOnPause (Runtime property descriptor)
- gui.server_events.personal_missions_cache.PersonalMission — INHERITS → gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.server_events.personal_missions_cache._PMBranch — DECLARES_METHOD → gui.server_events.personal_missions_cache._PMBranch.clear (Runtime class dictionary)
- gui.server_events.personal_missions_cache._PMBranch — DECLARES_METHOD → gui.server_events.personal_missions_cache._PMBranch.stop (Runtime class dictionary)
- gui.server_events.personal_missions_cache._PMBranch — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_cache.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.server_events.personal_missions_cache — IMPORTS → Event (Runtime module namespace reference)
- gui.server_events.personal_missions_cache — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.server_events.personal_missions_cache — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.server_events.personal_missions_cache — IMPORTS → personal_missions (Runtime module namespace reference)
- gui.server_events.personal_missions_cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:20Z | runtime_introspection | Read-only REPL inventory: 305 symbols and 296 relationships.
